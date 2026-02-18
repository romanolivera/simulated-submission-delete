# Prompt 2: Duplicate URL Handling
**Model:** Claude Sonnet 4
**Date:** 2026-02-15

## Prompt
> In my URL shortener, if someone submits the same long URL twice, I want to return the existing short code instead of creating a duplicate. How should I handle this in the create endpoint? I'm using raw SQL with SQLite.

## What I Got
Claude suggested two approaches:
1. Add a UNIQUE constraint on `original_url` and catch the IntegrityError
2. Do a SELECT before INSERT

It recommended option 1 as more robust.

## What I Changed
I went with option 1 (UNIQUE constraint + catch) but modified the error handling. Claude's version caught a generic `Exception`, I narrowed it to `sqlite3.IntegrityError` and then did a SELECT to return the existing record. Claude had it silently retrying, which didn't make sense for a duplicate case.

## Verdict
The architectural recommendation was good. The implementation needed refinement in error handling specifics.
