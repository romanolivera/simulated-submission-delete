# Project B: URL Shortener — Planning Document

## Requirements Analysis

A URL shortener service: accept a long URL, produce a short code, redirect visitors, and track click counts. Backend in FastAPI with SQLite, frontend in Next.js.

Core operations:
- **Create:** POST a long URL, get back a short code
- **Redirect:** GET the short code, 301 redirect to original URL (public, no auth)
- **Stats:** GET click count for a short code (authenticated)

## Approach

### Backend Architecture

Same layered pattern as Project A:
1. **Routes layer:** HTTP handling and validation
2. **Service layer:** Short code generation, click tracking, duplicate detection
3. **Database layer:** SQLite schema and helpers

Short code generation: I'll use a base62 encoding of a random 6-byte value. This gives ~56 billion unique codes, which is more than enough. If a collision happens (unlikely), retry once.

For redirects, the endpoint is public (no API key). Creation and stats require auth.

### Edge Cases

- **Duplicate URLs:** If someone shortens the same URL twice, return the existing short code rather than creating a duplicate.
- **Invalid URLs:** Validate URL format before accepting (must have scheme and netloc).
- **Missing/expired codes:** Return 404 with clear error message.
- **Click counting:** Increment atomically on each redirect to avoid race conditions. SQLite handles this fine for single-server deployments.

### Frontend Architecture

- Main page: form to paste a URL and get the short version
- Dashboard page: table of created URLs with click counts, auto-refreshing

### Alternatives Considered

**Short code strategy:** I considered using an auto-increment ID encoded in base62. Simpler and guaranteed unique, but it leaks information about total link count. Random codes are better for a production-like service.

**Click tracking:** I considered a separate `clicks` table with timestamps for analytics. For this scope, a simple counter column is sufficient. A full analytics table would be the right call if we needed time-series data.

**Caching redirects:** For a high-traffic shortener, you'd cache popular codes in Redis. Unnecessary here.

## API Contract

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/api/shorten` | Yes | Create short URL from long URL |
| GET | `/{code}` | No | Redirect to original URL (public) |
| GET | `/api/urls` | Yes | List all shortened URLs with stats |
| GET | `/api/urls/{code}/stats` | Yes | Get click count for a specific code |

## AI Tools Used

I used Claude (Sonnet 4) via the web interface for this project. My approach: use AI to scaffold boilerplate and handle repetitive patterns, then review and modify every piece of output before committing. Full conversation transcripts are in `/prompts/`.

I chose Claude over ChatGPT because it tends to produce cleaner Python and follows FastAPI conventions more closely in my experience.
