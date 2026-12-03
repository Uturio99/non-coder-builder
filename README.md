# `non-coder-builder` Skill Guide

> **Built for people with 0% coding knowledge (Non-Coders / Product Owners)** who want to turn an idea into a real, working technical product with AI—safely, visibly, with clear cost control, and without getting locked into any single AI tool.

---

## 1. What This Upgrades Over the Original Guide

The original `File hướng dẫn Ai làm việc với non coder.txt` (Adaptive AI Collaboration Guide v1.0) established a strong foundation for Product Owner thinking, progressive disclosure, Decision Briefs, and Checkpoints. The **`non-coder-builder`** skill preserves that foundation and adds **6 practical capabilities** non-coders need most:

1. **Stage 0 (Idea → Visual Spec):** Asks at most 3–5 plain-language questions, separates **v1 Must-Have / Later / Explicit Non-Goals**, maps the user flow, and builds a visual preview before heavy logic is written.
2. **Simplest-Viable-Stack & Cost Radar:** Defaults to boring, free/low-cost, mainstream tools and flags recurring fees, usage-based API billing, or vendor lock-in upfront.
3. **Zero-Friction Setup & Secret Hygiene:** The agent handles local environment setup autonomously, gives click-by-click instructions only for personal accounts or API keys, and protects secrets in `.env` and `.gitignore`.
4. **Build–Show–Refine Loop & Safety Checkpoints:** Delivers one small working slice at a time for you to inspect and refine, and creates reversible save-points before risky edits so you can always roll back.
5. **2-Strike Panic-Free Recovery:** The agent tries at most 2 fixes; if it still fails, it stops looping, explains what broke and what is still safe in plain language, and offers clear recovery options.
6. **Pre-Launch Safety & Cost Gate:** Runs a structured checklist covering secrets, spending caps, backups, and a 2-minute rollback plan before anything goes live to real users.

---

## 2. Folder Layout & Progressive Disclosure

```text
.
├── AGENTS.md                                  # Thin root rule so any AI loads the skill
├── README.md                                  # This user guide
├── File hướng dẫn Ai làm việc với non coder.txt # Original v1.0 guide (kept for reference)
└── .agents/skills/non-coder-builder/
    ├── SKILL.md                               # Core runbook (always loaded first)
    ├── references/                            # Deep-dive modules (loaded only when needed)
    │   ├── 01-discovery-and-spec.md           # Stage 0–1: Discovery, mockups, Cost Radar
    │   ├── 02-communication-and-decisions.md  # Jargon translator, Decision Briefs, Checkpoints
    │   ├── 03-setup-secrets-and-recovery.md   # Setup, .env hygiene, checkpoints, 2-strike recovery
    │   ├── 04-verify-launch-and-handoff.md    # QA script, Launch Checklist, cross-agent handoff
    │   └── 05-platform-adapters.md            # Antigravity, Claude Code, Codex, Cursor, Chat
    ├── templates/                             # 5 ready-to-use project templates
    │   ├── PROJECT_STATE.md
    │   ├── PRODUCT_SPEC.md
    │   ├── DECISIONS.md
    │   ├── LAUNCH_CHECKLIST.md
    │   └── HANDOFF.md
    ├── examples/                              # End-to-end sample session
    │   └── mini-session.md
    ├── tests/                                 # Script unit tests
    │   └── test_scripts.py
    └── scripts/                               # 2 Python helper scripts
        ├── init_project_docs.py               # Safely initialize project docs (never overwrites)
        └── validate_skill.py                  # Validate skill structure, frontmatter, and links
```

**Why Progressive Disclosure?**
Instead of stuffing thousands of lines of instructions into the AI's context from second one (which wastes tokens and dilutes focus), the AI reads the lean [SKILL.md](./.agents/skills/non-coder-builder/SKILL.md) first and **opens only the `references/` module needed for the current stage**. That keeps compliance sharper, responses faster, and token costs lower.

---

## 3. How to Install & Use Across AI Platforms

### Option 1: Per-Project Setup (Recommended)
Copy `.agents/` and [AGENTS.md](./AGENTS.md) into the root folder of your new project:
- **Antigravity:** Automatically discovers `.agents/skills/non-coder-builder/SKILL.md` and `AGENTS.md`.
- **Codex CLI:** Automatically reads `AGENTS.md` at the project root.
- **Cursor:** Automatically reads `AGENTS.md` (or you can point to it from `.cursor/rules`).
- **Claude Code:** Add a `CLAUDE.md` file at the project root containing: `Read and follow AGENTS.md and .agents/skills/non-coder-builder/SKILL.md`.

### Option 2: Global Setup (All Projects on Your Machine)
Copy the `non-coder-builder` folder into:
- **Antigravity / Cross-Platform:** `~/.gemini/config/skills/non-coder-builder/` (or `~/.agents/skills/non-coder-builder/`)
- **Claude Code:** `~/.claude/skills/non-coder-builder/`

### Quick Start for Web Chat (ChatGPT / Claude / Gemini)
If you are using a browser-based AI chat without local file access, paste this starter prompt into a new chat along with your idea (and optionally upload `SKILL.md`):

```text
Act as my non-coder product partner. Speak in plain English (no unexplained jargon).
Before writing any code, ask me at most 5 short questions about who this is for, the main goal, and my preferred visual style.
Then propose the simplest v1 (Must-Have vs. Later vs. Non-Goals), flag any recurring costs or API keys upfront, and build one small visual preview I can review first.
Here is my idea: [describe your idea]
```

---

## 4. Copy-Paste Command Phrases for Non-Coders

You can copy and paste any of these phrases into chat at any time *(Vietnamese equivalents such as "Tôi đang ở đâu?" are also recognized)*:

| When you want to... | Send this to the AI |
| :--- | :--- |
| **Start a new idea from scratch** | `"I want to build [describe your idea]. Use the non-coder-builder workflow: ask me up to 5 plain-language questions, then propose the simplest v1."` |
| **See where the project stands** | `"Where are we?"` |
| **See a working demo / preview** | `"Show me."` |
| **Simplify an over-engineered or pricey plan** | `"Is there a simpler, lower-cost way?"` |
| **Understand why the AI picked a direction** | `"Why this approach? What are the alternatives?"` |
| **Stop an error loop and get plain answers** | `"Stop trying to fix it. Explain what broke in plain English and give me my options."` |
| **Restore the last working state** | `"Roll back to the last working version."` |
| **Check safety & costs before going live** | `"Run the pre-launch check."` |
| **Pause cleanly for today** | `"Stop at a checkpoint and update PROJECT_STATE.md."` |
| **Move the project to another AI tool (e.g., Claude ↔ Codex ↔ Antigravity)** | `"Hand off to another agent: create an accurate HANDOFF.md from the real workspace state."` |

---

## 5. Language Preference

The skill uses **English by default** for both chat and generated project documents. To switch languages, simply tell the agent (for example, `"Please talk to me in Vietnamese from now on"`). The agent will keep using that language and record it under `Preferred language` in `PROJECT_STATE.md`.

---

## 6. Using the 2 Helper Scripts (Optional)

You don't need to memorize commands—just ask the AI to run them, or run them directly with Python 3:

1. **Initialize project documents:**
   - Minimal (`PROJECT_STATE.md` only, for small projects):
     ```bash
     python .agents/skills/non-coder-builder/scripts/init_project_docs.py --mode minimal --project-name "My Project"
     ```
   - Full (`PROJECT_STATE.md`, `PRODUCT_SPEC.md`, `DECISIONS.md`, `LAUNCH_CHECKLIST.md`):
     ```bash
     python .agents/skills/non-coder-builder/scripts/init_project_docs.py --mode full --project-name "My Project"
     ```
   - Handoff (`HANDOFF.md` only, for transferring to another AI tool):
     ```bash
     python .agents/skills/non-coder-builder/scripts/init_project_docs.py --mode handoff --project-name "My Project"
     ```
   *(Existing files are **never overwritten** unless you pass `--force`.)*

2. **Validate skill health (after any edits):**
   ```bash
   python .agents/skills/non-coder-builder/scripts/validate_skill.py
   ```
