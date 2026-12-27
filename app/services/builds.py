"""Create and list saved character builds."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.build import Build


def create_build(
    session: Session, *, name: str, game: str | None, description: str | None
) -> Build:
    """Save a build and return it with its generated ID."""
    build = Build(name=name, game=game, description=description)
    with session.begin():
        session.add(build)
    session.refresh(build)
    return build


def list_builds(session: Session) -> list[Build]:
    """Return saved builds in ascending ID order."""
    return list(session.scalars(select(Build).order_by(Build.id)))
