from __future__ import annotations

from .world_state import SourceMeta, WorldState
import time


def extract_dom_state() -> WorldState:
    # Placeholder adapter for Playwright DOM extraction.
    return WorldState(
        timestamp=time.time(),
        dom_summary={"url": None, "title": None, "interactables": []},
        provenance=[SourceMeta(source="dom_parser", captured_at=time.time(), confidence=0.2)],
    )
