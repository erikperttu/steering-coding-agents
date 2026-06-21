// Typed browser client for the Marker bookmark API.
// One thin wrapper per route; no state, no caching, callers own that.

export interface Bookmark {
  id: number;
  url: string;
  title: string | null;
}

export async function createBookmark(url: string, title?: string): Promise<{ id: number }> {
  const res = await fetch("/bookmarks", {
    method: "POST",
    body: JSON.stringify({ url, title }),
  });
  return res.json();
}

export async function listBookmarks(): Promise<Bookmark[]> {
  const res = await fetch("/bookmarks");
  return res.json();
}
