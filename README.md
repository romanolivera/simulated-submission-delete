# Backend Developer Challenge — Submission

## About Me

I'm a backend developer with 3 years of experience building Python APIs and React frontends. I've worked primarily with FastAPI, Django, and Next.js in startup environments where I owned features end-to-end, from database design through deployment.

## Approach Overview

Both projects follow the same architectural pattern: a layered FastAPI backend (routes, services, database) with SQLite persistence and a Next.js frontend. I kept things intentionally simple because the challenge is about clean execution, not feature complexity.

### Project A: Notes API (Manual Build)

A CRUD notes application with tagging and search. Key decisions:
- **Tags as a junction table** instead of JSON-in-a-column, for cleaner search queries
- **Raw SQL over ORM** since the schema is small and I wanted transparent data access
- **Pydantic validation** for input with clear error messages on all edge cases
- Built entirely by hand; no AI tools used

### Project B: URL Shortener (AI-Assisted Build)

A URL shortener with click tracking. Key decisions:
- **Random base62 codes** rather than sequential IDs (avoids leaking link count)
- **Duplicate detection** via UNIQUE constraint on original_url (returns existing code instead of creating duplicates)
- **Public redirects, authenticated management** (creation and stats require API key, redirects are open)

For this project I used Claude Sonnet 4 as my AI tool. Full conversation transcripts are in `project-b-ai-assisted/prompts/`. The AI handled scaffolding and boilerplate; I made the architectural decisions and refined the output. See `project-b-ai-assisted/docs/ai-usage-log.md` for a detailed breakdown of what I accepted, modified, and rejected.

## How to Run

### Backend (both projects)

```bash
cd project-a-manual/backend   # or project-b-ai-assisted/backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

### Frontend (both projects)

```bash
cd project-a-manual/frontend   # or project-b-ai-assisted/frontend
npm install
npm run dev
```

Frontend runs on http://localhost:3000, backend on http://localhost:8000.

### Running Tests

```bash
cd project-a-manual/tests    # or project-b-ai-assisted/tests
# Make sure backend dependencies are installed
pytest -v
```

## Repository Structure

```
/project-a-manual/
  /docs/          Planning notes, architecture decisions
  /backend/       FastAPI application (Python)
  /frontend/      Next.js application (TypeScript)
  /tests/         Backend test suite
/project-b-ai-assisted/
  /docs/          Planning notes, AI usage log
  /prompts/       Full AI conversation transcripts
  /backend/       FastAPI application (Python)
  /frontend/      Next.js application (TypeScript)
  /tests/         Backend test suite
/resume.pdf
/README.md        This file
```
