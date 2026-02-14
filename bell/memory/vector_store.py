from __future__ import annotations


def semantic_search(namespace: str, query: str, limit: int = 5) -> list[dict[str, str]]:
    """Placeholder vector search interface for FAISS/Chroma wiring."""
    return [
        {
            "namespace": namespace,
            "query": query,
            "content": "No vector backend configured in scaffold",
            "score": "0.0",
        }
    ][:limit]
