# Architecture Decisions

## Backend

```
backend/
  main.py           # FastAPI app entry point, middleware, CORS
  database.py        # SQLite connection, schema init, helpers
  auth.py            # API key dependency
  routes/
    notes.py         # All note endpoints
  models/
    schemas.py       # Pydantic models for request/response
```

The backend runs on port 8000 by default. CORS is configured to allow the frontend origin.

## Frontend

```
frontend/
  src/
    app/
      page.tsx       # Main notes list with search
      notes/
        new/page.tsx # Create note form
        [id]/
          edit/page.tsx # Edit note form
    lib/
      api.ts         # API client functions
    components/
      NoteCard.tsx
      NoteForm.tsx
      SearchBar.tsx
      TagFilter.tsx
```

## Database Schema

```sql
CREATE TABLE notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    body TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT (datetime('now')),
    updated_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE note_tags (
    note_id INTEGER NOT NULL,
    tag TEXT NOT NULL,
    PRIMARY KEY (note_id, tag),
    FOREIGN KEY (note_id) REFERENCES notes(id) ON DELETE CASCADE
);

CREATE INDEX idx_note_tags_tag ON note_tags(tag);
```

Foreign key with CASCADE delete ensures tags are cleaned up when a note is deleted. The composite primary key on `note_tags` prevents duplicate tags per note.
