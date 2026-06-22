from __future__ import annotations

import re

from contracts.knowledge_sufficiency import KnownLesson, NeedTeacherInput
from contracts.lesson_brief import LessonBrief

_LESSON_CODE_PATTERN = re.compile(r"^L\d+$")
_KNOWN_LESSON_KEYS = frozenset(
    {
        ("P4", "Related Rates"),
        ("P4", "L07 - Related Rates"),
    }
)
_INTRODUCTION = "I need a little more information before generating this worksheet."


class KnowledgeSufficiencyChecker:
    def check(self, lesson_brief: LessonBrief) -> KnownLesson | NeedTeacherInput:
        lesson_key = (lesson_brief.course.upper(), lesson_brief.lesson)
        if lesson_key in _KNOWN_LESSON_KEYS:
            return KnownLesson()

        if _LESSON_CODE_PATTERN.fullmatch(lesson_brief.lesson):
            return NeedTeacherInput(
                decision="INSUFFICIENT_INFORMATION",
                introduction=_INTRODUCTION,
                questions=(
                    "What topic does this lesson cover?",
                    "Any important examples or techniques that must be included?",
                    "Anything that should NOT be taught in this lesson?",
                ),
            )

        return NeedTeacherInput(
            decision="UNKNOWN",
            introduction=_INTRODUCTION,
            questions=(
                "What subtopics or techniques should this lesson cover?",
                "Any important examples or techniques that must be included?",
                "Anything that should NOT be taught in this lesson?",
            ),
        )
