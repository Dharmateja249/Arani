from sqlalchemy import create_engine
from sqlalchemy.engine import Engine, URL
from sqlalchemy.orm import sessionmaker

REVISION = "060a01000001"
VERSION_SCHEMA = "arani_meta"


def connect(url: URL) -> Engine:
    return create_engine(
        url,
        connect_args={"connect_timeout": 2, "options": "-c statement_timeout=1000"},
        pool_size=2,
        max_overflow=0,
        pool_timeout=1,
        hide_parameters=True,
    )


def sessions(engine: Engine) -> sessionmaker:
    return sessionmaker(bind=engine, expire_on_commit=False)
