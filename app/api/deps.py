"""API dependency providers."""

from collections.abc import Generator

from sqlalchemy.orm import Session

from app.db.database import get_db


def get_db_session() -> Generator[Session, None, None]:
    """Dependency wrapper around database session generator."""

    yield from get_db()
