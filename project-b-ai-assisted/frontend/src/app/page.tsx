"use client";

import { useState } from "react";
import Link from "next/link";
import URLForm from "../components/URLForm";

export default function HomePage() {
  const [refreshKey, setRefreshKey] = useState(0);

  return (
    <main className="max-w-2xl mx-auto p-6">
      <div className="flex justify-between items-center mb-8">
        <h1 className="text-2xl font-bold">URL Shortener</h1>
        <Link
          href="/dashboard"
          className="text-sm text-blue-600 hover:underline"
        >
          Dashboard
        </Link>
      </div>
      <URLForm onSuccess={() => setRefreshKey((k) => k + 1)} />
    </main>
  );
}
