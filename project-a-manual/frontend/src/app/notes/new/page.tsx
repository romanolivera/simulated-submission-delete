"use client";

import { useRouter } from "next/navigation";
import NoteForm from "../../../components/NoteForm";
import { createNote } from "../../../lib/api";

export default function NewNotePage() {
  const router = useRouter();

  const handleSubmit = async (data: {
    title: string;
    body: string;
    tags: string[];
  }) => {
    await createNote(data);
    router.push("/");
  };

  return (
    <main className="max-w-3xl mx-auto p-6">
      <h1 className="text-2xl font-bold mb-6">Create Note</h1>
      <NoteForm onSubmit={handleSubmit} submitLabel="Create Note" />
    </main>
  );
}
