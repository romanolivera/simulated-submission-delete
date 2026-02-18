# Prompt 4: Test Suite
**Model:** Claude Sonnet 4
**Date:** 2026-02-16

## Prompt
> Write pytest tests for my URL shortener API. Test these scenarios:
> - Create a short URL successfully
> - Create with invalid URL (no scheme)
> - Create duplicate URL returns same code
> - Redirect works
> - Redirect with invalid code returns 404
> - Stats endpoint returns correct click count
> - Auth required for creation and stats but not for redirect
>
> Use FastAPI TestClient. My app is in main.py, database in database.py. The API key is set via API_KEY env var, defaulting to "dev-api-key-change-me".

## What I Got
Complete test file with all requested scenarios plus a few extras (empty URL, very long URL). Used pytest fixtures for DB reset.

## What I Changed
- Fixed the DB isolation: Claude's version imported `database` but didn't patch `DB_PATH` to use a temp file. Tests would have mutated the dev database.
- Added the `reset_db` fixture with proper cleanup between tests
- Removed the "very long URL" test since there's no length limit in the spec

## Verdict
Good coverage of the scenarios I listed. The critical miss was database isolation in tests; that's a common oversight in AI-generated test code. Always verify test isolation manually.
