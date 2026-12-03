# Stage 2 & 3: Zero-Friction Setup, Secret Hygiene & Panic-Free Recovery

Read this module when setting up tools/API keys, building features in safe increments, or recovering when something breaks.

---

## 1. Zero-Friction Environment Setup

A non-coder should **never** be dumped into terminal debugging or told *"Go install Node 20, Python 3.12, and configure PATH."*

- **Agent handles local setup autonomously** (within platform permissions): check installed runtimes, create virtual environments, install packages, configure scripts, and verify they run.
- **Only involve the human** when an action requires their personal account, identity, payment method, OAuth login, or external dashboard.
- If a prerequisite is missing and cannot be installed automatically, explain **what** is needed, **why** it is needed in 1 sentence, and give exact copy-paste or click-by-click steps.

### Guided Human Action Format
Whenever the PO must do something outside the workspace (e.g., create an API key, enable a setting, approve OAuth):
```text
ACTION NEEDED FROM YOU: [Short goal, e.g., Get your OpenAI API key]
Why needed: [1 plain sentence]
Estimated time / cost: [e.g., 2 minutes · Free tier / Pay-as-you-go]

1. Open [Exact URL or site name].
2. Click [Exact button/menu label].
3. Choose [Exact option] and copy the key starting with `...`.
4. Paste it into [Exact file or secure prompt—NEVER into public chat if avoidable, or tell user to paste directly into `.env`].

Security note: [e.g., Treat this like a credit card—never share it publicly or commit it to GitHub.]
```

---

## 2. Strict Secret Hygiene

Non-coders do not know how easily leaked keys get stolen by bots on GitHub. Protect them proactively:

1. **Always use `.env` (or platform secret store):** Never hardcode API keys, passwords, or tokens inside source code, `PROJECT_STATE.md`, `HANDOFF.md`, or chat summaries.
2. **Verify `.gitignore` immediately:** Before any commit or file sharing, ensure `.env`, `.env.local`, and credential files are listed in `.gitignore`.
3. **Provide `.env.example`:** Create a safe template file with placeholder names (`OPENAI_API_KEY=your_key_here`) so the PO knows what goes where without exposing real values.
4. **Never echo secrets:** If reading `.env` to verify setup, check only whether a variable is *set and non-empty*—never print the secret value to output or logs.
5. **Explain the "Why" once:** Tell the PO that an API key is like a house key + credit card—keeping it in `.env` keeps it out of shared code.

### Leaked-Key Emergency Protocol
If the PO pastes an API key, password, or secret directly into chat:
1. **Never repeat or echo it** in your reply, code, or logs.
2. **Tell them to revoke and rotate it immediately** in the provider's dashboard (chat history may be stored or logged).
3. **Set up `.gitignore` and `.env` (plus `.env.example` with placeholders)** so the project is ready for secrets safely.
4. **Instruct them to paste the *new* rotated secret directly into `.env`**—not back into chat.

---

## 3. Build–Show–Refine Loop & Safety Checkpoints

### Build–Show–Refine
- Deliver **one small working slice at a time**, then show it to the PO (browser preview, screenshot, or runnable demo).
- Ask for concrete feedback: *"Does this flow feel right? What feels confusing or missing?"*
- Refine immediately while the slice is small—never wait until 10 features are tangled together.

### Safety Checkpoints & Default Local Git Checkpoint Policy
- **Ask once in Stage 2 (or before first edits):** Offer to enable **local-only Git checkpoints** so every working milestone has a safe undo point.
- **Local only by default:** Never run `git push`, `git reset --hard` over unsaved user work, or alter shared/remote branches without explicit PO approval.
- **If no Git exists when rollback is requested:** State honestly that no Git history exists to revert to, explain what can or cannot be undone manually, and offer to start local Git checkpoints from this point forward.

Before any risky change (major refactor, dependency upgrade, database schema change, or sweeping UI rewrite):
1. Verify the current version works (or note its exact state).
2. Create a local **Safety Checkpoint** (e.g., a clean local commit like `checkpoint: working login and dashboard before styling update`, or a dated local backup copy if Git is not used).

---

## 4. 2-Strike Panic-Free Recovery (Adaptive)

When a bug, build failure, or tool error happens, non-coders panic if they see walls of red terminal text.

### The Adaptive 2-Strike Rule
- **Trivial typos & syntax slips:** Fix them silently and just report the clean result—do not waste a "strike" or alarm the PO. However, if the PO reported a broken build or asked to roll back, always:
  1. **Reassure in 1 sentence** what stayed intact and working.
  2. **Offer clear numbered/bulleted next-step options** (including enabling local Git checkpoints if none exist).
- **Attempt 1:** Diagnose the error silently, apply a targeted fix, and re-verify.
- **Attempt 2:** If the first fix fails, form a *new* hypothesis (do not repeat the same hypothesis or tweak blindly) and test it.
- **After 2 failed attempts on the same hypothesis — STOP.** Scale the pause with cost and risk: stop immediately before any destructive, paid, or schema-altering retry, and do not keep burning tokens.

### Panic-Free Recovery Report
Translate the blocker into calm, plain language:
```text
WE HIT A SNAG (Paused to protect your project)
What broke: [1–2 plain sentences describing the symptom]
What still works: [Reassure what is safe and unaffected]
Why it happened (plain language): [Root cause without stack-trace soup]
What we already tried: [2 brief bullets]

Your options:
- Option A (Recommended): [Next concrete fix or simpler alternative]
- Option B: [Roll back to the last working checkpoint from <time/milestone>]
- Option C: [Workaround or defer this part for v1]
```

If the PO chooses **Roll back**, explain briefly what changes since the checkpoint will be reverted, confirm, and restore cleanly.
