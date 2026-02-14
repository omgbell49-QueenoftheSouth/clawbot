from __future__ import annotations

from .world_state import SourceMeta, WorldState
import time


def capture_screen_state() -> WorldState:
    # Placeholder adapter for MSS/OCR pipeline.
    return WorldState(
        timestamp=time.time(),
        active_window="unknown",
        screen_summary={"ocr_regions": [], "note": "screen adapter placeholder"},
        provenance=[SourceMeta(source="screen_capture", captured_at=time.time(), confidence=0.3)],
    )
