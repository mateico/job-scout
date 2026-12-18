from collections.abc import Iterator
from contextlib import contextmanager

from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from job_scout.settings import settings


class Base(DeclarativeBase):
    pass


def make_engine(database_url: str | None = None) -> Engine:
    return create_engine(database_url or settings.database_url)


_engine = make_engine()
_SessionLocal = sessionmaker(bind=_engine)


@contextmanager
def get_session(engine: Engine | None = None) -> Iterator[Session]:
    session_factory = _SessionLocal if engine is None else sessionmaker(bind=engine)
    session = session_factory()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()
