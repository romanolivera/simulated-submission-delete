"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { fetchUrls } from "../../lib/api";

interface URLItem {
  short_code: string;
  original_url: string;
  clicks: number;
  created_at: string;
}

export default function DashboardPage() {
  const [urls, setUrls] = useState<URLItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const loadUrls = async () => {
    try {
      const data = await fetchUrls();
      setUrls(data);
      setError("");
    } catch {
      setError("Failed to load URLs. Is the backend running?");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadUrls();
    const interval = setInterval(loadUrls, 30_000); // Refresh every 30s
    return () => clearInterval(interval);
  }, []);

  return (
    <main className="max-w-3xl mx-auto p-6">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-2xl font-bold">Dashboard</h1>
        <Link href="/" className="text-sm text-blue-600 hover:underline">
          Shorten URL
        </Link>
      </div>

      {error && <p className="text-red-600 text-sm mb-4">{error}</p>}
      {loading && <p className="text-gray-500">Loading...</p>}

      {!loading && urls.length === 0 && (
        <p className="text-gray-500">No URLs shortened yet.</p>
      )}

      {urls.length > 0 && (
        <table className="w-full text-sm">
          <thead>
            <tr className="border-b text-left">
              <th className="py-2 pr-4">Short Code</th>
              <th className="py-2 pr-4">Original URL</th>
              <th className="py-2 pr-4 text-right">Clicks</th>
              <th className="py-2 text-right">Created</th>
            </tr>
          </thead>
          <tbody>
            {urls.map((u) => (
              <tr key={u.short_code} className="border-b">
                <td className="py-2 pr-4 font-mono">{u.short_code}</td>
                <td className="py-2 pr-4 truncate max-w-[300px]">
                  {u.original_url}
                </td>
                <td className="py-2 pr-4 text-right">{u.clicks}</td>
                <td className="py-2 text-right text-gray-500">
                  {new Date(u.created_at).toLocaleDateString()}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </main>
  );
}
