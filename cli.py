from __future__ import annotations

import argparse
import sys

from contracts.knowledge_sufficiency import NeedTeacherInput
from contracts.lesson_brief import LessonBriefError
from runtime.knowledge_sufficiency import KnowledgeSufficiencyChecker
from runtime.parser import parse_lesson_brief_text
from runtime.validator import validate_lesson_brief


def main(argv: list[str] | None = None) -> int:
    parser = _build_argument_parser()
    args = parser.parse_args(argv)

    if args.command != "generate":
        parser.print_help()
        return 1

    try:
        raw_lesson_brief = _collect_raw_lesson_brief(args)
        canonical_lesson_brief = validate_lesson_brief(
            parse_lesson_brief_text(raw_lesson_brief)
        )
        knowledge_result = KnowledgeSufficiencyChecker().check(canonical_lesson_brief)
    except LessonBriefError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print(canonical_lesson_brief.to_display_text())
    print()
    print(knowledge_result.to_display_text())
    return 0


def _build_argument_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="cf")
    subparsers = parser.add_subparsers(dest="command")

    generate_parser = subparsers.add_parser("generate")
    generate_parser.add_argument("--course")
    generate_parser.add_argument("--lesson")
    generate_parser.add_argument("--duration")
    generate_parser.add_argument(
        "--requirement",
        action="append",
        dest="requirements",
        default=None,
    )

    return parser


def _collect_raw_lesson_brief(args: argparse.Namespace) -> str:
    if any(
        value is not None
        for value in (args.course, args.lesson, args.duration, args.requirements)
    ):
        return _build_raw_lesson_brief_text(
            course=args.course or "",
            lesson=args.lesson or "",
            duration=args.duration or "",
            requirements=args.requirements or [],
        )

    return _collect_interactive_lesson_brief()


def _collect_interactive_lesson_brief() -> str:
    course = input("Course: ").strip()
    lesson = input("Lesson: ").strip()
    duration = input("Duration (minutes): ").strip()

    print("Requirements (one per line, blank line to finish):")
    requirements: list[str] = []
    while True:
        requirement = input().strip()
        if not requirement:
            break
        requirements.append(requirement)

    return _build_raw_lesson_brief_text(
        course=course,
        lesson=lesson,
        duration=duration,
        requirements=requirements,
    )


def _build_raw_lesson_brief_text(
    course: str,
    lesson: str,
    duration: str,
    requirements: list[str],
) -> str:
    lines = [
        f"Course: {course}",
        f"Lesson: {lesson}",
        f"Duration: {duration}",
        "Requirements:",
    ]
    lines.extend(f"- {requirement}" for requirement in requirements)
    return "\n".join(lines)


if __name__ == "__main__":
    raise SystemExit(main())
