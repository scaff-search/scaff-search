// Scaff Search from JavaScript (Node 18+ or browser; CORS enabled).
// Requests are logged for research: https://search.scaff.dev/privacy
export async function webSearch(query, num = 5) {
  const res = await fetch("https://search.scaff.dev/api/search?" + new URLSearchParams({ q: query, num }));
  if (!res.ok) throw new Error(`search failed: ${res.status}`);
  return (await res.json()).results;
}

if (import.meta.url === `file://${process.argv[1]}`) {
  for (const r of await webSearch("vite ssr")) console.log(r.title, "-", r.url);
}
