"use client";

import { useEffect, useState } from "react";
import { useParams, useRouter } from "next/navigation";
import NoteForm from "../../../../components/NoteForm";
import { fetchNote, updateNote } from "../../../../lib/api";

export default function EditNotePage() {
  const params = useParams();
  const router = useRouter();
  const noteId = Number(params.id);

  const [note, setNote] = useState<{
    title: string;
    body: string;
    tags: string[];
  } | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchNote(noteId)
      .then((data) => {
        setNote({ title: data.title, body: data.body, tags: data.tags });
        setLoading(false);
      })
      .catch(() => {
        setLoading(false);
      });
  }, [noteId]);

  const handleSubmit = async (data: {
    title: string;
    body: string;
    tags: string[];
  }) => {
    await updateNote(noteId, data);
    router.push("/");
  };

  if (loading) return <p className="p-6">Loading...</p>;
  if (!note) return <p className="p-6 text-red-600">Note not found.</p>;

  return (
    <main className="max-w-3xl mx-auto p-6">
      <h1 className="text-2xl font-bold mb-6">Edit Note</h1>
      <NoteForm
        initialTitle={note.title}
        initialBody={note.body}
        initialTags={note.tags}
        onSubmit={handleSubmit}
        submitLabel="Save Changes"
      />
    </main>
  );
}
