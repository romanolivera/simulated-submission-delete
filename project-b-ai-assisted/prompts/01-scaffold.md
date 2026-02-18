# Prompt 1: Project Scaffold
**Model:** Claude Sonnet 4
**Date:** 2026-02-15

## Prompt
> I'm building a URL shortener with FastAPI and SQLite. Here's what I need:
>
> - POST endpoint to create a short URL from a long URL
> - GET endpoint that redirects short code to original URL (public, no auth)
> - GET endpoint for click stats (authenticated via API key header)
> - SQLite for persistence
> - Short codes should be random base62, 6 characters
>
> Give me the project structure and initial code for main.py, database.py, and the route file. Use raw SQL (no ORM). Include proper error handling.

## What I Got
Claude generated the full scaffold with main.py, database.py, and routes/urls.py. The code was clean and followed FastAPI conventions. It created the schema with a `urls` table and included the base62 generation logic.

## What I Changed
- Moved the short code generation into a separate helper function instead of inline in the route
- Changed the redirect from 302 to 301
- Added `PRAGMA foreign_keys = ON` to the connection setup (Claude omitted it, though not strictly needed here since there's only one table)
- Removed the overly verbose module-level docstrings Claude added

## Verdict
Good starting point. The structure was correct and saved me the boilerplate setup time. Required minor adjustments but nothing fundamentally wrong.
