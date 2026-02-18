"""Tests for the URL Shortener API endpoints."""

import tempfile

import pytest
from fastapi.testclient import TestClient

import database

_tmp = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
database.DB_PATH = _tmp.name
_tmp.close()

from main import app  # noqa: E402

client = TestClient(app)
HEADERS = {"X-API-Key": "dev-api-key-change-me"}
VALID_URL = "https://example.com/some/long/path?param=value"


@pytest.fixture(autouse=True)
def reset_db():
    database.init_db()
    conn = database.get_connection()
    conn.execute("DELETE FROM urls")
    conn.commit()
    conn.close()
    yield


# --- Authentication ---

def test_create_without_api_key_returns_422():
    resp = client.post("/api/shorten", json={"url": VALID_URL})
    assert resp.status_code == 422


def test_create_with_wrong_api_key_returns_401():
    resp = client.post(
        "/api/shorten",
        json={"url": VALID_URL},
        headers={"X-API-Key": "wrong"},
    )
    assert resp.status_code == 401


def test_redirect_does_not_require_auth():
    # Create a URL first
    resp = client.post("/api/shorten", json={"url": VALID_URL}, headers=HEADERS)
    code = resp.json()["short_code"]

    # Redirect without auth should work
    redirect_resp = client.get(f"/{code}", follow_redirects=False)
    assert redirect_resp.status_code == 301


# --- Create ---

def test_create_short_url():
    resp = client.post("/api/shorten", json={"url": VALID_URL}, headers=HEADERS)
    assert resp.status_code == 200
    data = resp.json()
    assert "short_code" in data
    assert data["original_url"] == VALID_URL
    assert len(data["short_code"]) == 6


def test_create_invalid_url_no_scheme():
    resp = client.post(
        "/api/shorten",
        json={"url": "example.com/path"},
        headers=HEADERS,
    )
    assert resp.status_code == 422


def test_create_empty_url():
    resp = client.post("/api/shorten", json={"url": ""}, headers=HEADERS)
    assert resp.status_code == 422


def test_create_duplicate_url_returns_same_code():
    resp1 = client.post("/api/shorten", json={"url": VALID_URL}, headers=HEADERS)
    resp2 = client.post("/api/shorten", json={"url": VALID_URL}, headers=HEADERS)
    assert resp1.json()["short_code"] == resp2.json()["short_code"]


# --- Redirect ---

def test_redirect_to_original_url():
    create_resp = client.post(
        "/api/shorten", json={"url": VALID_URL}, headers=HEADERS
    )
    code = create_resp.json()["short_code"]

    redirect_resp = client.get(f"/{code}", follow_redirects=False)
    assert redirect_resp.status_code == 301
    assert redirect_resp.headers["location"] == VALID_URL


def test_redirect_invalid_code_returns_404():
    resp = client.get("/nonexistent", follow_redirects=False)
    assert resp.status_code == 404


# --- Stats ---

def test_stats_returns_click_count():
    create_resp = client.post(
        "/api/shorten", json={"url": VALID_URL}, headers=HEADERS
    )
    code = create_resp.json()["short_code"]

    # Click twice
    client.get(f"/{code}", follow_redirects=False)
    client.get(f"/{code}", follow_redirects=False)

    stats_resp = client.get(f"/api/urls/{code}/stats", headers=HEADERS)
    assert stats_resp.status_code == 200
    assert stats_resp.json()["clicks"] == 2


def test_stats_nonexistent_code_returns_404():
    resp = client.get("/api/urls/nope00/stats", headers=HEADERS)
    assert resp.status_code == 404


def test_stats_requires_auth():
    resp = client.get("/api/urls/abc123/stats")
    assert resp.status_code == 422


# --- List ---

def test_list_urls():
    client.post(
        "/api/shorten",
        json={"url": "https://example.com/a"},
        headers=HEADERS,
    )
    client.post(
        "/api/shorten",
        json={"url": "https://example.com/b"},
        headers=HEADERS,
    )

    resp = client.get("/api/urls", headers=HEADERS)
    assert resp.status_code == 200
    assert len(resp.json()) == 2
