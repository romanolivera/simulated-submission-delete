"""Tests for the Notes API endpoints."""

import os
import sys
import tempfile

import pytest
from fastapi.testclient import TestClient

# Patch DB_PATH before importing app so tests use an isolated database
import database

_tmp = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
database.DB_PATH = _tmp.name
_tmp.close()

from main import app  # noqa: E402

client = TestClient(app)
HEADERS = {"X-API-Key": "dev-api-key-change-me"}


@pytest.fixture(autouse=True)
def reset_db():
    """Reinitialize the database before each test."""
    database.init_db()
    conn = database.get_connection()
    conn.execute("DELETE FROM note_tags")
    conn.execute("DELETE FROM notes")
    conn.commit()
    conn.close()
    yield


# --- Authentication ---

def test_missing_api_key_returns_422():
    resp = client.get("/api/notes")
    assert resp.status_code == 422


def test_wrong_api_key_returns_401():
    resp = client.get("/api/notes", headers={"X-API-Key": "wrong-key"})
    assert resp.status_code == 401


# --- Create ---

def test_create_note():
    payload = {"title": "Test Note", "body": "Some content", "tags": ["python", "testing"]}
    resp = client.post("/api/notes", json=payload, headers=HEADERS)
    assert resp.status_code == 201
    data = resp.json()
    assert data["title"] == "Test Note"
    assert data["body"] == "Some content"
    assert sorted(data["tags"]) == ["python", "testing"]
    assert "id" in data
    assert "created_at" in data


def test_create_note_empty_title_fails():
    payload = {"title": "", "body": "Content"}
    resp = client.post("/api/notes", json=payload, headers=HEADERS)
    assert resp.status_code == 422


def test_create_note_missing_body_fails():
    payload = {"title": "No body"}
    resp = client.post("/api/notes", json=payload, headers=HEADERS)
    assert resp.status_code == 422


def test_create_note_without_tags():
    payload = {"title": "No Tags", "body": "Content"}
    resp = client.post("/api/notes", json=payload, headers=HEADERS)
    assert resp.status_code == 201
    assert resp.json()["tags"] == []


# --- Read ---

def test_get_note_by_id():
    create_resp = client.post(
        "/api/notes",
        json={"title": "Read Me", "body": "Details here", "tags": ["demo"]},
        headers=HEADERS,
    )
    note_id = create_resp.json()["id"]

    resp = client.get(f"/api/notes/{note_id}", headers=HEADERS)
    assert resp.status_code == 200
    assert resp.json()["title"] == "Read Me"


def test_get_nonexistent_note_returns_404():
    resp = client.get("/api/notes/9999", headers=HEADERS)
    assert resp.status_code == 404


def test_list_notes_returns_all():
    client.post("/api/notes", json={"title": "A", "body": "a"}, headers=HEADERS)
    client.post("/api/notes", json={"title": "B", "body": "b"}, headers=HEADERS)

    resp = client.get("/api/notes", headers=HEADERS)
    assert resp.status_code == 200
    assert len(resp.json()) == 2


# --- Update ---

def test_update_note_title():
    create_resp = client.post(
        "/api/notes",
        json={"title": "Old Title", "body": "Body"},
        headers=HEADERS,
    )
    note_id = create_resp.json()["id"]

    resp = client.put(
        f"/api/notes/{note_id}",
        json={"title": "New Title"},
        headers=HEADERS,
    )
    assert resp.status_code == 200
    assert resp.json()["title"] == "New Title"
    assert resp.json()["body"] == "Body"  # unchanged


def test_update_note_tags():
    create_resp = client.post(
        "/api/notes",
        json={"title": "Tagged", "body": "Content", "tags": ["old"]},
        headers=HEADERS,
    )
    note_id = create_resp.json()["id"]

    resp = client.put(
        f"/api/notes/{note_id}",
        json={"tags": ["new", "updated"]},
        headers=HEADERS,
    )
    assert resp.status_code == 200
    assert sorted(resp.json()["tags"]) == ["new", "updated"]


def test_update_nonexistent_note_returns_404():
    resp = client.put(
        "/api/notes/9999",
        json={"title": "Ghost"},
        headers=HEADERS,
    )
    assert resp.status_code == 404


# --- Delete ---

def test_delete_note():
    create_resp = client.post(
        "/api/notes",
        json={"title": "Delete Me", "body": "Gone soon"},
        headers=HEADERS,
    )
    note_id = create_resp.json()["id"]

    resp = client.delete(f"/api/notes/{note_id}", headers=HEADERS)
    assert resp.status_code == 204

    get_resp = client.get(f"/api/notes/{note_id}", headers=HEADERS)
    assert get_resp.status_code == 404


def test_delete_nonexistent_note_returns_404():
    resp = client.delete("/api/notes/9999", headers=HEADERS)
    assert resp.status_code == 404


# --- Search & Filter ---

def test_filter_by_tag():
    client.post(
        "/api/notes",
        json={"title": "Python Note", "body": "About Python", "tags": ["python"]},
        headers=HEADERS,
    )
    client.post(
        "/api/notes",
        json={"title": "JS Note", "body": "About JS", "tags": ["javascript"]},
        headers=HEADERS,
    )

    resp = client.get("/api/notes?tag=python", headers=HEADERS)
    results = resp.json()
    assert len(results) == 1
    assert results[0]["title"] == "Python Note"


def test_search_by_keyword_in_title():
    client.post(
        "/api/notes",
        json={"title": "FastAPI Tutorial", "body": "Learn FastAPI"},
        headers=HEADERS,
    )
    client.post(
        "/api/notes",
        json={"title": "React Guide", "body": "Learn React"},
        headers=HEADERS,
    )

    resp = client.get("/api/notes?q=FastAPI", headers=HEADERS)
    results = resp.json()
    assert len(results) == 1
    assert results[0]["title"] == "FastAPI Tutorial"


def test_search_by_keyword_in_body():
    client.post(
        "/api/notes",
        json={"title": "Setup", "body": "Install PostgreSQL and configure it"},
        headers=HEADERS,
    )

    resp = client.get("/api/notes?q=PostgreSQL", headers=HEADERS)
    results = resp.json()
    assert len(results) == 1
