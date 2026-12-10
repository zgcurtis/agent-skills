# Agent Skills

Reusable [Agent Skills](https://github.com/anthropics/skills) for the work I do: partnerships and startup programs, agent sandboxes, front-end and design, private wealth marketing, and ad tech.

Each skill is a folder with a `SKILL.md` (YAML frontmatter plus instructions) and, where useful, scripts. They follow the open Agent Skills format, so they work in Claude Code, Claude.ai and other agents that support the format.

![Validate skills](https://github.com/zgcurtis/agent-skills/actions/workflows/validate.yml/badge.svg)

## Skills

### Partnerships & startup programs
| Skill | What it does |
|---|---|
| [startup-program-application-review](skills/partnerships/startup-program-application-review/SKILL.md) | Scores startup-program applicants on a weighted rubric, maps them to credit tiers, and drafts replies |
| [partner-integration-brief](skills/partnerships/partner-integration-brief/SKILL.md) | One-page, sourced brief on a prospective partner: fit, motion, 90-day metrics |
| [ecosystem-map](skills/partnerships/ecosystem-map/SKILL.md) | Maps a market by layer and ranks partner targets by reach × fit ÷ effort |
| [co-marketing-launch-kit](skills/partnerships/co-marketing-launch-kit/SKILL.md) | Message house, blog, quickstart outline, social and a launch-day run-of-show for joint launches |
| [partner-qbr](skills/partnerships/partner-qbr/SKILL.md) | Quarterly partner review that ends in a keep / grow / fix / end decision |

### Agent sandboxes (E2B)
| Skill | What it does |
|---|---|
| [sandbox-site-preview](skills/agent-sandboxes/sandbox-site-preview/SKILL.md) | Serves agent-built pages from an isolated E2B sandbox and returns a shareable URL ([script](skills/agent-sandboxes/sandbox-site-preview/scripts/preview_site.py)) |
| [sandbox-data-analysis](skills/agent-sandboxes/sandbox-data-analysis/SKILL.md) | Runs agent-written pandas analysis in a sandbox and brings back findings and charts ([script](skills/agent-sandboxes/sandbox-data-analysis/scripts/analyze_csv.py)) |

### Front-end & design
| Skill | What it does |
|---|---|
| [landing-page-build](skills/frontend-design/landing-page-build/SKILL.md) | Conversion-focused, accessible landing pages with a deliberate visual direction |
| [design-system-audit](skills/frontend-design/design-system-audit/SKILL.md) | Measures style drift and proposes a consolidated token set with a migration map |
| [accessibility-review](skills/frontend-design/accessibility-review/SKILL.md) | WCAG 2.2 AA review with severity-ranked fixes in code |
| [ui-copy-polish](skills/frontend-design/ui-copy-polish/SKILL.md) | Rewrites buttons, errors, empty states and onboarding copy with a shared glossary |

### Private wealth
| Skill | What it does |
|---|---|
| [client-meeting-briefing](skills/private-wealth/client-meeting-briefing/SKILL.md) | One-page advisor prep for reviews and prospect meetings |
| [compliant-financial-content](skills/private-wealth/compliant-financial-content/SKILL.md) | Educational content for RIAs and broker-dealers, with SEC Marketing Rule / FINRA 2210 flags for compliance review |
| [advisor-recruiting-outreach](skills/private-wealth/advisor-recruiting-outreach/SKILL.md) | Segmented email and LinkedIn sequences for recruiting experienced advisors |

### Ad tech
| Skill | What it does |
|---|---|
| [campaign-naming-and-utm](skills/ad-tech/campaign-naming-and-utm/SKILL.md) | Naming convention, controlled UTM vocabulary and validated tracking links |
| [pacing-report](skills/ad-tech/pacing-report/SKILL.md) | Spend vs budget, pacing index, CPA/ROAS by campaign, with specific budget moves |
| [creative-spec-check](skills/ad-tech/creative-spec-check/SKILL.md) | Measures creatives against current platform specs before trafficking |

## Using these skills

**Claude Code:** copy a skill folder into `~/.claude/skills/` (personal) or `.claude/skills/` (project).

**Claude.ai:** zip a skill folder and upload it as a custom skill.

**The sandbox scripts:**
```bash
pip install e2b-code-interpreter
export E2B_API_KEY=...            # https://e2b.dev/dashboard
python skills/agent-sandboxes/sandbox-site-preview/scripts/preview_site.py ./my-site
```

## Writing a new skill
Start from [`template/SKILL.md`](template/SKILL.md). Every push runs [`scripts/validate_skills.py`](scripts/validate_skills.py) in CI, which checks frontmatter, naming and description length against the format.

```bash
python scripts/validate_skills.py skills
```

## Influences
Repos I learned from and recommend:
- [anthropics/skills](https://github.com/anthropics/skills): the reference implementation and spec
- [obra/superpowers](https://github.com/obra/superpowers): treating skills as a disciplined, composable workflow
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills): production engineering skills, especially front-end and accessibility
- [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill): design intelligence for agent-built UI
- [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills): marketing workflows as skills
- [e2b-dev/E2B](https://github.com/e2b-dev/E2B): the sandbox runtime behind the agent-sandbox skills

## License
MIT
