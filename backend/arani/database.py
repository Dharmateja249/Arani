from sqlalchemy import create_engine
from sqlalchemy.engine import Engine, URL
from sqlalchemy.orm import sessionmaker

from .profile import local_profile

REVISION = local_profile().revision
VERSION_SCHEMA = "arani_meta"


def connect(url: URL, *, ordinary: bool = False) -> Engine:
    return create_engine(
        url,
        connect_args={"connect_timeout": 2, "options": "-c statement_timeout=1000"},
        pool_size=2,
        max_overflow=0,
        pool_timeout=0.1 if ordinary else 1,
        isolation_level="READ COMMITTED",
        hide_parameters=True,
    )


def sessions(engine: Engine) -> sessionmaker:
    return sessionmaker(bind=engine, expire_on_commit=False)
