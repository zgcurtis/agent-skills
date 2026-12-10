---
name: creative-spec-check
description: Check a batch of ad creatives (images, video, HTML5, copy) against each platform's specs - dimensions, file size, duration, aspect ratio, character limits and safe zones - before trafficking. Use when asked to QA creatives, check ad specs, or prep assets for a launch.
---

# Creative Spec Check

Rejected creatives delay launches. This catches the problems before upload.

## Inputs
- The asset files (or a manifest with filename, dimensions, size, duration).
- Target platforms and placements.
- Ad copy per placement.

## Process
1. **Pull current specs.** Platform specs change, so look up the current spec page for each placement and note the date checked. Common baselines to verify against:
   - IAB display: 300×250, 728×90, 160×600, 300×600, 320×50, 970×250
   - Social video: 1:1, 4:5, 9:16 (stories/reels), 16:9
   - Copy: platform-specific headline, primary text and description limits
2. **Inspect each asset in code.** Read actual pixel dimensions, file size, format, duration, frame rate and audio presence (e.g. Pillow for images, `ffprobe` for video). Don't trust filenames.
3. **Check each placement:** dimensions or aspect ratio, max file size, duration range, format, copy length, text inside safe zones for 9:16 (keep key text away from top and bottom UI overlays).
4. **Brand and legal pass:** logo present, required disclaimers (financial services, alcohol, etc.), landing URL tagged and live.

## Output
| Asset | Platform / placement | Check | Result | Fix |
|---|---|---|---|---|

Result is pass, warn or fail. Summary at top: N assets, N pass, N fail, blocking issues first. For copy over limits, supply a trimmed version.

## Quality checks
- [ ] Specs are dated with source link.
- [ ] Dimensions and durations measured, not read from filenames.
- [ ] Every fail has a concrete fix.
