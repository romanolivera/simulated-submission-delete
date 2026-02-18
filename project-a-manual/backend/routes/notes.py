"""Notes CRUD endpoints."""

from fastapi import APIRouter, Depends, HTTPException, Query

from auth import require_api_key
from database import get_connection
from models.schemas import NoteCreate, NoteResponse, NoteUpdate

router = APIRouter(tags=["notes"], dependencies=[Depends(require_api_key)])


def _row_to_note(row, tags: list[str]) -> dict:
    return {
        "id": row["id"],
        "title": row["title"],
        "body": row["body"],
        "tags": tags,
        "created_at": row["created_at"],
        "updated_at": row["updated_at"],
    }


def _get_tags_for_note(conn, note_id: int) -> list[str]:
    rows = conn.execute(
        "SELECT tag FROM note_tags WHERE note_id = ? ORDER BY tag", (note_id,)
    ).fetchall()
    return [r["tag"] for r in rows]


def _set_tags(conn, note_id: int, tags: list[str]):
    conn.execute("DELETE FROM note_tags WHERE note_id = ?", (note_id,))
    for tag in set(tags):  # deduplicate
        tag = tag.strip().lower()
        if tag:
            conn.execute(
                "INSERT INTO note_tags (note_id, tag) VALUES (?, ?)", (note_id, tag)
            )


@router.get("/notes", response_model=list[NoteResponse])
def list_notes(
    tag: str | None = Query(None, description="Filter by tag"),
    q: str | None = Query(None, description="Search keyword in title or body"),
):
    conn = get_connection()
    try:
        if tag:
            rows = conn.execute(
                """
                SELECT DISTINCT n.* FROM notes n
                JOIN note_tags nt ON n.id = nt.note_id
                WHERE nt.tag = ?
                ORDER BY n.updated_at DESC
                """,
                (tag.strip().lower(),),
            ).fetchall()
        elif q:
            search_term = f"%{q}%"
            rows = conn.execute(
                """
                SELECT * FROM notes
                WHERE title LIKE ? OR body LIKE ?
                ORDER BY updated_at DESC
                """,
                (search_term, search_term),
            ).fetchall()
        else:
            rows = conn.execute(
                "SELECT * FROM notes ORDER BY updated_at DESC"
            ).fetchall()

        return [_row_to_note(r, _get_tags_for_note(conn, r["id"])) for r in rows]
    finally:
        conn.close()


@router.get("/notes/{note_id}", response_model=NoteResponse)
def get_note(note_id: int):
    conn = get_connection()
    try:
        row = conn.execute("SELECT * FROM notes WHERE id = ?", (note_id,)).fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="Note not found")
        return _row_to_note(row, _get_tags_for_note(conn, row["id"]))
    finally:
        conn.close()


@router.post("/notes", response_model=NoteResponse, status_code=201)
def create_note(note: NoteCreate):
    conn = get_connection()
    try:
        cursor = conn.execute(
            "INSERT INTO notes (title, body) VALUES (?, ?)",
            (note.title, note.body),
        )
        note_id = cursor.lastrowid
        _set_tags(conn, note_id, note.tags)
        conn.commit()

        row = conn.execute("SELECT * FROM notes WHERE id = ?", (note_id,)).fetchone()
        return _row_to_note(row, _get_tags_for_note(conn, note_id))
    finally:
        conn.close()


@router.put("/notes/{note_id}", response_model=NoteResponse)
def update_note(note_id: int, note: NoteUpdate):
    conn = get_connection()
    try:
        existing = conn.execute(
            "SELECT * FROM notes WHERE id = ?", (note_id,)
        ).fetchone()
        if not existing:
            raise HTTPException(status_code=404, detail="Note not found")

        new_title = note.title if note.title is not None else existing["title"]
        new_body = note.body if note.body is not None else existing["body"]

        conn.execute(
            """
            UPDATE notes SET title = ?, body = ?, updated_at = datetime('now')
            WHERE id = ?
            """,
            (new_title, new_body, note_id),
        )

        if note.tags is not None:
            _set_tags(conn, note_id, note.tags)

        conn.commit()
        row = conn.execute("SELECT * FROM notes WHERE id = ?", (note_id,)).fetchone()
        return _row_to_note(row, _get_tags_for_note(conn, note_id))
    finally:
        conn.close()


@router.delete("/notes/{note_id}", status_code=204)
def delete_note(note_id: int):
    conn = get_connection()
    try:
        row = conn.execute("SELECT id FROM notes WHERE id = ?", (note_id,)).fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="Note not found")
        conn.execute("DELETE FROM notes WHERE id = ?", (note_id,))
        conn.commit()
    finally:
        conn.close()
