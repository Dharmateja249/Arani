from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, SecretStr
from sqlalchemy import URL


from .profile import ROOT, local_profile

PRIVATE = local_profile().private


def private_secret(path: Path) -> SecretStr:
    if path.is_symlink() or not path.is_file() or path.stat().st_mode & 0o077:
        raise ValueError("A private, regular secret file is required")
    value = path.read_text().strip()
    if len(value) != 64 or any(char not in "0123456789abcdef" for char in value):
        raise ValueError("Invalid local secret format")
    return SecretStr(value)


class Settings(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True, hide_input_in_errors=True)

    database_host: Literal["127.0.0.1"] = "127.0.0.1"
    database_port: Literal[55432] = 55432
    listen_host: Literal["127.0.0.1"] = "127.0.0.1"
    listen_port: Literal[8443] = 8443
    runtime_password: SecretStr
    operator_key: SecretStr

    @classmethod
    def local(cls) -> "Settings":
        return cls(
            runtime_password=private_secret(PRIVATE / "runtime.secret"),
            operator_key=private_secret(PRIVATE / "operator.secret"),
        )

    def database_url(self) -> URL:
        return URL.create(
            "postgresql+psycopg",
            username="arani_runtime",
            password=self.runtime_password.get_secret_value(),
            host=self.database_host,
            port=self.database_port,
            database="arani_foundation",
        )
