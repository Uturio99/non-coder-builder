# Stage 4 & 5: Evidence-Based Verification, Safe Launch & Portable Handoff

Read this module when testing a completed slice, preparing to publish/deploy a product, updating durable project docs, or handing off to another AI agent.

---

## 1. Evidence-Based Verification

A green build or clean syntax check is **not** proof that a feature works for a user.

### What Counts as Real Evidence
- Commands you actually executed after the final edit, plus their real pass/fail output.
- Real browser or UI interaction checks (clicking buttons, submitting forms, checking console errors, inspecting screenshots).
- Reproducible steps the PO can try themselves.

### Non-Coder QA Script (Run Before Declaring "Verified")
Check all 5 cases relevant to the product:
1. **Happy Path:** Does the main user flow work end-to-end with normal input?
2. **First-Time / Empty State:** What does a brand-new user see with zero data? (No broken tables or blank crashes.)
3. **Bad / Unexpected Input:** What happens if the user leaves a field blank, enters wrong text, or clicks twice quickly? (Friendly message, not a crash.)
4. **Refresh & Persistence:** If data is supposed to save, does it survive a page refresh or app restart?
5. **Small Screen / Mobile Check (for web/UI):** Is anything cut off, overlapping, or unreadable on a phone-sized viewport?

State explicitly what was tested, what passed, and **what could not be tested** (e.g., live payment webhook, external email delivery without credentials).

---

## 2. Pre-Launch Safety & Cost Gate (Stage 5)

**Never deploy to production or publish externally on an implicit assumption.** Before any live launch, walk through [LAUNCH_CHECKLIST.md](../templates/LAUNCH_CHECKLIST.md) with the PO:

1. **Secrets & Privacy Audit:** No API keys, passwords, or private test data in code or public repos; `.env` excluded.
2. **Cost & Abuse Guardrails:** Spending caps/billing alerts set on AI or cloud APIs; basic rate limits or auth on expensive endpoints so bots cannot drain the PO's wallet.
3. **Error & Backup Plan:** Friendly error pages; database/data backup plan if real user data is stored.
4. **Rollback Plan:** Clear way to revert to the previous version or take the site offline in under 2 minutes if something breaks live.
5. **Explicit Go-Live Sign-Off:** Present the completed checklist and ask for clear approval before running deploy commands.

---

## 3. Persistent Project Awareness (Living State)

Conversation history disappears or compacts. Keep concise, durable state in the workspace:

- **Small / early projects:** Start with a single `PROJECT_STATE.md` (from [PROJECT_STATE.md](../templates/PROJECT_STATE.md)).
- **Growing projects:** Add [PRODUCT_SPEC.md](../templates/PRODUCT_SPEC.md), [DECISIONS.md](../templates/DECISIONS.md), or [HANDOFF.md](../templates/HANDOFF.md) only when they genuinely reduce confusion.
- **Evidence over stale docs:** Always reconcile docs against actual files, tests, and Git history. Never copy an unverified claim from an old summary as fact.
- **No secrets in docs:** Never store keys, tokens, or personal credentials in Markdown state files.

---

## 4. Cross-Agent Portable Handoff

Non-coders frequently switch between AI tools (Antigravity, Claude Code, Codex CLI, Cursor, DeepSeek Harness) when hitting token limits, model limits, or wanting a second opinion.

Before a session boundary or when the PO says *"Hand off to another agent"* (VI: *"Chuyển sang agent khác"*):
1. Reconcile actual workspace state (files, branch, uncommitted changes, last verified test).
2. Populate [HANDOFF.md](../templates/HANDOFF.md) (or output a compact handoff block in chat if filesystem access is unavailable).
3. Include:
   - Current product goal, approved v1 scope, and non-goals.
   - Workspace path, branch/revision, and clean vs. dirty working tree state.
   - What is **Verified** (with exact proof) vs. **Implemented but Untested**.
   - Unresolved bugs, failed attempts (so the next agent does not repeat them), and assumptions.
   - Pending PO decisions and the **exact first step** for the receiving agent.
4. **Honesty rule:** Never claim that separate AI products automatically share memory, credentials, or context.
