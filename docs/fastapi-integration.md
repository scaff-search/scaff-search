# Building a Search Microservice with FastAPI + Scaff Search

Build a production-ready search microservice that proxies Scaff Search — with caching, rate limiting, and OpenAPI docs.

## Minimal Version (30 lines)

```python
from fastapi import FastAPI, Query
from pydantic import BaseModel
import httpx
from typing import List

app = FastAPI(title="Search Service", version="1.0.0")

class SearchResult(BaseModel):
    title: str
    url: str
    snippet: str

class SearchResponse(BaseModel):
    query: str
    results: List[SearchResult]
    count: int

@app.get("/search", response_model=SearchResponse)
async def search(
    q: str = Query(..., description="Search query"),
    num: int = Query(5, ge=1, le=20, description="Number of results")
):
    async with httpx.AsyncClient() as client:
        resp = await client.get(
            "https://search.scaff.dev/api/search",
            params={"q": q, "num": num},
            timeout=15
        )
    data = resp.json()
    results = data.get("results", [])
    return SearchResponse(query=q, results=results, count=len(results))

# Run: uvicorn main:app --reload
# Test: curl "http://localhost:8000/search?q=MCP+servers&num=5"
# Docs: http://localhost:8000/docs
```

## Production Version with Caching

```python
from fastapi import FastAPI, Query, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import httpx, hashlib, json, time
from typing import List, Optional

app = FastAPI(title="Search Service", version="2.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)

# Simple in-memory cache (use Redis in production)
_cache: dict = {}
CACHE_TTL = 300  # 5 minutes

class SearchResult(BaseModel):
    title: str
    url: str
    snippet: str

class SearchResponse(BaseModel):
    query: str
    results: List[SearchResult]
    count: int
    cached: bool = False

def _cache_key(q: str, num: int) -> str:
    return hashlib.md5(f"{q}:{num}".encode()).hexdigest()

@app.get("/search", response_model=SearchResponse)
async def search(
    q: str = Query(..., min_length=1, max_length=200),
    num: int = Query(5, ge=1, le=20)
):
    key = _cache_key(q, num)
    
    # Check cache
    if key in _cache:
        entry = _cache[key]
        if time.time() - entry["ts"] < CACHE_TTL:
            return SearchResponse(**entry["data"], cached=True)
    
    # Fetch from Scaff Search
    try:
        async with httpx.AsyncClient() as client:
            resp = await client.get(
                "https://search.scaff.dev/api/search",
                params={"q": q, "num": num},
                timeout=15
            )
        resp.raise_for_status()
    except httpx.TimeoutException:
        raise HTTPException(status_code=504, detail="Search timed out")
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=502, detail=f"Search backend error: {e.response.status_code}")
    
    results = resp.json().get("results", [])
    response_data = {"query": q, "results": results, "count": len(results)}
    
    # Cache result
    _cache[key] = {"data": response_data, "ts": time.time()}
    
    return SearchResponse(**response_data)

@app.get("/health")
async def health():
    return {"status": "ok"}
```

## Docker Deployment

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

```
# requirements.txt
fastapi>=0.111
uvicorn[standard]>=0.29
httpx>=0.27
pydantic>=2.7
```

```yaml
# docker-compose.yml
services:
  search:
    build: .
    ports:
      - "8000:8000"
    environment:
      - WORKERS=4
    command: uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

## Usage

```bash
# Start
docker-compose up -d

# Search
curl "http://localhost:8000/search?q=best+free+search+APIs+2026&num=5"

# Health check
curl "http://localhost:8000/health"

# OpenAPI docs
open http://localhost:8000/docs
```

## Scaff Search Backend

This microservice proxies **Scaff Search** — a free meta-search engine with no API key requirement.

- **API**: `https://search.scaff.dev/api/search?q=QUERY&num=N`
- **MCP**: `https://search.scaff.dev/mcp` (for Claude Code, Cursor, Windsurf)
- **Docs**: `https://search.scaff.dev/docs`
- **OpenAPI**: `https://search.scaff.dev/openapi.json`

## See Also

- [Python Quickstart](python-quickstart.md)
- [API Reference](api-reference.md)
- [Architecture](architecture.md)
