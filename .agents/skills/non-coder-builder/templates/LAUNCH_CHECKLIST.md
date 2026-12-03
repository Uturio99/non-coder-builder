# Pre-Launch Safety & Cost Checklist — {{PROJECT_NAME}}

Complete this gate before publishing or deploying to real users.

## 1. Functional Smoke Test
- [ ] Main user flow (happy path) tested end-to-end after final edit
- [ ] First-time / empty state looks clean and guides the user
- [ ] Invalid / blank input shows a friendly message instead of crashing
- [ ] Mobile / small-screen layout checked (if web/UI)

## 2. Secrets & Privacy Hygiene
- [ ] No API keys, passwords, or tokens hardcoded in source files or docs
- [ ] `.env` and credential files are in `.gitignore`
- [ ] No private personal/test data exposed in public repositories or logs

## 3. Cost & Abuse Guardrails
- [ ] Billing alerts / spending caps enabled on AI or cloud API accounts
- [ ] Expensive actions protected by basic rate limits or authentication
- [ ] Ongoing monthly cost reviewed and explicitly approved by Product Owner

## 4. Backup, Ownership & Rollback Plan
- [ ] Domain, hosting, repository, and API accounts registered under Product Owner's own email
- [ ] Self-edit steps and data export/backup method confirmed (if storing real user data)
- [ ] Legal & privacy obligations reviewed if collecting personal data or payments *(not legal advice)*
- [ ] 2-minute rollback plan documented (how to revert or take offline if broken)

## 5. Explicit Go-Live Sign-Off
- **Reviewed by (Agent):** [Date + summary of evidence]
- **Approved for launch by (Product Owner):** [Pending / Explicit confirmation]
