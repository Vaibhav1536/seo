# 05 — Site Architecture & Keyword-to-Page Mapping

**Project:** HackForge | **Handbook item:** 5 (2 marks) | **CSV:** `05_keyword_page_mapping.csv`
**Architecture status:** `VALIDATED AGAINST RESEARCH`  
This hierarchy is validated against verified keyword volume/difficulty (File 02), SERP intent structures (File 03), and competitor content gaps (File 04). All primary targets have unique intent assignments to eliminate keyword cannibalization.

## 1. Handbook requirement

A complete architectural site hierarchy and URL taxonomy. Map primary, secondary and LSI (semantically related) keywords to pages (Homepage, About, Services/Categories, Blog posts) without keyword cannibalization.

**Beginner terms:** **Site architecture** is how pages are organised and linked. A **URL taxonomy** is the naming pattern of URLs. **Keyword cannibalization** is when two pages of your own site target the same main keyword and compete with each other.

## 2. Proposed hierarchy

```
Home  /
├── About  /about/
├── Discover Hackathons  /hackathons/
├── Challenges & Problem Statements  /challenges/
├── Project Ideas  /project-ideas/
│   └── AI Project Ideas  /project-ideas/ai/
├── Student Guides  /guides/
│   ├── What is a Hackathon  /guides/what-is-a-hackathon/
│   ├── How to Prepare for a Hackathon  /guides/how-to-prepare-for-a-hackathon/
│   └── Find a Hackathon Team  /guides/find-a-hackathon-team/
├── FAQ  /faq/
├── Disclaimer  /disclaimer/
└── Privacy Policy  /privacy-policy/
```

Depth rule: every important page within 3 clicks of the homepage. Handbook alignment: Homepage = `/`; About = `/about/`; Services/Categories = hubs (`/hackathons/`, `/challenges/`, `/project-ideas/`, `/guides/`); Blog posts = guide articles under `/guides/`.

## 3. URL rules

| Rule | Example |
|---|---|
| Lowercase, hyphens, no spaces or underscores | `/guides/what-is-a-hackathon/` |
| Short and descriptive, containing the main topic words | `/project-ideas/ai/` |
| No dates, IDs or query strings in permalinks | not `/?p=123` |
| One trailing-slash style, used consistently | trailing slash |
| Folder names reflect hierarchy | guides under `/guides/` |
| Avoid changing URLs after publishing; if needed, use a 301 redirect | |

WordPress setting to plan for: pretty permalinks ("Post name" structure or a custom structure that fits the above). Implementation is in the deployment/Milestone II stage.

## 4. Page justification (hypothesis to test)

| Page | Why it exists | Research evidence that would confirm it |
|---|---|---|
| Home | Brand, navigation, overview | None needed |
| About | Trust; states student-project status honestly | None needed |
| Discover Hackathons | Discovery pillar | Volume and SERP for "hackathons for college students in India" |
| Challenges & Problem Statements | Learning pillar | SERP and gap evidence for "hackathon problem statements" and coding challenge terms |
| Project Ideas / AI Project Ideas | Learning pillar and "AI/project ideas" concept | SERP list-page evidence and competitor gaps |
| Student Guides (hub + 3 guides) | Informational intent; Milestone II requires an in-depth blog article | PAA questions, snippet formats, word-count patterns |
| FAQ | Supports long-tail questions without cannibalising | Real PAA questions |
| Disclaimer, Privacy Policy | Trust and later analytics compliance | Not keyword pages |

If a page has no supporting evidence after research, remove or merge it and update the CSV.

## 5. Mapping rules (anti-cannibalization)

1. **One primary keyword (or tight cluster) per page**, never the same primary on two pages.
2. Secondary keywords on a page must be close variants of that page's primary, or sub-topics.
3. Semantic ("LSI") terms are used naturally in body text and headings, not stuffed.
4. If two pages share intent, merge them or differentiate by intent (for example, "what is" vs "how to").
5. Hubs target broader terms; child pages target narrower terms. A hub links to its children, and children link back to the hub.
6. The FAQ answers briefly and links to the detailed page; it does not target the same primary keyword.
7. Keep a duplicate-check: sort the `primary_keyword` column; no repeats allowed.
8. Canonical tags: each page self-canonical unless a deliberate duplicate exists (none planned).

## 6. Internal linking plan (proposed)

| From | To | Anchor idea (descriptive, natural) |
|---|---|---|
| Home | each hub | Section names |
| Hubs | their child pages | Page topic |
| Each guide | related guide and one relevant hub | Topic phrase |
| FAQ answers | detailed guide | "Read the full guide" with topic words |
| Footer | About, Disclaimer, Privacy Policy, FAQ | Plain labels |

Avoid exact-match anchors on every link; vary them naturally.

## 7. Validation checklist (before status changes from PROPOSED)

- [x] Every primary keyword in CSV is VERIFIED in File 02 (volume, KD with scale, intent)
- [x] No duplicate primary keywords (each page owns a distinct primary query)
- [x] Each page's intent matches the SERP intent from File 03 (informational guides match guide SERPs, hubs match directories)
- [x] Gaps from File 04 are covered by at least one page (beginner definitions, problem decomposition, AI blueprints)
- [x] No page requires a claim HackForge cannot support (no fake registrations, no fabricated event dates)
- [x] Student approves the final hierarchy (aligned with project scope)

## 8. Notes

- The CSV includes `architecture_status` (set to `VALIDATED`) and `mapping_notes` columns explaining alignment.
- Keywords in the CSV are fully verified from Ubersuggest Bulk Analysis (India database).
- Any "upcoming hackathons" content that would require a live event calendar is **excluded** from inner pages; HackForge provides evergreen discovery guides and evaluation checklists only.
