#!/usr/bin/env python3
"""Unit tests for non-coder-builder helper scripts."""

from __future__ import annotations

import contextlib
import importlib.util
import io
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest import mock

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"


def load_script(module_name: str, filename: str):
    """Load a script module from ../scripts via importlib."""
    path = SCRIPTS_DIR / filename
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not load spec for {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


init_project_docs = load_script("init_project_docs", "init_project_docs.py")
validate_skill = load_script("validate_skill", "validate_skill.py")


class InitProjectDocsTests(unittest.TestCase):
    """Tests for init_project_docs.py."""

    def _run_init(self, *cli_args: str) -> str:
        buf = io.StringIO()
        with (
            mock.patch.object(sys, "argv", ["init_project_docs.py", *cli_args]),
            contextlib.redirect_stdout(buf),
        ):
            rc = init_project_docs.main()
        self.assertEqual(rc, 0)
        return buf.getvalue()

    def test_minimal_mode_and_placeholder_rendering(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            self._run_init(
                "--target",
                str(target),
                "--mode",
                "minimal",
                "--project-name",
                "Bakery App",
            )
            state_file = target / "PROJECT_STATE.md"
            self.assertTrue(state_file.is_file())
            self.assertFalse((target / "PRODUCT_SPEC.md").exists())

            content = state_file.read_text(encoding="utf-8")
            self.assertIn("Bakery App", content)
            self.assertIn(date.today().isoformat(), content)
            self.assertNotIn("{{PROJECT_NAME}}", content)
            self.assertNotIn("{{DATE}}", content)

    def test_full_mode_creates_all_four_docs(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            self._run_init("--target", str(target), "--mode", "full")
            for name in (
                "PROJECT_STATE.md",
                "PRODUCT_SPEC.md",
                "DECISIONS.md",
                "LAUNCH_CHECKLIST.md",
            ):
                self.assertTrue((target / name).is_file(), f"Missing {name}")
            self.assertFalse((target / "HANDOFF.md").exists())

    def test_handoff_mode_creates_only_handoff(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            self._run_init(
                "--target",
                str(target),
                "--mode",
                "handoff",
                "--project-name",
                "Handoff Demo",
            )
            handoff = target / "HANDOFF.md"
            self.assertTrue(handoff.is_file())
            self.assertFalse((target / "PROJECT_STATE.md").exists())
            content = handoff.read_text(encoding="utf-8")
            self.assertIn("Handoff Demo", content)
            self.assertNotIn("{{PROJECT_NAME}}", content)

    def test_skip_without_force_and_overwrite_with_force(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            state_file = target / "PROJECT_STATE.md"
            state_file.write_text("custom content", encoding="utf-8")

            out_skip = self._run_init(
                "--target", str(target), "--mode", "minimal", "--project-name", "New Name"
            )
            self.assertIn("Skipped (1): PROJECT_STATE.md", out_skip)
            self.assertEqual(state_file.read_text(encoding="utf-8"), "custom content")

            out_force = self._run_init(
                "--target",
                str(target),
                "--mode",
                "minimal",
                "--project-name",
                "New Name",
                "--force",
            )
            self.assertIn("Created (1): PROJECT_STATE.md", out_force)
            self.assertIn("New Name", state_file.read_text(encoding="utf-8"))


class ValidateSkillTests(unittest.TestCase):
    """Tests for validate_skill.py."""

    def test_parse_frontmatter_raises_on_missing_frontmatter(self) -> None:
        with self.assertRaises(ValueError):
            validate_skill.parse_frontmatter("# No frontmatter here\n")

        with self.assertRaises(ValueError):
            validate_skill.parse_frontmatter("---\nname: test\n# missing closing fence\n")

    def test_check_relative_links_reports_broken_and_ignores_code_fences(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            real_target = root / "real.md"
            real_target.write_text("# Real\n", encoding="utf-8")

            md_file = root / "sample.md"
            md_file.write_text(
                "\n".join(
                    [
                        "Valid link: [Real](./real.md)",
                        "Broken link: [Missing](./missing.md)",
                        "```markdown",
                        "Example link inside fence: [Fake](./does-not-exist.md)",
                        "```",
                    ]
                ),
                encoding="utf-8",
            )

            errors = validate_skill.check_relative_links(md_file)
            self.assertEqual(len(errors), 1)
            self.assertIn("./missing.md", errors[0])
            self.assertNotIn("./does-not-exist.md", errors[0])

    def test_validator_main_passes_on_real_skill(self) -> None:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = validate_skill.main()
        self.assertEqual(rc, 0, msg=buf.getvalue())
        self.assertIn("PASS:", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
