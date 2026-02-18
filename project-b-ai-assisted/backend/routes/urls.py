"""URL shortener endpoints."""

import sqlite3

from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import RedirectResponse

from auth import require_api_key
from database import get_connection
from models.schemas import ShortenRequest, ShortenResponse, URLListItem, URLStats
from shortcode import generate_short_code

router = APIRouter()


@router.post("/api/shorten", response_model=ShortenResponse, dependencies=[Depends(require_api_key)])
def create_short_url(payload: ShortenRequest, request: Request):
    conn = get_connection()
    try:
        code = generate_short_code()
        try:
            conn.execute(
                "INSERT INTO urls (short_code, original_url) VALUES (?, ?)",
                (code, payload.url),
            )
            conn.commit()
        except sqlite3.IntegrityError:
            # Duplicate URL: return the existing record
            row = conn.execute(
                "SELECT short_code FROM urls WHERE original_url = ?",
                (payload.url,),
            ).fetchone()
            if row:
                code = row["short_code"]
            else:
                # Short code collision (extremely rare): retry once
                code = generate_short_code()
                conn.execute(
                    "INSERT INTO urls (short_code, original_url) VALUES (?, ?)",
                    (code, payload.url),
                )
                conn.commit()

        base_url = str(request.base_url).rstrip("/")
        return ShortenResponse(
            short_code=code,
            short_url=f"{base_url}/{code}",
            original_url=payload.url,
        )
    finally:
        conn.close()


@router.get("/api/urls", response_model=list[URLListItem], dependencies=[Depends(require_api_key)])
def list_urls():
    conn = get_connection()
    try:
        rows = conn.execute(
            "SELECT short_code, original_url, clicks, created_at FROM urls ORDER BY created_at DESC"
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


@router.get("/api/urls/{code}/stats", response_model=URLStats, dependencies=[Depends(require_api_key)])
def get_stats(code: str):
    conn = get_connection()
    try:
        row = conn.execute(
            "SELECT short_code, original_url, clicks, created_at FROM urls WHERE short_code = ?",
            (code,),
        ).fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="Short code not found")
        return dict(row)
    finally:
        conn.close()


@router.get("/{code}")
def redirect_to_url(code: str):
    # Skip API-like paths
    if code in ("api", "health", "docs", "openapi.json"):
        raise HTTPException(status_code=404, detail="Not found")

    conn = get_connection()
    try:
        row = conn.execute(
            "SELECT original_url FROM urls WHERE short_code = ?", (code,)
        ).fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="Short code not found")

        # Increment click count atomically
        conn.execute(
            "UPDATE urls SET clicks = clicks + 1 WHERE short_code = ?", (code,)
        )
        conn.commit()

        return RedirectResponse(url=row["original_url"], status_code=301)
    finally:
        conn.close()
