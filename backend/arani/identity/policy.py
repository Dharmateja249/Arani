"""Credential and lifetime rules shared by browser and operator operations."""

from dataclasses import dataclass, field
from datetime import timedelta
import hmac
import re
import secrets
from uuid import UUID

from ..settings import PRIVATE, private_secret

BOOTSTRAP = timedelta(minutes=10)
IDLE = timedelta(minutes=20)
ABSOLUTE = timedelta(minutes=90)
WORKSPACE = timedelta(hours=24)
RETENTION = timedelta(days=7)
TOUCH_INTERVAL = timedelta(minutes=1)
ORIGIN = "https://127.0.0.1:8443"
COOKIE = "__Host-arani_session"

TOKEN = re.compile(r"[0-9a-f]{64}")


def new_credential() -> str:
    return secrets.token_hex(32)


def valid_credential(value: str | None) -> bool:
    return value is not None and TOKEN.fullmatch(value) is not None


def exact_origin(values: list[str], *, required: bool) -> bool:
    return values == [ORIGIN] or (not required and not values)


def live_workspace(row, now) -> bool:
    return row is not None and row.state == "active" and row.classification == "synthetic" and now < row.created_at + WORKSPACE


def live_session(row, now) -> bool:
    return row is not None and row.revoked_at is None and now < min(row.idle_until, row.absolute_until)


def active_grant(row, now) -> bool:
    return row.revoked_at is None and (row.expires_at is None or now < row.expires_at)


@dataclass(frozen=True)
class Keys:
    bootstrap: bytes = field(repr=False)
    session: bytes = field(repr=False)
    csrf: bytes = field(repr=False)

    def __post_init__(self):
        if len({self.bootstrap, self.session, self.csrf}) != 3 or any(
            len(key) != 32 for key in (self.bootstrap, self.session, self.csrf)
        ):
            raise ValueError("Identity requires separate local keys")

    @classmethod
    def local(cls) -> "Keys":
        return cls(*(bytes.fromhex(private_secret(PRIVATE / f"{purpose}-key.secret").get_secret_value())
                     for purpose in ("bootstrap", "session", "csrf")))

    def entry_digest(self, value: str) -> bytes:
        return hmac.digest(self.bootstrap, b"arani:entry:v1:" + value.encode("ascii"), "sha256")

    def session_digest(self, value: str) -> bytes:
        return hmac.digest(self.session, b"arani:session:v1:" + value.encode("ascii"), "sha256")

    def csrf_value(self, session_id: UUID, cookie: str) -> str:
        return hmac.digest(
            self.csrf, b"arani:csrf-value:v1:" + session_id.bytes + bytes.fromhex(cookie), "sha256"
        ).hex()

    def csrf_digest(self, value: str) -> bytes:
        return hmac.digest(self.csrf, b"arani:csrf-digest:v1:" + value.encode("ascii"), "sha256")

    def correct_csrf(self, stored: bytes, supplied: str | None) -> bool:
        return valid_credential(supplied) and hmac.compare_digest(stored, self.csrf_digest(supplied))
