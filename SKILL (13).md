---
name: landing-page-build
description: Design and build a conversion-focused landing page as clean, responsive, accessible HTML and CSS from a brief - with a deliberate visual direction rather than a generic template. Use when asked to make a landing page, product page, signup page, or event or program page.
---

# Landing Page Build

## Inputs to gather
- **One goal.** The single action the page exists for (sign up, apply, book a call). If there are two, ask which wins.
- **Audience** and what they already believe.
- **Proof** available: logos, numbers, quotes, screenshots. Never invent any of these.
- **Brand:** colors, type, existing site to match. If none, choose a direction (below).

## Pick a visual direction before writing code
Write two lines: the mood (e.g. "technical, calm, precise") and three concrete choices that express it (typeface pairing, palette, one signature element such as a monospace terminal motif or oversized numerals). Generic gradient-plus-stock-illustration pages are the failure mode to avoid.

## Page structure (adapt, don't pad)
1. **Hero.** Headline stating the outcome (under 10 words), a subhead naming who it's for and how, one primary CTA, one visual that shows the product.
2. **Proof strip.** Logos or one hard number.
3. **How it works.** 3 steps, each a short phrase plus one sentence.
4. **Benefits.** 3 to 4, each tied to a pain the audience has. Features go in the sentence, not the heading.
5. **Social proof.** Quote with name, role and company (real only).
6. **FAQ.** The 4 to 6 objections that stop people converting.
7. **Final CTA.** Repeat the primary action.

## Build rules
- Semantic HTML (`header`, `main`, `section`, `footer`, one `h1`).
- Mobile-first CSS with a fluid type scale (`clamp()`), max line length around 70 characters.
- Design tokens as CSS custom properties (color, space, radius, type).
- Color contrast meets WCAG AA (4.5:1 body text, 3:1 large text and UI).
- Every image has meaningful `alt` text or `alt=""` if decorative.
- No layout shift: set image dimensions.
- One file unless asked otherwise; no framework required.

## Preview
Serve it with `sandbox-site-preview` to get a shareable link.

## Quality checks
- [ ] The goal is obvious within 5 seconds of landing.
- [ ] Works at 375px, 768px and 1440px widths.
- [ ] Passes `accessibility-review`.
- [ ] No placeholder proof left unmarked.
