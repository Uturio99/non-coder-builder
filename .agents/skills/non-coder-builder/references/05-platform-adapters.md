# Platform Adapters & Honest Fallbacks

This skill is designed to work across AI coding platforms. Use the best native capabilities available in the current environment, and fall back honestly when a capability does not exist.

---

## Platform Capability Matrix

| Platform | Discovery / Entry Point | Visual Preview & Verification | Asking Decisions & Checkpoints | Subagents / Parallelism |
| :------- | :---------------------- | :---------------------------- | :----------------------------- | :---------------------- |
| **Antigravity** | `.agents/skills/non-coder-builder/SKILL.md` + root `AGENTS.md` | Use **Browser subagent** for live local/web UI checks & screenshots; use **Artifacts** for specs/plans when helpful | Use `ask_question` for crisp multiple-choice Decision Briefs; `update_steps` for milestone visibility | Use `invoke_subagent` (`research`, `browser`, etc.) for large exploration or UI verification |
| **Claude Code** | `CLAUDE.md` (pointing to `AGENTS.md` or `SKILL.md`) + `.claude/skills/` or `.agents/skills/` | Run local server + headless browser/Playwright if installed, or curl/test suite + ask user to inspect localhost | Present **Decision Brief** in clean Markdown; wait for user reply | Use Task/subagents if enabled for codebase search or parallel checks |
| **Codex CLI** | `AGENTS.md` + `.agents/skills/non-coder-builder/SKILL.md` | Run test scripts/CLI checks; respect sandbox approval prompts for network or external writes | Present **Decision Brief** in terminal output; wait for approval | Sequential execution or configured subagents |
| **Cursor** | `.cursor/rules/` or root `AGENTS.md` | Use integrated browser/terminal preview if available; run automated tests | Present **Decision Brief** in chat; wait for approval | Composer / agent mode |
| **Generic Chat / Web LLM** | User pastes `SKILL.md` or key instructions | **No local execution:** provide copy-pasteable single-file prototypes or reproducible check steps for the user | Present **Decision Brief** and **Checkpoint** in chat | Single-agent sequential |

---

## Honest Fallback Rules

1. **No Filesystem Access:** Maintain project state and handoff packets directly in the conversation as copy-pasteable Markdown blocks.
2. **No Shell / Execution Access:** Never claim code was run or tested. Clearly label output as *"Unverified draft—please run/open X to test"* and give 2-step instructions.
3. **No Browser / Visual Tool:** Ask the PO to open the local URL and tell you what they see, or check automated DOM/HTTP tests and state the visual gap honestly.
4. **No Git Available:** Create a dated backup folder or copy before risky edits if permitted, or warn the PO before overwriting working files.
