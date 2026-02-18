"use client";

import Link from "next/link";
import { deleteNote } from "../lib/api";

interface NoteCardProps {
  id: number;
  title: string;
  body: string;
  tags: string[];
  updated_at: string;
  onDelete: () => void;
}

export default function NoteCard({
  id,
  title,
  body,
  tags,
  updated_at,
  onDelete,
}: NoteCardProps) {
  const handleDelete = async () => {
    if (!confirm("Delete this note?")) return;
    await deleteNote(id);
    onDelete();
  };

  return (
    <div className="border rounded-lg p-4 hover:shadow-md transition-shadow">
      <div className="flex justify-between items-start mb-2">
        <h3 className="text-lg font-semibold">{title}</h3>
        <span className="text-xs text-gray-500">
          {new Date(updated_at).toLocaleDateString()}
        </span>
      </div>
      <p className="text-gray-700 text-sm mb-3 line-clamp-3">{body}</p>
      {tags.length > 0 && (
        <div className="flex gap-1 flex-wrap mb-3">
          {tags.map((tag) => (
            <span
              key={tag}
              className="bg-blue-100 text-blue-800 text-xs px-2 py-0.5 rounded"
            >
              {tag}
            </span>
          ))}
        </div>
      )}
      <div className="flex gap-2">
        <Link
          href={`/notes/${id}/edit`}
          className="text-sm text-blue-600 hover:underline"
        >
          Edit
        </Link>
        <button
          onClick={handleDelete}
          className="text-sm text-red-600 hover:underline"
        >
          Delete
        </button>
      </div>
    </div>
  );
}
