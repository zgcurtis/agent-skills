---
name: pacing-report
description: Build a media pacing and performance report from ad platform exports - spend vs budget, delivery vs plan, CPM, CTR, CPA and ROAS by campaign - with flags for under and over-pacing and recommended budget shifts. Use when asked for a pacing check, flight report, spend report or weekly media update.
---

# Pacing Report

## Inputs
- Platform exports (Google Ads, Meta, LinkedIn, DSP) with date, campaign, impressions, clicks, spend, conversions, revenue if available.
- Media plan: budget and flight dates per campaign, KPI targets (CPA, ROAS, CPM).
- Report date.

All calculations run in code on the exports. Never estimate in prose.

## Core calculations
- **Elapsed share** = days elapsed ÷ total flight days
- **Expected spend to date** = budget × elapsed share (or use the planned daily curve if the plan isn't linear)
- **Pacing index** = actual spend ÷ expected spend
  - under 0.90: under-pacing · 0.90 to 1.10: on pace · above 1.10: over-pacing
- **Projected end spend** = actual spend ÷ elapsed share
- **Required daily spend** = (budget − actual) ÷ days remaining
- **CPM** = spend ÷ impressions × 1,000 · **CTR** = clicks ÷ impressions · **CPA** = spend ÷ conversions · **ROAS** = revenue ÷ spend

Normalize campaign names first (see `campaign-naming-and-utm`) so rows join across platforms. Make conversion windows and attribution settings explicit; they differ by platform.

## Output
1. **Headline:** total spend vs expected, overall pacing index, the one campaign that needs action.
2. **Pacing table:** campaign, budget, spent, expected, index, projected end spend, required daily, status.
3. **Performance table:** campaign, CPM, CTR, CPA vs target, ROAS vs target.
4. **Recommendations:** specific budget moves ("shift $X/day from A, CPA 40% over target, to B, CPA 25% under, with headroom"), bid or audience changes, creative fatigue flags (CTR down more than 20% week over week on the same creative).
5. **Data notes:** missing days, platform discrepancies, attribution caveats.

## Quality checks
- [ ] Totals reconcile to the platform exports.
- [ ] Every recommendation names the campaign and the amount.
- [ ] Attribution windows are stated.
