from __future__ import annotations

import unittest

from contracts.lesson_brief import (
    LessonBriefParseError,
    LessonBriefValidationError,
)
from runtime.parser import parse_lesson_brief_text
from runtime.validator import validate_lesson_brief


def canonicalize(raw_text: str):
    return validate_lesson_brief(parse_lesson_brief_text(raw_text))


class LessonBriefTests(unittest.TestCase):
    def test_valid_lesson_brief_produces_canonical_object(self) -> None:
        lesson_brief = canonicalize(
            "\n".join(
                [
                    "Course: P4",
                    "Lesson: L07: Related Rates",
                    "Duration: 90",
                    "Requirements:",
                    "- Leave homework blank",
                    "- Minimalist worksheet",
                ]
            )
        )

        self.assertEqual(lesson_brief.course, "P4")
        self.assertEqual(lesson_brief.lesson, "L07 - Related Rates")
        self.assertEqual(lesson_brief.duration, 90)
        self.assertEqual(
            lesson_brief.requirements,
            ("Leave homework blank", "Minimalist worksheet"),
        )

    def test_supported_lesson_formats_are_accepted(self) -> None:
        test_cases = {
            "L07": "L07",
            "Related Rates": "Related Rates",
            "L07 - Related Rates": "L07 - Related Rates",
            "L07: Related Rates": "L07 - Related Rates",
        }

        for raw_lesson, expected in test_cases.items():
            with self.subTest(raw_lesson=raw_lesson):
                lesson_brief = canonicalize(
                    "\n".join(
                        [
                            "Course: P4",
                            f"Lesson: {raw_lesson}",
                            "Duration: 90",
                        ]
                    )
                )
                self.assertEqual(lesson_brief.lesson, expected)

    def test_missing_course_is_rejected(self) -> None:
        with self.assertRaisesRegex(
            LessonBriefValidationError,
            "Missing required field: Course.",
        ):
            canonicalize(
                "\n".join(
                    [
                        "Lesson: L07 - Related Rates",
                        "Duration: 90",
                    ]
                )
            )

    def test_missing_lesson_is_rejected(self) -> None:
        with self.assertRaisesRegex(
            LessonBriefValidationError,
            "Missing required field: Lesson.",
        ):
            canonicalize(
                "\n".join(
                    [
                        "Course: P4",
                        "Duration: 90",
                    ]
                )
            )

    def test_missing_duration_is_rejected(self) -> None:
        with self.assertRaisesRegex(
            LessonBriefValidationError,
            "Missing required field: Duration.",
        ):
            canonicalize(
                "\n".join(
                    [
                        "Course: P4",
                        "Lesson: L07 - Related Rates",
                    ]
                )
            )

    def test_invalid_duration_is_rejected(self) -> None:
        with self.assertRaisesRegex(
            LessonBriefValidationError,
            "Duration must be a positive integer in minutes.",
        ):
            canonicalize(
                "\n".join(
                    [
                        "Course: P4",
                        "Lesson: L07 - Related Rates",
                        "Duration: 0",
                    ]
                )
            )

    def test_empty_requirements_default_to_empty_list(self) -> None:
        lesson_brief = canonicalize(
            "\n".join(
                [
                    "Course: P4",
                    "Lesson: Related Rates",
                    "Duration: 90",
                    "Requirements:",
                ]
            )
        )

        self.assertEqual(lesson_brief.requirements, ())

    def test_malformed_lesson_is_rejected(self) -> None:
        with self.assertRaisesRegex(
            LessonBriefValidationError,
            "Malformed Lesson value.",
        ):
            canonicalize(
                "\n".join(
                    [
                        "Course: P4",
                        "Lesson: L07 Related Rates",
                        "Duration: 90",
                    ]
                )
            )

    def test_duplicated_field_is_rejected(self) -> None:
        with self.assertRaisesRegex(
            LessonBriefParseError,
            "Duplicated field: Course.",
        ):
            canonicalize(
                "\n".join(
                    [
                        "Course: P4",
                        "Course: P3",
                        "Lesson: L07 - Related Rates",
                        "Duration: 90",
                    ]
                )
            )

    def test_unknown_field_is_rejected(self) -> None:
        with self.assertRaisesRegex(
            LessonBriefParseError,
            "Unknown field: Topic.",
        ):
            canonicalize(
                "\n".join(
                    [
                        "Course: P4",
                        "Lesson: L07 - Related Rates",
                        "Duration: 90",
                        "Topic: Related Rates",
                    ]
                )
            )

    def test_malformed_input_is_rejected(self) -> None:
        with self.assertRaisesRegex(
            LessonBriefParseError,
            "Malformed input on line 2: Lesson L07",
        ):
            canonicalize(
                "\n".join(
                    [
                        "Course: P4",
                        "Lesson L07",
                        "Duration: 90",
                    ]
                )
            )
