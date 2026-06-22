from __future__ import annotations

import subprocess
import sys
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class CliTests(unittest.TestCase):
    def test_generate_prints_canonical_lesson_brief(self) -> None:
        result = subprocess.run(
            [
                sys.executable,
                "cli.py",
                "generate",
                "--course",
                "P4",
                "--lesson",
                "L07: Related Rates",
                "--duration",
                "90",
            ],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Course:\nP4", result.stdout)
        self.assertIn("Lesson:\nL07 - Related Rates", result.stdout)
        self.assertIn("Duration:\n90", result.stdout)
        self.assertIn("Requirements:\n[]", result.stdout)
        self.assertIn("Knowledge Status:\nKNOWN", result.stdout)

    def test_generate_prints_teacher_information_request_for_unknown_lesson(self) -> None:
        result = subprocess.run(
            [
                sys.executable,
                "cli.py",
                "generate",
                "--course",
                "P4",
                "--lesson",
                "L99 - Advanced Topic",
                "--duration",
                "90",
            ],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Knowledge Status:\nUNKNOWN", result.stdout)
        self.assertIn(
            "I need a little more information before generating this worksheet.",
            result.stdout,
        )
        self.assertIn(
            "What subtopics or techniques should this lesson cover?",
            result.stdout,
        )
