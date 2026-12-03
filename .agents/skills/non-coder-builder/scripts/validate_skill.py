#!/usr/bin/env python3
"""Validate structure, frontmatter, line budget, and links of non-coder-builder."""

from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import unquote

SKILL_ROOT = Path(__file__).resolve().parent.parent
SKILL_MD = SKILL_ROOT / "SKILL.md"
MAX_LINES = 300
WARN_LINES = 260

REQUIRED_TEMPLATES = (
    "PROJECT_STATE.md",
    "PRODUCT_SPEC.md",
    "DECISIONS.md",
    "LAUNCH_CHECKLIST.md",
    "HANDOFF.md",
)
REQUIRED_SCRIPTS = (
    "init_project_docs.py",
    "validate_skill.py",
)

LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
FENCE_RE = re.compile(r"```[\s\S]*?```")


def parse_frontmatter(text: str) -> dict[str, str]:
    lines = text.splitlines()
    if len(lines) < 3 or lines[0].strip() != "---":
        raise ValueError("SKILL.md must start with YAML frontmatter '---'.")

    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        raise ValueError("SKILL.md YAML frontmatter is missing closing '---'.")

    fm_lines = lines[1:end_idx]
    data: dict[str, str] = {}
    current_key: str | None = None
    buf: list[str] = []

    for line in fm_lines:
        if re.match(r"^[a-zA-Z0-9_-]+:\s*", line):
            if current_key is not None:
                data[current_key] = " ".join(buf).strip()
            key, val = line.split(":", 1)
            current_key = key.strip()
            val = val.strip()
            buf = [] if val in (">-", "|", ">", "") else [val]
        elif current_key is not None and line.strip():
            buf.append(line.strip())

    if current_key is not None:
        data[current_key] = " ".join(buf).strip()
    return data


def check_relative_links(md_file: Path) -> list[str]:
    errors: list[str] = []
    content = FENCE_RE.sub("", md_file.read_text(encoding="utf-8"))
    for match in LINK_RE.finditer(content):
        target = match.group(1).strip()
        if not (target.startswith("./") or target.startswith("../")):
            continue
        clean_target = unquote(target.split("#", 1)[0])
        resolved = (md_file.parent / clean_target).resolve()
        if not resolved.exists():
            errors.append(f"Broken link in {md_file.name}: {target} -> {resolved}")
    return errors


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    if not SKILL_MD.is_file():
        print(f"FAIL: Missing {SKILL_MD}")
        return 1

    skill_text = SKILL_MD.read_text(encoding="utf-8")
    line_count = len(skill_text.splitlines())

    try:
        fm = parse_frontmatter(skill_text)
        name = fm.get("name", "")
        desc = fm.get("description", "")
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
            errors.append(f"Invalid skill name '{name}': must be lowercase hyphenated.")
        if not desc:
            errors.append("Frontmatter 'description' must be non-empty.")
    except ValueError as exc:
        errors.append(str(exc))

    if line_count > MAX_LINES:
        errors.append(f"SKILL.md has {line_count} lines (max {MAX_LINES}).")
    elif line_count > WARN_LINES:
        warnings.append(f"SKILL.md has {line_count} lines (recommended <= {WARN_LINES}).")

    ref_files = sorted((SKILL_ROOT / "references").glob("*.md"))
    if not ref_files:
        errors.append("No reference markdown files found in references/.")

    examples_dir = SKILL_ROOT / "examples"
    example_files = sorted(examples_dir.glob("*.md")) if examples_dir.is_dir() else []

    md_files = [SKILL_MD] + ref_files + example_files

    root_docs: list[Path] = []
    if len(SKILL_ROOT.parents) >= 3 and SKILL_ROOT.parents[1].name in (
        ".agents",
        ".agent",
        "_agents",
        "_agent",
    ):
        workspace_root = SKILL_ROOT.parents[2]
        for name in ("AGENTS.md", "README.md"):
            candidate = workspace_root / name
            if candidate.is_file():
                root_docs.append(candidate)

    for md_file in md_files + root_docs:
        errors.extend(check_relative_links(md_file))

    for tpl in REQUIRED_TEMPLATES:
        tpl_path = SKILL_ROOT / "templates" / tpl
        if not tpl_path.is_file() or tpl_path.stat().st_size == 0:
            errors.append(f"Missing or empty template: {tpl_path}")

    for script in REQUIRED_SCRIPTS:
        script_path = SKILL_ROOT / "scripts" / script
        if not script_path.is_file() or script_path.stat().st_size == 0:
            errors.append(f"Missing or empty script: {script_path}")

    for warn in warnings:
        print(f"WARN: {warn}")

    if errors:
        for err in errors:
            print(f"FAIL: {err}")
        return 1

    print(
        f"PASS: non-coder-builder validated "
        f"({line_count} lines in SKILL.md, {len(ref_files)} references, "
        f"{len(example_files)} examples, "
        f"{len(REQUIRED_TEMPLATES)} templates, {len(REQUIRED_SCRIPTS)} scripts, "
        f"{len(root_docs)} root docs)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
