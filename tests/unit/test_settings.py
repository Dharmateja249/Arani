from pathlib import Path

import pytest
from pydantic import ValidationError

from backend.arani.settings import Settings, private_secret


def test_local_settings_use_only_loopback():
    secrets = {"runtime_password": "runtime", "operator_key": "operator"}
    url = Settings(**secrets).database_url()
    assert (url.host, url.port, url.database, url.username) == (
        "127.0.0.1", 55432, "arani_foundation", "arani_runtime"
    )
    with pytest.raises(ValidationError):
        Settings(**secrets, listen_host="0.0.0.0")


def test_secret_files_must_be_private_and_valid(tmp_path: Path):
    path = tmp_path / "test.secret"
    path.write_text("f" * 64 + "\n")
    path.chmod(0o600)
    assert private_secret(path).get_secret_value() == "f" * 64
    path.chmod(0o644)
    with pytest.raises(ValueError, match="private"):
        private_secret(path)
    path.chmod(0o600)
    path.write_text("bad")
    with pytest.raises(ValueError, match="format"):
        private_secret(path)


def test_symlink_is_not_an_accepted_secret(tmp_path: Path):
    path = tmp_path / "test.secret"
    path.write_text("f" * 64)
    path.chmod(0o600)
    link = tmp_path / "link.secret"
    link.symlink_to(path)
    with pytest.raises(ValueError, match="regular"):
        private_secret(link)
