from __future__ import annotations

import re

from contracts.lesson_brief import (
    ALLOWED_LESSON_BRIEF_FIELDS,
    LessonBriefParseError,
)

_FIELD_PATTERN = re.compile(r"^([A-Za-z][A-Za-z ]*?)\s*:\s*(.*)$")


def parse_lesson_brief_text(raw_text: str) -> dict[str, object]:
    if not raw_text or not raw_text.strip():
        raise LessonBriefParseError("Lesson Brief is empty.")

    parsed_fields: dict[str, object] = {}
    in_requirements_block = False

    for line_number, raw_line in enumerate(raw_text.splitlines(), start=1):
        stripped_line = raw_line.strip()

        if not stripped_line:
            continue

        field_match = _FIELD_PATTERN.match(stripped_line)
        if field_match:
            field_name = field_match.group(1).strip()
            field_value = field_match.group(2).strip()

            if field_name not in ALLOWED_LESSON_BRIEF_FIELDS:
                raise LessonBriefParseError(f"Unknown field: {field_name}.")

            if field_name in parsed_fields:
                raise LessonBriefParseError(f"Duplicated field: {field_name}.")

            if field_name == "Requirements":
                parsed_fields[field_name] = []
                in_requirements_block = True
                if field_value:
                    parsed_fields[field_name].append(field_value)
                continue

            parsed_fields[field_name] = field_value
            in_requirements_block = False
            continue

        if stripped_line.startswith("-"):
            if not in_requirements_block:
                raise LessonBriefParseError(
                    "Requirements entries must appear under 'Requirements:'."
                )

            requirement = stripped_line[1:].strip()
            if not requirement:
                raise LessonBriefParseError(
                    f"Malformed requirement entry on line {line_number}."
                )

            requirements = parsed_fields.get("Requirements")
            assert isinstance(requirements, list)
            requirements.append(requirement)
            continue

        raise LessonBriefParseError(
            f"Malformed input on line {line_number}: {stripped_line}"
        )

    if "Requirements" not in parsed_fields:
        parsed_fields["Requirements"] = []

    return parsed_fields
