from __future__ import annotations

from .world_state import SourceMeta, WorldState
import time


def poll_unity_state() -> WorldState:
    # Placeholder adapter for Unity editor HTTP bridge.
    return WorldState(
        timestamp=time.time(),
        unity_state={"scene": None, "selected_object": None, "playmode": None},
        provenance=[SourceMeta(source="unity_bridge", captured_at=time.time(), confidence=0.2)],
    )
