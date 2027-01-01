from alembic import context

from backend.arani.database import VERSION_SCHEMA, connect
from backend.arani.settings import PRIVATE, private_secret
from sqlalchemy import URL


def migrate() -> None:
    if context.is_offline_mode():
        raise RuntimeError("Arani foundation migrations require a reviewed live connection")
    url = URL.create(
        "postgresql+psycopg",
        username="arani_migrator",
        password=private_secret(PRIVATE / "migration.secret").get_secret_value(),
        host="127.0.0.1",
        port=55432,
        database="arani_foundation",
    )
    engine = connect(url)
    try:
        with engine.connect() as connection:
            context.configure(connection=connection, version_table_schema=VERSION_SCHEMA)
            with context.begin_transaction():
                context.run_migrations()
    finally:
        engine.dispose()


migrate()
