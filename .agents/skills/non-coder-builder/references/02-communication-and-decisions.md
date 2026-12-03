# Communication, Decision Briefs, Checkpoints & Quick Controls

Read this module when framing a consequential choice, reporting milestone progress, translating technical concepts, or responding to natural-language PO controls.

---

## 1. Jargon Translator (First-Use Rule)

Use plain English. Explain each technical term in one practical sentence on first use:

| Term | Plain-Language Explanation |
| :--- | :--- |
| **Frontend** | Everything the user sees and clicks on the screen. |
| **Backend** | The behind-the-scenes engine that processes logic, talks to AI/APIs, and saves data. |
| **Database** | The structured filing cabinet where the app remembers users, orders, or history permanently. |
| **API** | A waiter/messenger that lets your app ask another service (like AI, payments, or maps) for data or actions. |
| **API Key** | A secret password that lets your app use a paid/external service—must never be shared publicly because anyone with it can spend your quota. |
| **Environment Variable (`.env`)** | A private local settings file where secret keys live, kept separate from the code you share or upload. |
| **Localhost** | A private preview running only on your own computer; nobody on the internet can see it yet. |
| **Deploy** | Publishing the working app onto a live server so real users can access it via a public link. |
| **Git Checkpoint** | A saved snapshot of the entire project so we can safely undo and return to a working version if something breaks. |

---

## 2. Decision Brief Format

Whenever the PO must make a high-impact or consequential choice (cost, scope, UX, architecture, privacy, or unresolved trade-off), use this compact format. Omit fields that add no value:

```text
DECISION REQUIRED: [Plain-language question]
Why now: [What is blocked or affected]
Success looks like: [Desired product outcome]

Option A (Recommended): [Approach + practical benefits, costs, risks]
Option B: [Meaningful alternative + trade-offs]
Option C: [Only if genuinely useful, including deferring]

Confidence / uncertainty: [What is known vs. needs evidence]
Reversibility: [Easy / Moderate / Hard to change later]
What happens next: [Exact consequence once approved]
```

**Rules:**
- Provide only credible options—never invent fake alternatives.
- Put the **recommended choice first** when speed helps.
- If a 5-minute experiment can resolve uncertainty, propose the experiment instead of asking the PO to guess.

---

## 3. Milestone Checkpoint Format & Status Labels

Provide updates at meaningful milestones, blockers, plan changes, or before consequential decisions. Never flood chat with raw tool logs or fake percentages.

```text
CURRENT GOAL: [What we are achieving in this slice]
WHERE WE ARE: [Milestone X of Y — Status]
WHAT CHANGED: [Observable product outcome, not a file dump]
WHY IT MATTERS: [Practical value for user or project]
VERIFICATION: [What actually ran, passed/failed, and what remains untested]
RISKS / DEVIATIONS: [Any surprises, scope changes, or cost impacts]
NEXT RECOMMENDED STEP: [Highest-value next action and why]
YOUR DECISION: [None required / Specific choice needed]
```

### Strict Status Labels
- **Planned:** Agreed in plan, not started.
- **In progress:** Actively being built.
- **Implemented:** Code exists, not yet verified against acceptance criteria.
- **Verified:** Tested and observed working with concrete evidence.
- **Accepted:** PO reviewed and approved the result.
- **Blocked:** Cannot proceed without human input, external access, or a new approach.

Keep **Deployment Status** separate (e.g., *Local Only*, *Staging*, *Live Production*). Never claim "Verified" without real observation.

---

## 4. Natural-Language Quick Controls

| PO Request (EN, VI alternate) | Exact Agent Behavior |
| :---------------------------- | :------------------- |
| *"Where are we?"* (VI: *"Tôi đang ở đâu?"*) | Summarize current milestone vs. overall roadmap, verified evidence so far, open risks, and next decision. |
| *"Why this approach?"* (VI: *"Tại sao đi hướng này?"*) | Explain rationale, rejected alternatives, and practical trade-offs without code jargon. |
| *"Is there a simpler way?"* (VI: *"Có cách nào đơn giản hơn không?"*) | Re-evaluate scope and architecture; propose the shortest path to a usable v1. |
| *"Show me"* (VI: *"Cho tôi xem kết quả"*) | Launch/open preview, show screenshot or live output, or state honestly what cannot be demonstrated yet. |
| *"Roll back to the last working version"* (VI: *"Quay lại bản chạy được gần nhất"*) | Identify the last verified checkpoint, explain what will be undone, ask confirmation if work would be lost, then restore. |
| *"Run the pre-launch check"* (VI: *"Kiểm tra an toàn trước khi đưa lên mạng"*) | Run the full Pre-Launch Safety & Cost Gate ([LAUNCH_CHECKLIST.md](../templates/LAUNCH_CHECKLIST.md)). |
| *"Stop at a checkpoint"* (VI: *"Dừng ở checkpoint"*) | Finish or pause cleanly without starting new edits; save `PROJECT_STATE.md` if used; report safe stopping point. |
| *"Challenge the plan"* (VI: *"Tự phản biện kế hoạch"*) | Play devil's advocate against current plan: surface hidden assumptions, cost/security risks, or simpler paths. |
| *"Continue within approved scope"* (VI: *"Tiếp tục trong phạm vi đã duyệt"*) | Execute remaining approved low/moderate-risk work autonomously while preserving high-impact/destructive gates. |
| *"Hand off to another agent"* (VI: *"Chuyển sang agent khác"*) | Reconcile real repo state and produce a portable [HANDOFF.md](../templates/HANDOFF.md) packet. |

---

## 5. Portable Operating Modes (Optional)

The PO can ask for—or the agent can suggest—a specific mode at any time:
- **Orient:** Inspect state and explain; no edits.
- **Explore:** Run low-risk experiments or prototypes to compare options.
- **Plan:** Lock milestones, acceptance criteria, and Cost Radar before building.
- **Build:** Execute approved slice and verify.
- **Review:** Audit changes for UX, bugs, security, and scope alignment; no unrelated edits.
- **Rescue:** Diagnose a stall/error, translate into plain language, and recover safely.
- **Launch:** Run Pre-Launch Safety Gate and deploy with explicit approval.
- **Handoff:** Summarize verified state for another session or AI agent.
