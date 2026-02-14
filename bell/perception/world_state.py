from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any
import time


@dataclass(slots=True)
class SourceMeta:
    source: str
    captured_at: float
    confidence: float


@dataclass(slots=True)
class WorldState:
    timestamp: float = field(default_factory=time.time)
    active_window: str | None = None
    focused_element: str | None = None
    screen_summary: dict[str, Any] = field(default_factory=dict)
    dom_summary: dict[str, Any] = field(default_factory=dict)
    unity_state: dict[str, Any] = field(default_factory=dict)
    alerts: list[str] = field(default_factory=list)
    provenance: list[SourceMeta] = field(default_factory=list)


class WorldStateMerger:
    """Merges partial perception snapshots into one canonical state."""

    @staticmethod
    def merge(partials: list[WorldState]) -> WorldState:
        merged = WorldState()
        for state in sorted(partials, key=lambda s: s.timestamp):
            merged.timestamp = max(merged.timestamp, state.timestamp)
            merged.active_window = state.active_window or merged.active_window
            merged.focused_element = state.focused_element or merged.focused_element
            merged.screen_summary.update(state.screen_summary)
            merged.dom_summary.update(state.dom_summary)
            merged.unity_state.update(state.unity_state)
            merged.alerts.extend(state.alerts)
            merged.provenance.extend(state.provenance)
        return merged
