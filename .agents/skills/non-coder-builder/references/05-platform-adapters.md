# Platform Adapters & Honest Fallbacks

This skill is designed to work across AI coding platforms. Use the best native capabilities available in the current environment, and fall back honestly when a capability does not exist.

---

## Capability-Based Adaptation Matrix

Adapt to whatever capabilities the current AI platform provides:

| Capability | How to Use It (When Available) | Honest Fallback (When Unavailable) |
| :--------- | :----------------------------- | :--------------------------------- |
| **Skill & Rule Discovery** | Load from the platform's skill/rule location (e.g., `.agents/skills/`, `.claude/skills/`, `.cursor/rules/`, `AGENTS.md`, or `CLAUDE.md`) | User pastes `SKILL.md` or key rules into the conversation |
| **Visual Preview & UI Verification** | If the platform has a browser/UI preview or screenshot tool, open the local/live URL, click through flows, and capture screenshots; use artifact/preview panes for specs | Run automated DOM/HTTP tests if shell exists, or ask the PO to open the local URL and describe what they see |
| **Structured Decisions & Progress** | If the platform has a structured multiple-choice prompt, use it for crisp Decision Briefs; if it has a live checklist/step tracker, update it per milestone | Present the **Decision Brief** and milestone progress in clean Markdown and wait for the PO's reply |
| **Subagents & Parallelism** | If the platform supports subagents or parallel workers, delegate broad codebase exploration or independent verification checks | Work sequentially in the main thread |
| **Local Execution & Filesystem** | Read/write files, run local servers, tests, and local-only Git checkpoints autonomously within permissions | Maintain state/handoff in chat Markdown; label unrun code as *"Unverified draft—please run/open X to test"* |

---

## Honest Fallback Rules

1. **No Filesystem Access:** Maintain project state and handoff packets directly in the conversation as copy-pasteable Markdown blocks.
2. **No Shell / Execution Access:** Never claim code was run or tested. Clearly label output as *"Unverified draft—please run/open X to test"* and give 2-step instructions.
3. **No Browser / Visual Tool:** Ask the PO to open the local URL and tell you what they see, or check automated DOM/HTTP tests and state the visual gap honestly.
4. **No Git Available:** Create a dated backup folder or copy before risky edits if permitted, or warn the PO before overwriting working files.
