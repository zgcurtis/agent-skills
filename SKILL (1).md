---
name: campaign-naming-and-utm
description: Generate and validate consistent campaign, ad set and creative names plus UTM-tagged URLs across ad platforms, email and partner channels, so reporting joins cleanly. Use when asked to build UTMs, set a naming convention, tag a launch, or clean up messy campaign data.
---

# Campaign Naming & UTM

Attribution breaks on inconsistent names. "LinkedIn", "linkedin", "LI" and "linked_in" become four sources in every report. One convention, enforced, fixes it.

## Default convention (adapt to the team's)
**Campaign name:** `{yyyymm}_{objective}_{audience}_{offer}_{geo}`, e.g. `202612_leadgen_advisors_retirement-guide_us`

**UTM parameters**, all lowercase, hyphens within values, no spaces:
| Parameter | Meaning | Allowed values (example) |
|---|---|---|
| `utm_source` | Where the click came from | `linkedin`, `google`, `meta`, `newsletter`, `partner-{name}` |
| `utm_medium` | Channel type | `paid-social`, `cpc`, `display`, `email`, `organic-social`, `referral` |
| `utm_campaign` | The campaign name above | |
| `utm_content` | Creative or placement variant | `video-15s-a`, `carousel-b`, `cta-button` |
| `utm_term` | Keyword or audience segment | paid search keyword or segment id |

## Process
1. Confirm or set the allowed-value lists for source and medium. These are the controlled vocabulary.
2. For each link: build the URL, preserving any existing query string and fragment (`#` stays last), URL-encode values.
3. Validate: lowercase, only allowed source/medium values, no spaces, no duplicate params, landing page returns 200.
4. Output a tracking sheet.

## Output
| Channel | Placement | Final URL | Campaign | Source | Medium | Content |
|---|---|---|---|---|---|---|

Plus, when cleaning existing data: a mapping table from messy values to canonical values, with row counts.

## Quality checks
- [ ] Every value is in the controlled vocabulary.
- [ ] Existing query parameters and anchors preserved.
- [ ] Never put personal data (emails, names) in UTMs.
- [ ] Internal site links are not UTM-tagged (it overwrites the real session source).
