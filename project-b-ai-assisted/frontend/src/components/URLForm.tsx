"use client";

import { useState } from "react";
import { shortenUrl } from "../lib/api";

interface URLFormProps {
  onSuccess: () => void;
}

export default function URLForm({ onSuccess }: URLFormProps) {
  const [url, setUrl] = useState("");
  const [result, setResult] = useState<{ short_url: string } | null>(null);
  const [error, setError] = useState("");
  const [submitting, setSubmitting] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError("");
    setResult(null);
    setSubmitting(true);
    try {
      const data = await shortenUrl(url);
      setResult({ short_url: data.short_url });
      setUrl("");
      onSuccess();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Something went wrong");
    } finally {
      setSubmitting(false);
    }
  };

  const copyToClipboard = async () => {
    if (!result) return;
    await navigator.clipboard.writeText(result.short_url);
  };

  return (
    <div className="space-y-4">
      <form onSubmit={handleSubmit} className="flex gap-2">
        <input
          type="text"
          value={url}
          onChange={(e) => setUrl(e.target.value)}
          placeholder="Paste a long URL here..."
          required
          className="flex-1 border rounded px-3 py-2"
        />
        <button
          type="submit"
          disabled={submitting}
          className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700 disabled:opacity-50"
        >
          {submitting ? "Shortening..." : "Shorten"}
        </button>
      </form>

      {error && <p className="text-red-600 text-sm">{error}</p>}

      {result && (
        <div className="bg-green-50 border border-green-200 rounded p-3 flex items-center justify-between">
          <span className="text-green-800 font-mono text-sm">
            {result.short_url}
          </span>
          <button
            onClick={copyToClipboard}
            className="text-sm text-green-700 hover:underline"
          >
            Copy
          </button>
        </div>
      )}
    </div>
  );
}
