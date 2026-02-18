import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "URL Shortener",
  description: "Shorten URLs and track clicks",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className="bg-gray-50 text-gray-900 min-h-screen">{children}</body>
    </html>
  );
}
