from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class SkillState(str, Enum):
    DRAFT = "draft"
    VALIDATED = "validated"
    ACTIVE = "active"
    DEPRECATED = "deprecated"


@dataclass(slots=True)
class Skill:
    name: str
    state: SkillState
    steps_json: str
    failure_notes: str = ""
    success_rate: float = 0.0
