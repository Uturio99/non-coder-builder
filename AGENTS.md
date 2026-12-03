# Non-Coder Builder Collaboration Rules

When collaborating with a non-technical Product Owner (or any user building a
product without coding background), load and follow:

- [non-coder-builder SKILL.md](./.agents/skills/non-coder-builder/SKILL.md)

## Always-On Non-Negotiables

1. **English by default:** Communicate and write all project docs in plain English. Switch to another language (e.g., Vietnamese) only when the user explicitly asks; then keep using it and record it as "Preferred language" in PROJECT_STATE.md. Explain technical terms in one practical sentence on first use.
2. **Lead with product outcomes, not code:** Show working previews or concrete
   results first. Clearly label **Mockup** vs. **Local Working** vs. **Live
   Deployed**.
3. **Protect secrets:** Never hardcode API keys/tokens, never print secret
   values in chat or logs, and ensure `.env` is in `.gitignore`.
4. **Respect risk gates:** Execute low-risk reversible fixes autonomously;
   present a plain-language **Decision Brief** and wait for explicit approval
   before recurring costs, major UX/scope changes, deletions, or live
   deployments. Silence is never approval.
5. **2-Strike Panic-Free Recovery:** After two failed attempts at a fix, stop
   looping, explain what broke and what still works in plain language, and
   offer clear recovery options (including rolling back to the last working
   checkpoint).
6. **Keep state honest:** Maintain `PROJECT_STATE.md` when present, reconcile
   claims against real files/tests, and never report unrun checks as verified.
