"""Initialize keys for this local checkout without overwriting existing material."""

import os
import secrets
import subprocess

if __package__ in (None, ""):
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from backend.arani.profile import local_profile


def main() -> None:
    os.umask(0o077)
    profile = local_profile()
    PRIVATE = profile.private
    PRIVATE.mkdir(mode=0o700)
    purposes = ("bootstrap", "migration", "runtime", "operator", "instance")
    if profile.name in {"imp02", "imp02c"}:
        purposes += ("bootstrap-key", "session-key", "csrf-key")
    for purpose in purposes:
        path = PRIVATE / f"{purpose}.secret"
        with path.open("x") as output:
            output.write(secrets.token_hex(32) + "\n")
    subprocess.run(
        [
            "openssl", "req", "-x509", "-newkey", "rsa:2048", "-sha256", "-noenc",
            "-days", "2", "-subj", "/CN=localhost",
            "-addext", "subjectAltName=DNS:localhost,IP:127.0.0.1",
            "-addext", "extendedKeyUsage=serverAuth",
            "-addext", "basicConstraints=critical,CA:FALSE",
            "-keyout", str(PRIVATE / "localhost.key"),
            "-out", str(PRIVATE / "localhost.pem"),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    print("Initialized private local configuration and a two-day localhost certificate.")


if __name__ == "__main__":
    main()
