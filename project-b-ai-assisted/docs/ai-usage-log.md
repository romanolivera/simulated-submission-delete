# AI Usage Log — Project B

## Model Used
**Claude Sonnet 4** (via claude.ai web interface)

## Why I Chose This Model
Claude produces clean, idiomatic Python code and handles FastAPI patterns well. I've used it before and trust its output quality for backend work. It also respects constraints well when you specify them upfront (e.g., "use raw SQL, not SQLAlchemy").

## How I Used AI

### What I Asked AI to Generate
1. Initial FastAPI scaffold (main.py, database schema, route structure)
2. Short code generation logic (base62 encoding)
3. Pydantic models for request/response validation
4. Frontend API client and basic components
5. Test structure and initial test cases

### What I Modified After AI Output
- **Redirect endpoint:** AI initially used 302 (temporary redirect). Changed to 307 for GET and kept the status configurable, but ultimately used 301 (permanent) since that's the standard for URL shorteners.
- **Duplicate detection:** AI generated a separate lookup endpoint. I merged it into the create endpoint to return existing codes automatically.
- **Error messages:** Made all error responses more specific (e.g., "URL must include scheme (http:// or https://)" instead of generic "Invalid URL").
- **Click counter:** AI used a separate UPDATE query after SELECT. I combined into a single UPDATE with RETURNING to avoid race conditions.
- **Frontend:** Significantly reworked the dashboard component for better loading states and auto-refresh.

### What I Rejected
- AI suggested adding rate limiting middleware. Out of scope for this challenge.
- AI proposed a URL expiration feature with TTL. Not in requirements, so I left it out.
- AI generated overly verbose docstrings on every function. Kept only the ones that add clarity.

## Summary
AI handled about 60% of the initial code generation. I modified roughly half of what it produced and rejected a few suggestions that were out of scope. The architecture decisions (schema design, short code strategy, duplicate handling) were mine; AI helped execute them faster.
