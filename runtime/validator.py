from __future__ import annotations

import re
from typing import Mapping

from contracts.lesson_brief import (
    ALLOWED_LESSON_BRIEF_FIELDS,
    REQUIRED_LESSON_BRIEF_FIELDS,
    LessonBrief,
    LessonBriefValidationError,
)

_LESSON_CODE_PATTERN = re.compile(r"^[Ll](\d+)$")
_LESSON_WITH_TOPIC_PATTERN = re.compile(r"^([Ll]\d+)\s*(?:-|:)\s*(.+)$")
_AMBIGUOUS_LESSON_PATTERN = re.compile(r"^[Ll]\d+\s+.+$")
_POSITIVE_INTEGER_PATTERN = re.compile(r"^[0-9]+$")


def validate_lesson_brief(parsed_fields: Mapping[str, object]) -> LessonBrief:
    unknown_fields = sorted(set(parsed_fields) - set(ALLOWED_LESSON_BRIEF_FIELDS))
    if unknown_fields:
        raise LessonBriefValidationError(
            f"Unknown field: {unknown_fields[0]}."
        )

    for field_name in REQUIRED_LESSON_BRIEF_FIELDS:
        if field_name not in parsed_fields:
            raise LessonBriefValidationError(
                f"Missing required field: {field_name}."
            )

    course = _require_non_empty_text(parsed_fields.get("Course"), "Course")
    lesson = _canonicalize_lesson(
        _require_non_empty_text(parsed_fields.get("Lesson"), "Lesson")
    )
    duration = _parse_duration(parsed_fields.get("Duration"))
    requirements = _canonicalize_requirements(parsed_fields.get("Requirements", []))

    return LessonBrief(
        course=course,
        lesson=lesson,
        duration=duration,
        requirements=requirements,
    )


def _require_non_empty_text(value: object, field_name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise LessonBriefValidationError(f"Missing required field: {field_name}.")

    return _normalize_whitespace(value)


def _parse_duration(value: object) -> int:
    if not isinstance(value, str) or not value.strip():
        raise LessonBriefValidationError("Missing required field: Duration.")

    candidate = value.strip()
    if not _POSITIVE_INTEGER_PATTERN.fullmatch(candidate):
        raise LessonBriefValidationError(
            "Duration must be a positive integer in minutes."
        )

    duration = int(candidate)
    if duration <= 0:
        raise LessonBriefValidationError(
            "Duration must be a positive integer in minutes."
        )

    return duration


def _canonicalize_requirements(value: object) -> tuple[str, ...]:
    if value in (None, ""):
        return ()

    if not isinstance(value, list):
        raise LessonBriefValidationError(
            "Requirements must be provided as a list of items."
        )

    cleaned_requirements: list[str] = []
    for requirement in value:
        if not isinstance(requirement, str):
            raise LessonBriefValidationError("Requirements entries must be text.")

        cleaned = _normalize_whitespace(requirement)
        if not cleaned:
            raise LessonBriefValidationError("Requirements entries cannot be empty.")
        cleaned_requirements.append(cleaned)

    return tuple(cleaned_requirements)


def _canonicalize_lesson(raw_lesson: str) -> str:
    normalized_lesson = _normalize_whitespace(raw_lesson)

    lesson_with_topic = _LESSON_WITH_TOPIC_PATTERN.fullmatch(normalized_lesson)
    if lesson_with_topic:
        lesson_code = _canonicalize_lesson_code(lesson_with_topic.group(1))
        lesson_topic = _canonicalize_lesson_topic(lesson_with_topic.group(2))
        return f"{lesson_code} - {lesson_topic}"

    lesson_code_only = _LESSON_CODE_PATTERN.fullmatch(normalized_lesson)
    if lesson_code_only:
        return _canonicalize_lesson_code(normalized_lesson)

    if _AMBIGUOUS_LESSON_PATTERN.fullmatch(normalized_lesson):
        raise LessonBriefValidationError(
            "Malformed Lesson value. Use 'L##', 'Topic', 'L## - Topic', or 'L##: Topic'."
        )

    if normalized_lesson.startswith(("-", ":")) or normalized_lesson.endswith(("-", ":")):
        raise LessonBriefValidationError(
            "Malformed Lesson value. Use 'L##', 'Topic', 'L## - Topic', or 'L##: Topic'."
        )

    return normalized_lesson


def _canonicalize_lesson_code(raw_lesson_code: str) -> str:
    match = _LESSON_CODE_PATTERN.fullmatch(_normalize_whitespace(raw_lesson_code))
    if match is None:
        raise LessonBriefValidationError(
            "Malformed Lesson value. Use 'L##', 'Topic', 'L## - Topic', or 'L##: Topic'."
        )

    return f"L{match.group(1)}"


def _canonicalize_lesson_topic(raw_lesson_topic: str) -> str:
    topic = _normalize_whitespace(raw_lesson_topic)
    if not topic:
        raise LessonBriefValidationError(
            "Malformed Lesson value. Use 'L##', 'Topic', 'L## - Topic', or 'L##: Topic'."
        )

    return topic


def _normalize_whitespace(value: str) -> str:
    return " ".join(value.strip().split())
