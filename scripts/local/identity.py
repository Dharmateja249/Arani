"""Run scoped operator commands for the two approved fictional workspaces."""

import argparse
from contextlib import contextmanager
import fcntl
import json
import os
from pathlib import Path
from uuid import UUID, uuid4

from sqlalchemy import URL
from sqlalchemy.exc import SQLAlchemyError

from backend.arani.database import connect
from backend.arani.identity.operator import Operator
from backend.arani.identity.policy import Keys
from backend.arani.identity.service import Rejected
from backend.arani.profile import ROOT, local_profile
from backend.arani.settings import private_secret

MANIFEST = ROOT / "fixtures/level1/library-garden/identity.json"


@contextmanager
def local_operator():
    profile = local_profile()
    private = profile.private
    if profile.name not in {"imp02", "imp02c"} or private.is_symlink() or private.stat().st_mode & 0o077:
        raise ValueError("IMP-02 requires its private local operator profile")
    private_secret(private / "operator.secret")
    password = private_secret(private / "migration.secret").get_secret_value()
    url = URL.create("postgresql+psycopg", username="arani_migrator", password=password,
                     host="127.0.0.1", port=55432, database="arani_foundation")
    engine = connect(url)
    try:
        yield Operator(engine, Keys.local()), private
    finally:
        engine.dispose()


def atomic_write(path: Path, contents: str):
    temporary = path.with_name(f".{path.name}-{uuid4().hex}")
    try:
        with temporary.open("x") as output:
            output.write(contents + "\n")
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def execute(operator, private, manifest, args):
    receipt = private / f"{args.slot}.workspace"
    handoff = private / f"{args.slot}.entry.secret"
    previous = private / f"{args.slot}.retired"
    if receipt.is_symlink() or handoff.is_symlink() or previous.is_symlink():
        raise ValueError("Invalid local handoff path")
    if args.command == "seed":
        if receipt.exists() or handoff.exists():
            raise ValueError("Slot exists. Use an explicit reset")
        workspace, credential = operator.seed(manifest)
        atomic_write(receipt, str(workspace))
        atomic_write(handoff, credential)
        return
    workspace = UUID(receipt.read_text().strip())
    if args.command == "retire":
        operator.retire(workspace)
        handoff.unlink(missing_ok=True)
    elif args.command == "reset":
        operator.retire(workspace)
        handoff.unlink(missing_ok=True)
        # Preserve retired scope for bounded maintenance across replacements.
        with previous.open("a") as output:
            output.write(str(workspace) + "\n")
        replacement, credential = operator.seed(manifest)
        atomic_write(receipt, str(replacement))
        atomic_write(handoff, credential)
    elif args.command == "maintain":
        operator.maintain(workspace)
        if previous.exists():
            for prior in set(previous.read_text().splitlines()):
                operator.maintain(UUID(prior))
    elif args.command == "revoke":
        operator.revoke(workspace, args.actor)
    else:
        operator.disable(workspace, args.actor)


def main():
    os.umask(0o077)
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    for command in ("seed", "reset", "retire", "maintain", "revoke", "disable"):
        entry = sub.add_parser(command)
        entry.add_argument("slot", choices=("FX-A", "FX-B"))
        if command == "revoke":
            entry.add_argument("actor", choices=("student", "owner", "academic", "curator", "curator_setup"))
        if command == "disable":
            entry.add_argument("actor", choices=("evaluator", "student", "owner", "academic", "curator"))
    args = parser.parse_args()
    try:
        with local_operator() as (operator, private):
            fd = os.open(private / f"{args.slot}.lock", os.O_CREAT | os.O_NOFOLLOW | os.O_RDWR, 0o600)
            with os.fdopen(fd, "r+") as lock:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
                execute(operator, private, json.loads(MANIFEST.read_text()), args)
        print(f"{args.command} completed for {args.slot}")
    except (OSError, ValueError, SQLAlchemyError, Rejected):
        raise SystemExit("Scoped local operator operation failed. Check the profile and slot state.") from None


if __name__ == "__main__":
    main()
