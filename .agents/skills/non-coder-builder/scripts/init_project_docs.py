#!/usr/bin/env python3
"""Initialize living project documents from non-coder-builder templates."""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path

TEMPLATES_DIR = Path(__file__).resolve().parent.parent / "templates"
MODE_FILES = {
    "minimal": ["PROJECT_STATE.md"],
    "full": [
        "PROJECT_STATE.md",
        "PRODUCT_SPEC.md",
        "DECISIONS.md",
        "LAUNCH_CHECKLIST.md",
    ],
    "handoff": ["HANDOFF.md"],
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Initialize durable product-owner docs for a project."
    )
    parser.add_argument(
        "--target",
        default=".",
        help="Target directory where docs will be created (default: current directory).",
    )
    parser.add_argument(
        "--mode",
        choices=("minimal", "full", "handoff"),
        default="minimal",
        help="minimal = PROJECT_STATE.md only; full = state, spec, decisions, launch checklist; handoff = HANDOFF.md only.",
    )
    parser.add_argument(
        "--project-name",
        default="My Product",
        help="Optional project name to fill into {{PROJECT_NAME}} placeholders.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing files instead of skipping them.",
    )
    return parser.parse_args()


def render_template(content: str, project_name: str, today: str) -> str:
    return (
        content.replace("{{PROJECT_NAME}}", project_name)
        .replace("{{DATE}}", today)
    )


def main() -> int:
    args = parse_args()
    target_dir = Path(args.target).resolve()
    target_dir.mkdir(parents=True, exist_ok=True)
    today = date.today().isoformat()

    created: list[str] = []
    skipped: list[str] = []

    for filename in MODE_FILES[args.mode]:
        src = TEMPLATES_DIR / filename
        if not src.is_file():
            raise FileNotFoundError(f"Missing template file: {src}")

        dest = target_dir / filename
        if dest.exists() and not args.force:
            skipped.append(filename)
            continue

        rendered = render_template(
            src.read_text(encoding="utf-8"), args.project_name, today
        )
        dest.write_text(rendered, encoding="utf-8")
        created.append(filename)

    print(f"Target: {target_dir}")
    print(f"Created ({len(created)}): {', '.join(created) if created else 'none'}")
    print(f"Skipped ({len(skipped)}): {', '.join(skipped) if skipped else 'none'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
