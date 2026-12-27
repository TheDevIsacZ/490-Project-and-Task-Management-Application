"""Persistence model for a saved character build."""

from sqlalchemy import Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Build(Base):
    """A character build that a player can save and list."""

    __tablename__ = "builds"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    game: Mapped[str | None]
    description: Mapped[str | None] = mapped_column(Text)
