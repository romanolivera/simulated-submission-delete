const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";
const API_KEY = process.env.NEXT_PUBLIC_API_KEY || "dev-api-key-change-me";

interface ShortenResult {
  short_code: string;
  short_url: string;
  original_url: string;
}

interface URLItem {
  short_code: string;
  original_url: string;
  clicks: number;
  created_at: string;
}

const headers = {
  "Content-Type": "application/json",
  "X-API-Key": API_KEY,
};

export async function shortenUrl(url: string): Promise<ShortenResult> {
  const res = await fetch(`${API_BASE}/api/shorten`, {
    method: "POST",
    headers,
    body: JSON.stringify({ url }),
  });
  if (!res.ok) {
    const err = await res.json().catch(() => null);
    throw new Error(err?.detail || `Failed to shorten URL: ${res.status}`);
  }
  return res.json();
}

export async function fetchUrls(): Promise<URLItem[]> {
  const res = await fetch(`${API_BASE}/api/urls`, { headers });
  if (!res.ok) throw new Error(`Failed to fetch URLs: ${res.status}`);
  return res.json();
}
