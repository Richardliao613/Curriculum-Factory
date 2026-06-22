from __future__ import annotations

from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True, slots=True)
class KnownLesson:
    decision: Literal["KNOWN"] = "KNOWN"

    def to_display_text(self) -> str:
        return "Knowledge Status:\nKNOWN"


@dataclass(frozen=True, slots=True)
class NeedTeacherInput:
    decision: Literal["UNKNOWN", "INSUFFICIENT_INFORMATION"]
    introduction: str
    questions: tuple[str, ...]

    def to_display_text(self) -> str:
        rendered_questions = "\n".join(self.questions)
        return (
            "Knowledge Status:\n"
            f"{self.decision}\n\n"
            f"{self.introduction}\n\n"
            f"{rendered_questions}"
        )
