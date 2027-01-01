"""Initialize keys for this local checkout without overwriting existing material."""

import os
from pathlib import Path
import secrets
import subprocess

ROOT = Path(__file__).resolve().parents[2]
PRIVATE = ROOT / ".arani-local"


def main() -> None:
    os.umask(0o077)
    PRIVATE.mkdir(mode=0o700)
    for purpose in ("bootstrap", "migration", "runtime", "operator", "instance"):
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
