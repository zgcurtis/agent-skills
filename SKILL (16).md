---
name: ui-copy-polish
description: Rewrite interface text - buttons, labels, empty states, errors, onboarding and pricing copy - to be clear, specific and consistent in voice. Use when asked to improve UI copy, microcopy, error messages, onboarding text, or a product's tone.
---

# UI Copy Polish

## Inputs
- The screens or strings (screenshots, JSON locale file, or pasted text).
- Product voice, if defined. Otherwise infer it from the best existing copy and state the inference.

## Rules
1. **Buttons say what happens.** "Create sandbox", not "Submit". Verb plus object.
2. **Errors explain and recover.** What happened, why (if useful), what to do next. Never blame the user. "That API key has expired. Generate a new one in Settings." beats "Invalid credentials."
3. **Empty states teach.** What goes here, why it matters, the one action to start.
4. **Front-load meaning.** Most important word first; cut filler ("Please note that...").
5. **One term per concept.** If it's a "workspace" on one screen, it's not a "project" on the next. Produce a glossary.
6. **Numbers and units are explicit.** "$0.08 per vCPU-hour", not "low cost".
7. **Sentence case** for UI unless the brand says otherwise.

## Process
1. Inventory every string, grouped by screen.
2. Flag each: unclear, inconsistent, too long, wrong tone, or fine.
3. Rewrite flagged strings. Keep length similar for layout safety; note any that grow by more than 30%.
4. Build the glossary of key terms.

## Output
| Screen | Original | Revised | Why |
|---|---|---|---|

Then the glossary, and voice notes (3 to 5 do/don't pairs) the team can reuse.

## Quality checks
- [ ] No string changed meaning.
- [ ] Glossary terms are used consistently across all revisions.
- [ ] Every error message includes a next step.
