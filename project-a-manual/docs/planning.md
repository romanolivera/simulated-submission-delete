# Project A: Notes API — Planning Document

## Requirements Analysis

The goal is a full-stack Notes application: a FastAPI backend with SQLite persistence and a Next.js frontend. Core operations are CRUD on text notes, plus search/filter capabilities.

Each note has:
- `title` (string, required)
- `body` (string, required)
- `tags` (list of strings, optional)
- `created_at` (auto-generated timestamp)
- `updated_at` (auto-updated timestamp)

## Approach

### Backend Architecture

I'll use a layered approach:
1. **Routes layer** (`routes/notes.py`): HTTP handling, request validation, response formatting
2. **Service layer** (`services/notes.py`): Business logic, search queries
3. **Database layer** (`database.py`): SQLite connection management, schema initialization

SQLite is the persistence layer. For tags (a list per note), I'll use a separate `note_tags` junction table rather than serializing JSON into a text column. This keeps queries clean and allows efficient tag-based filtering via JOINs.

Authentication is via API key in the `X-API-Key` header, checked by a FastAPI dependency.

### Frontend Architecture

Next.js app with:
- A main page listing notes with a search bar and tag filter chips
- A create/edit form as a separate page (or modal)
- API calls via fetch to the backend

### Alternatives Considered

**Tags storage:** I considered storing tags as a JSON array in a TEXT column. Simpler schema, but filtering by tag would require `json_each()` or LIKE queries, which are slower and harder to index. The junction table approach is more normalized and performs better for the search use case.

**ORM vs raw SQL:** I chose raw SQL with a thin helper layer. For a small project like this, an ORM (SQLAlchemy) adds setup overhead without much benefit. Raw SQL keeps the data access transparent and easy to reason about.

**Auth:** API key in header is the simplest viable approach. JWT or OAuth would be overengineering for this scope.

## API Contract

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| GET | `/api/notes` | Yes | List all notes (supports `?tag=` and `?q=` query params) |
| GET | `/api/notes/{id}` | Yes | Get single note by ID |
| POST | `/api/notes` | Yes | Create new note |
| PUT | `/api/notes/{id}` | Yes | Update existing note |
| DELETE | `/api/notes/{id}` | Yes | Delete note |

## Tradeoffs

- **No pagination** on the list endpoint. For a demo app with limited data this is fine; in production I'd add cursor-based pagination.
- **Single API key** rather than per-user keys. Keeps the scope manageable.
- **SQLite** means no concurrent write scaling, but it's perfect for a single-server demo.
