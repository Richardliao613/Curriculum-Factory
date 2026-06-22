from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

ALLOWED_LESSON_BRIEF_FIELDS: tuple[str, ...] = (
    "Course",
    "Lesson",
    "Duration",
    "Requirements",
)
REQUIRED_LESSON_BRIEF_FIELDS: tuple[str, ...] = (
    "Course",
    "Lesson",
    "Duration",
)


class LessonBriefError(Exception):
    """Base error for Lesson Brief failures."""


class LessonBriefParseError(LessonBriefError):
    """Raised when raw Lesson Brief input cannot be parsed."""


class LessonBriefValidationError(LessonBriefError):
    """Raised when parsed Lesson Brief data is invalid."""


@dataclass(frozen=True, slots=True)
class LessonBrief:
    course: str
    lesson: str
    duration: int
    requirements: tuple[str, ...] = field(default_factory=tuple)

    def __post_init__(self) -> None:
        object.__setattr__(self, "requirements", tuple(self.requirements))

    def to_dict(self) -> dict[str, Any]:
        return {
            "Course": self.course,
            "Lesson": self.lesson,
            "Duration": self.duration,
            "Requirements": list(self.requirements),
        }

    def to_display_text(self) -> str:
        if self.requirements:
            rendered_requirements = "\n".join(
                f"- {requirement}" for requirement in self.requirements
            )
        else:
            rendered_requirements = "[]"

        return (
            "Course:\n"
            f"{self.course}\n\n"
            "Lesson:\n"
            f"{self.lesson}\n\n"
            "Duration:\n"
            f"{self.duration}\n\n"
            "Requirements:\n"
            f"{rendered_requirements}"
        )

    def __str__(self) -> str:
        return self.to_display_text()
