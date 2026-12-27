"""Build API tests using a temporary file-backed SQLite database."""

from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import URL, create_engine
from sqlalchemy.orm import sessionmaker

from app.database import connection
from app.main import app


@contextmanager
def build_client(
    database_path: Path, monkeypatch: pytest.MonkeyPatch
) -> Iterator[TestClient]:
    """Run the app with both startup and requests using the same test database."""
    engine = create_engine(
        URL.create("sqlite", database=str(database_path)),
        connect_args={"check_same_thread": False},
    )
    try:
        with monkeypatch.context() as patch:
            patch.setattr(connection, "engine", engine)
            patch.setattr(connection, "SessionLocal", sessionmaker(bind=engine))
            with TestClient(app) as client:
                yield client
    finally:
        engine.dispose()


def test_create_and_list_builds_after_restart(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    database_path = tmp_path / "builds.db"
    with build_client(database_path, monkeypatch) as client:
        response = client.get("/builds")
        assert response.status_code == 200
        assert response.json() == []

        response = client.post("/builds", json={"name": "  Strength Build  "})
        assert response.status_code == 201
        strength = response.json()
        assert isinstance(strength["id"], int)
        assert strength["name"] == "Strength Build"
        assert strength["game"] is None
        assert strength["description"] is None

        dexterity_input = {
            "name": "Dexterity Build",
            "game": "Example RPG",
            "description": "Focus on agility.",
        }
        response = client.post("/builds", json=dexterity_input)
        assert response.status_code == 201
        dexterity = response.json()
        assert isinstance(dexterity["id"], int)
        assert dexterity["id"] != strength["id"]
        assert {field: dexterity[field] for field in dexterity_input} == dexterity_input

        response = client.get("/builds")
        assert response.status_code == 200
        assert response.json() == [strength, dexterity]

    with build_client(database_path, monkeypatch) as client:
        response = client.get("/builds")
        assert response.status_code == 200
        assert response.json() == [strength, dexterity]


@pytest.mark.parametrize("name", ["", " \t "])
def test_blank_name_is_rejected_without_saving_a_build(
    name: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    with build_client(tmp_path / "builds.db", monkeypatch) as client:
        response = client.post("/builds", json={"name": name})
        assert response.status_code == 422
        assert response.json()["detail"][0]["loc"] == ["body", "name"]

        response = client.get("/builds")
        assert response.status_code == 200
        assert response.json() == []
