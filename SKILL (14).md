---
name: design-system-audit
description: Audit a website, app or codebase for design-system consistency - colors, type scale, spacing, radii, components and tokens - and produce a findings report plus a consolidated token set. Use when asked to audit a UI, clean up inconsistent styles, or start a design system from an existing product.
---

# Design System Audit

Most products drift: 14 grays, 9 font sizes, three button styles. This skill measures the drift and proposes the smallest system that covers real usage.

## Inputs
- A URL, screenshots, or the CSS/component source.
- Any existing brand guide or token file.

## Process
1. **Inventory.** From the CSS (or computed styles), extract every unique value for: color, font-family, font-size, font-weight, line-height, spacing (margin, padding, gap), border-radius, shadow. Count occurrences. Do this in code, not by eye.
2. **Cluster.** Group near-duplicates (e.g. `#1a1a1a`, `#1b1b1b`, `#191919`; or 15px and 16px). Each cluster becomes one token candidate.
3. **Component pass.** List every variant of the core components: button, input, card, link, heading, badge, modal. Note which differ for no reason.
4. **Accessibility pass.** Check text/background contrast pairs against WCAG AA.
5. **Propose tokens.**
   - Color: semantic names (`--color-text`, `--color-surface`, `--color-accent`), not raw (`--gray-7`), backed by a small primitive palette.
   - Type: a modular scale (e.g. 1.2 or 1.25 ratio), 5 to 7 steps.
   - Space: a 4px or 8px base scale.
   - Radius and shadow: 3 steps each at most.
6. **Migration map.** Old value to new token, with occurrence counts so the team can fix the biggest offenders first.

## Output
1. Summary: drift score (unique values before vs after), top 5 issues.
2. Token file (CSS custom properties, plus JSON if asked).
3. Component findings table: component, variants found, recommended variants, reason.
4. Contrast failures with suggested fixes.
5. Migration map.

## Quality checks
- [ ] Counts come from code, not estimates.
- [ ] Proposed tokens cover at least 95% of existing usages.
- [ ] Every contrast pair in the new tokens passes AA.
