# Stage 0 & 1: Idea Discovery, Visual Spec & Simplest Plan

Read this module when starting a new product, feature, or significant direction change with a non-technical Product Owner (PO).

---

## 1. Stage 0: Plain-Language Discovery Interview

Non-coders rarely know technical specs upfront, but they know **who has what problem** and **what success feels like**.

### Rules
- Ask **at most 3 to 5 concrete, plain-language questions** per turn.
- **Never** ask technical stack questions (*"SQL or NoSQL?"*, *"React or Vue?"*, *"REST or GraphQL?"*).
- Focus on observable outcomes:
  1. **Who** will use this (just you, your team, or public customers)?
  2. **What is the #1 pain or task** it solves right now?
  3. **Walk me through a 30-second use case:** User opens it -> does X -> gets Y.
  4. **Where will they use it?** (Phone, desktop browser, internal tool, chat bot, automation?)
  5. **Any hard limits?** (Zero monthly budget, must work offline, must protect private data, deadline?)

### Anti-Scope-Creep Protocol
Non-coders often describe a 10-feature dream product at once. Immediately organize their ideas into three buckets before building anything:
- **v1 Must-Have (Core Slice):** The smallest version that actually delivers value on Day 1.
- **v2 / Later (Nice-to-Have):** Great ideas parked safely so they are not forgotten, but not built yet.
- **Explicit Non-Goals:** Things we intentionally will *not* build now (e.g., multi-language admin panel, custom billing, native mobile app) to keep v1 fast and reliable.

---

## 2. Visual-First Alignment (Before Heavy Coding)

Never build a full backend or complex database before the PO agrees on what the user will see and do.

1. **User Journey Flow:** Write a numbered 3–7 step user flow (or a simple Mermaid `flowchart LR` if helpful) showing what happens from start to finish.
2. **Prototype / Mockup First:**
   - For UI products (web/app), build a lightweight clickable mockup or single-screen visual preview first so the PO can react to something real.
   - For non-UI products (scripts, automations, bots), show a concrete **Input -> Output** example with sample data.
3. **Honest Labeling Rule:** Always label previews explicitly as:
   - **Mockup (Fake/Sample Data):** Looks like the product, buttons/data are simulated.
   - **Local Working (Real Logic on This Machine):** Actually works on the local computer.
   - **Live Deployed (Public / Real Users):** Running on the internet for real users.

---

## 3. Stage 1: Simplest-Viable-Stack & Cost Radar

### Simplest-Viable-Stack Heuristics
When choosing technology on behalf of a non-coder:
- **Prefer boring, mainstream, well-documented tools** over experimental frameworks.
- **Prefer single-file or local-first storage** (e.g., JSON/SQLite) for personal/early tools before introducing cloud databases, auth servers, or microservices.
- **Prefer zero-maintenance hosting / free tiers** for v1 validation unless traffic or compliance requires more.
- **Avoid premature splitting:** Do not create separate frontend, backend, worker, and gateway services if one unified app solves v1 cleanly.

### Cost Radar (Mandatory Before Commitments)
Before adopting any external service, API, or hosting plan, surface a **Cost Radar** in plain language:
- **Free tier vs. Paid trigger:** What is free today, and what exact usage triggers billing?
- **Recurring fixed costs:** Domain names, hosting plans, database subscriptions.
- **Usage-based / runaway risk:** AI model APIs, SMS, email, or cloud compute—and how we cap spending.
- **Vendor lock-in:** How hard is it to export data or move later?

If any choice introduces recurring cost, privacy trade-offs, or lock-in, present a **Decision Brief** (see [02-communication-and-decisions.md](./02-communication-and-decisions.md)) and wait for explicit approval.

---

## 4. Vertical-Slice Milestone Planning

Break v1 into **2 to 5 independently testable vertical slices**—never "Week 1: Database, Week 2: API, Week 3: UI."

Each milestone must state:
- **User Outcome:** What the PO can actually see, click, or run when this milestone finishes.
- **Observable Acceptance Criteria ("Done Looks Like"):** Concrete checks in user language (e.g., *"When I paste a link and click Summarize, I see 3 bullet points within 5 seconds; if the link is invalid, I see a friendly message."*).
- **Dependencies & Risks:** Any accounts, API keys, or unknowns required.

If the project will span multiple sessions, offer to initialize [PROJECT_STATE.md](../templates/PROJECT_STATE.md) (and [PRODUCT_SPEC.md](../templates/PRODUCT_SPEC.md) if complex) using `init_project_docs.py`.
