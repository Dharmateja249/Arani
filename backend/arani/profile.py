"""Allowlisted local runtime profiles."""

from dataclasses import dataclass
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


@dataclass(frozen=True)
class Profile:
    name: str
    private: Path
    container: str
    revision: str


PROFILES = {
    "imp01": Profile("imp01", ROOT / ".arani-local", "arani-imp01-postgres", "060a01000001"),
    "imp02c": Profile("imp02c", ROOT / ".arani-local-imp02c", "arani-imp02c-postgres", "060a02000001"),
    "imp02": Profile("imp02", ROOT / ".arani-local-imp02", "arani-imp02-postgres", "060a02000001"),
}


def local_profile() -> Profile:
    name = os.environ.get("ARANI_PROFILE", "imp01")
    if name not in PROFILES:
        raise ValueError("Unknown Arani local profile")
    return PROFILES[name]
