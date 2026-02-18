"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import NoteCard from "../components/NoteCard";
import SearchBar from "../components/SearchBar";
import TagFilter from "../components/TagFilter";
import { fetchNotes } from "../lib/api";

interface Note {
  id: number;
  title: string;
  body: string;
  tags: string[];
  created_at: string;
  updated_at: string;
}

export default function HomePage() {
  const [notes, setNotes] = useState<Note[]>([]);
  const [allTags, setAllTags] = useState<string[]>([]);
  const [activeTag, setActiveTag] = useState<string | null>(null);
  const [searchQuery, setSearchQuery] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const loadNotes = async (tag?: string, q?: string) => {
    setLoading(true);
    setError("");
    try {
      const data = await fetchNotes({ tag: tag || undefined, q: q || undefined });
      setNotes(data);
      if (!tag && !q) {
        const tags = [...new Set(data.flatMap((n) => n.tags))].sort();
        setAllTags(tags);
      }
    } catch (err) {
      setError("Failed to load notes. Is the backend running?");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadNotes();
  }, []);

  const handleTagSelect = (tag: string | null) => {
    setActiveTag(tag);
    setSearchQuery("");
    loadNotes(tag || undefined);
  };

  const handleSearch = (q: string) => {
    setSearchQuery(q);
    setActiveTag(null);
    loadNotes(undefined, q || undefined);
  };

  return (
    <main className="max-w-3xl mx-auto p-6">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-2xl font-bold">Notes</h1>
        <Link
          href="/notes/new"
          className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
        >
          New Note
        </Link>
      </div>

      <div className="space-y-4 mb-6">
        <SearchBar onSearch={handleSearch} />
        <TagFilter tags={allTags} activeTag={activeTag} onSelect={handleTagSelect} />
      </div>

      {error && <p className="text-red-600 text-sm">{error}</p>}
      {loading && <p className="text-gray-500">Loading...</p>}

      {!loading && notes.length === 0 && (
        <p className="text-gray-500">No notes found.</p>
      )}

      <div className="space-y-3">
        {notes.map((note) => (
          <NoteCard
            key={note.id}
            {...note}
            onDelete={() => loadNotes(activeTag || undefined, searchQuery || undefined)}
          />
        ))}
      </div>
    </main>
  );
}
