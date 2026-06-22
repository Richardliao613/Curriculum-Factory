from __future__ import annotations

import unittest

from contracts.knowledge_sufficiency import KnownLesson, NeedTeacherInput
from runtime.knowledge_sufficiency import KnowledgeSufficiencyChecker
from runtime.parser import parse_lesson_brief_text
from runtime.validator import validate_lesson_brief


def build_lesson_brief(raw_text: str):
    return validate_lesson_brief(parse_lesson_brief_text(raw_text))


class KnowledgeSufficiencyTests(unittest.TestCase):
    def setUp(self) -> None:
        self.checker = KnowledgeSufficiencyChecker()

    def test_known_lesson_returns_known_result(self) -> None:
        lesson_brief = build_lesson_brief(
            "\n".join(
                [
                    "Course: P4",
                    "Lesson: L07 - Related Rates",
                    "Duration: 90",
                ]
            )
        )

        result = self.checker.check(lesson_brief)

        self.assertIsInstance(result, KnownLesson)
        self.assertEqual(result.decision, "KNOWN")

    def test_unknown_lesson_returns_teacher_input_request(self) -> None:
        lesson_brief = build_lesson_brief(
            "\n".join(
                [
                    "Course: P4",
                    "Lesson: L99 - Advanced Topic",
                    "Duration: 90",
                ]
            )
        )

        result = self.checker.check(lesson_brief)

        self.assertIsInstance(result, NeedTeacherInput)
        self.assertEqual(result.decision, "UNKNOWN")

    def test_insufficient_information_returns_teacher_input_request(self) -> None:
        lesson_brief = build_lesson_brief(
            "\n".join(
                [
                    "Course: P4",
                    "Lesson: L99",
                    "Duration: 90",
                ]
            )
        )

        result = self.checker.check(lesson_brief)

        self.assertIsInstance(result, NeedTeacherInput)
        self.assertEqual(result.decision, "INSUFFICIENT_INFORMATION")

    def test_generated_teacher_questions_are_minimal_and_human_friendly(self) -> None:
        lesson_brief = build_lesson_brief(
            "\n".join(
                [
                    "Course: P4",
                    "Lesson: L99",
                    "Duration: 90",
                ]
            )
        )

        result = self.checker.check(lesson_brief)
        assert isinstance(result, NeedTeacherInput)

        self.assertEqual(
            result.introduction,
            "I need a little more information before generating this worksheet.",
        )
        self.assertEqual(
            result.questions,
            (
                "What topic does this lesson cover?",
                "Any important examples or techniques that must be included?",
                "Anything that should NOT be taught in this lesson?",
            ),
        )

    def test_known_lesson_does_not_generate_questions(self) -> None:
        lesson_brief = build_lesson_brief(
            "\n".join(
                [
                    "Course: P4",
                    "Lesson: Related Rates",
                    "Duration: 90",
                ]
            )
        )

        result = self.checker.check(lesson_brief)

        self.assertIsInstance(result, KnownLesson)

    def test_unknown_lesson_does_not_ask_unnecessary_topic_question(self) -> None:
        lesson_brief = build_lesson_brief(
            "\n".join(
                [
                    "Course: P4",
                    "Lesson: L99 - Advanced Topic",
                    "Duration: 90",
                ]
            )
        )

        result = self.checker.check(lesson_brief)
        assert isinstance(result, NeedTeacherInput)

        self.assertNotIn("What topic does this lesson cover?", result.questions)
        self.assertIn(
            "What subtopics or techniques should this lesson cover?",
            result.questions,
        )
