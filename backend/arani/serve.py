import logging

import uvicorn

from .app import create_app
from .settings import PRIVATE, Settings


def main():
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s %(message)s")
    try:
        settings = Settings.local()
        app = create_app(settings)
        if (PRIVATE / "localhost.key").stat().st_mode & 0o077:
            raise ValueError("TLS private key permissions")
        uvicorn.run(
            app,
            host=settings.listen_host,
            port=settings.listen_port,
            ssl_keyfile=str(PRIVATE / "localhost.key"),
            ssl_certfile=str(PRIVATE / "localhost.pem"),
            proxy_headers=False,
            access_log=False,
        )
    except (OSError, ValueError):
        raise SystemExit("Arani local configuration or TLS material is unavailable") from None


if __name__ == "__main__":
    main()
