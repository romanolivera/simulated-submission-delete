const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api";
const API_KEY = process.env.NEXT_PUBLIC_API_KEY || "dev-api-key-change-me";

interface Note {
  id: number;
  title: string;
  body: string;
  tags: string[];
  created_at: string;
  updated_at: string;
}

interface NoteInput {
  title: string;
  body: string;
  tags?: string[];
}

const headers = {
  "Content-Type": "application/json",
  "X-API-Key": API_KEY,
};

export async function fetchNotes(params?: {
  tag?: string;
  q?: string;
}): Promise<Note[]> {
  const url = new URL(`${API_BASE}/notes`);
  if (params?.tag) url.searchParams.set("tag", params.tag);
  if (params?.q) url.searchParams.set("q", params.q);

  const res = await fetch(url.toString(), { headers });
  if (!res.ok) throw new Error(`Failed to fetch notes: ${res.status}`);
  return res.json();
}

export async function fetchNote(id: number): Promise<Note> {
  const res = await fetch(`${API_BASE}/notes/${id}`, { headers });
  if (!res.ok) throw new Error(`Note not found: ${res.status}`);
  return res.json();
}

export async function createNote(note: NoteInput): Promise<Note> {
  const res = await fetch(`${API_BASE}/notes`, {
    method: "POST",
    headers,
    body: JSON.stringify(note),
  });
  if (!res.ok) throw new Error(`Failed to create note: ${res.status}`);
  return res.json();
}

export async function updateNote(
  id: number,
  note: Partial<NoteInput>
): Promise<Note> {
  const res = await fetch(`${API_BASE}/notes/${id}`, {
    method: "PUT",
    headers,
    body: JSON.stringify(note),
  });
  if (!res.ok) throw new Error(`Failed to update note: ${res.status}`);
  return res.json();
}

export async function deleteNote(id: number): Promise<void> {
  const res = await fetch(`${API_BASE}/notes/${id}`, {
    method: "DELETE",
    headers,
  });
  if (!res.ok) throw new Error(`Failed to delete note: ${res.status}`);
}
