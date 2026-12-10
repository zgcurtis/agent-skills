---
name: accessibility-review
description: Review a web page or component for WCAG 2.2 AA issues - semantics, keyboard, focus, contrast, forms, media and motion - and return prioritized fixes with code. Use when asked for an accessibility check, a11y review, WCAG audit, or before shipping any public page.
---

# Accessibility Review

## Inputs
- HTML (or a URL to fetch), plus CSS. Screenshots help for contrast and focus.

## Checklist (WCAG 2.2 AA)
**Structure**
- One `h1`; heading levels don't skip.
- Landmarks: `header`, `nav`, `main`, `footer`.
- Lists are real lists; tables have headers.
- `lang` set on `html`.

**Keyboard and focus**
- Everything interactive is reachable and usable by keyboard, in a logical order.
- Visible focus indicator on every focusable element; not removed with `outline: none` without a replacement.
- Focus not hidden behind sticky headers (2.4.11).
- No keyboard traps; modals trap focus while open and return it on close.
- Skip link to main content.

**Color and contrast**
- Body text 4.5:1; large text and UI components 3:1.
- Information is not conveyed by color alone.

**Forms**
- Every input has a programmatic label.
- Errors are described in text and tied to the field (`aria-describedby`).
- Don't make users re-enter info already given in the same flow (3.3.7).

**Targets and pointer**
- Touch targets at least 24×24 CSS px (2.5.8).
- Drag interactions have a single-pointer alternative (2.5.7).

**Media and motion**
- Images: meaningful `alt` or empty for decorative.
- Video has captions; autoplaying motion can be paused.
- Respect `prefers-reduced-motion`.

**ARIA**
- Native elements first (`button`, not `div role="button"`).
- No ARIA is better than wrong ARIA.

## Output
A table sorted by severity:

| Severity | WCAG | Issue | Where | Fix (code) |
|---|---|---|---|---|

Severity: **Blocker** (a user cannot complete the task), **Major** (significant difficulty), **Minor** (friction). Then a short summary and the three fixes to do first.

## Quality checks
- [ ] Every finding cites a success criterion number.
- [ ] Every fix includes a code snippet.
- [ ] Contrast ratios are computed, not eyeballed.
