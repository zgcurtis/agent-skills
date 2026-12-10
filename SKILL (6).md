---
name: startup-program-application-review
description: Score and triage applications to a developer-platform startup program (credits, support, co-marketing) against a consistent rubric, and draft the accept, waitlist or decline reply. Use when asked to review startup program applications, triage a batch of applicants, or decide who gets credits.
---

# Startup Program Application Review

Startup programs for developer platforms (cloud credits, sandbox credits, API credits) get far more applicants than they can support. This skill makes review consistent, fast and explainable, so every decision can be defended to the applicant and to finance.

## When to use
- Reviewing one application or a batch (CSV, form export, pasted list).
- Recalibrating the rubric after a cohort ends.
- Not for enterprise deals or paid partnerships: use `partner-integration-brief`.

## Inputs to gather
1. The applications: company, site, founders, stage, funding, use case, expected usage.
2. The program's tiers and what each one grants (for example: Tier 1 = $X credits + Slack channel; Tier 2 = + solutions-engineer hours + co-marketing).
3. Eligibility hard rules (e.g. under N years old, under $Y raised, backed by a partner VC or accelerator).
4. Current budget left this quarter, if known.

If tiers or hard rules are missing, ask once, then proceed with the defaults below and say so.

## Process
1. **Hard-rule screen.** Drop anyone who fails eligibility. Record the specific rule.
2. **Verify the basics.** Check the website loads, the product exists, and the founders are real people with a public footprint. Flag anything you could not verify instead of guessing.
3. **Score on the rubric (1 to 5 each):**

   | Criterion | Weight | What a 5 looks like |
   |---|---|---|
   | Product fit | 30% | Core product cannot work without the platform (e.g. an agent that must execute code) |
   | Usage potential | 25% | Credible path to meaningful monthly usage within 6 months |
   | Team & traction | 20% | Shipped product, real users, credible investors or accelerator |
   | Ecosystem value | 15% | Open source, a framework integration, or a public build others will copy |
   | Story value | 10% | A case study or launch the platform would want to co-market |

4. **Map score to tier.** 4.0+ = top tier; 3.0 to 3.9 = standard tier; 2.0 to 2.9 = waitlist; below 2.0 = decline. Adjust down if the quarterly budget is tight, and say that you did.
5. **Draft the reply** for each applicant (see Output).

## Output
A triage table, then one reply per applicant.

```
| Company | Score | Tier | Key reason | Flags |
```

Replies: under 120 words, warm, specific to their use case, with a clear next step. Declines name the reason and what would change the answer ("reapply once you're in production"). Never promise anything outside the tier.

## Quality checks
- [ ] Every score has a one-line reason a colleague could audit.
- [ ] Nothing unverified is presented as fact.
- [ ] Tier totals fit inside the stated budget.
- [ ] Top-tier picks list a concrete 30-day activation goal (first sandbox, first production deploy, case-study draft).
