# Worked Mini-Session: Booking Page for a Local Dog Groomer

## 1. Idea & 4 Plain Questions (Stage 0)

**Product Owner (PO):** "I want a simple booking site for my dog grooming shop. Just build it fast, don't ask a bunch of technical questions!"

**Agent:** "I can build this quickly, and to make sure v1 matches what you actually need without rework, let's lock 4 quick details first:
1. **Who books?** Just pet owners picking a time slot, or do you also need staff logins?
2. **After they book:** Should it send you an email/SMS alert, or just save to a list you check?
3. **Visual style:** Do you prefer a warm, playful look (soft cream/peach, rounded cards) or clean and minimal (white/slate), or a site you like the feel of?
4. **Payments:** Pay at the shop (free/simple) or online deposits right now?"

**PO:** "Just pet owners, email alert to me, warm and playful look, pay at the shop."

## 2. v1 / Later / Non-Goals Split (Stage 0)

**Agent:** "Here is our v1 scope so we ship fast without bloat:
- **v1 Must-Haves:** Mobile-friendly booking form (service, dog size, date/time, owner contact) + confirmation screen + email alert to you.
- **Later (v2):** Online deposits, SMS reminders, customer accounts.
- **Non-Goals:** Multi-location calendar or staff payroll."

## 3. Decision Brief with Cost Radar (Stage 1)

```text
DECISION REQUIRED: How should we store bookings and send email alerts for v1?
Why now: Determines whether you need any paid account or API key before we build.
Success looks like: Every booking is saved reliably and emails you within seconds.

Option A (Recommended): Local SQLite file + free-tier Resend email (up to 3,000 emails/month)
  - Cost Radar: $0/month for v1; $0 setup; you only create 1 free Resend account later.
  - Risk / Reversibility: Low risk, easy to upgrade to a cloud database later.
Option B: Full cloud database + paid CRM integration
  - Cost Radar: ~$15–$25/month recurring; extra account setup now.

What happens next: Once you approve Option A, I'll show a clickable UI mockup first.
```

**PO:** "Approved Option A."

## 4. Milestone Checkpoint (Stage 3 -> 4)

```text
CURRENT GOAL: Working booking form + confirmation screen (Local Working)
WHERE WE ARE: Milestone 2 of 3 — Verified (Local Only; not deployed)
WHAT CHANGED: Built the warm-toned booking page, saved bookings locally, and wired the email alert.
WHY IT MATTERS: Customers can pick a slot on mobile or desktop and see instant confirmation.
VERIFICATION: Tested happy path (booking saved), empty form (shows clear field errors), and mobile width (375px). Live email delivery is untested until you add your Resend API key to `.env`.
RISKS / DEVIATIONS: None; $0/month cost unchanged.
NEXT RECOMMENDED STEP: Add your Resend API key via the 3-step guide so we can test a real email alert.
YOUR DECISION: Ready for the 3-step Resend key setup?
```
