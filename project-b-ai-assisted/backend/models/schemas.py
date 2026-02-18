"""Pydantic models for request validation and response serialization."""

from pydantic import BaseModel, Field, field_validator
from urllib.parse import urlparse


class ShortenRequest(BaseModel):
    url: str = Field(..., min_length=1)

    @field_validator("url")
    @classmethod
    def validate_url(cls, v: str) -> str:
        parsed = urlparse(v)
        if parsed.scheme not in ("http", "https"):
            raise ValueError("URL must include scheme (http:// or https://)")
        if not parsed.netloc:
            raise ValueError("URL must include a valid domain")
        return v


class ShortenResponse(BaseModel):
    short_code: str
    short_url: str
    original_url: str


class URLStats(BaseModel):
    short_code: str
    original_url: str
    clicks: int
    created_at: str


class URLListItem(BaseModel):
    short_code: str
    original_url: str
    clicks: int
    created_at: str
