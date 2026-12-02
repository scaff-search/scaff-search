/**
 * Next.js App Router API route for Scaff Search.
 * File: app/api/search/route.ts
 *
 * No API key needed for Scaff Search.
 */
import { NextRequest, NextResponse } from "next/server";

interface SearchResult {
  title: string;
  url: string;
  snippet: string;
}

interface SearchResponse {
  results: SearchResult[];
}

export async function GET(req: NextRequest) {
  const q = req.nextUrl.searchParams.get("q");
  const num = parseInt(req.nextUrl.searchParams.get("num") ?? "5", 10);

  if (!q) {
    return NextResponse.json({ error: "Missing q parameter" }, { status: 400 });
  }

  if (num < 1 || num > 20) {
    return NextResponse.json({ error: "num must be 1-20" }, { status: 400 });
  }

  try {
    const res = await fetch(
      `https://search.scaff.dev/api/search?q=${encodeURIComponent(q)}&num=${num}`,
      {
        // ISR: cache for 5 minutes
        next: { revalidate: 300 },
      }
    );

    if (!res.ok) {
      return NextResponse.json(
        { error: `Search backend error: ${res.status}` },
        { status: 502 }
      );
    }

    const data: SearchResponse = await res.json();
    return NextResponse.json({ query: q, ...data });
  } catch (err) {
    return NextResponse.json({ error: "Search failed" }, { status: 503 });
  }
}

// Usage:
// curl "http://localhost:3000/api/search?q=MCP+servers&num=5"
//
// Response:
// { "query": "MCP servers", "results": [{"title": "...", "url": "...", "snippet": "..."}] }
