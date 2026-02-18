"""API key authentication dependency."""

import os

from fastapi import Header, HTTPException

API_KEY = os.environ.get("API_KEY", "dev-api-key-change-me")


def require_api_key(x_api_key: str = Header(..., alias="X-API-Key")):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")
