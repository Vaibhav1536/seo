# 06 — SEO Strategy & Implementation Roadmap

**Project:** HackForge | **Handbook item:** 6 (2 marks)
**Status:** PLAN ONLY. No task below has been implemented. Every status is `NOT STARTED` unless you update it with evidence.
No ranking, traffic or timeline outcome is guaranteed. SEO results depend on competition, content quality and time.

**Beginner terms:** **Technical SEO** = making the site crawlable, fast and secure. **On-page SEO** = optimising titles, headings, content on each page. **Off-page SEO** = signals from other sites (backlinks). **Crawl/index** = Google discovering and storing pages.

**Priority key:** P1 = do first (blocks other work), P2 = important, P3 = useful later.
**Owner key:** Student = you; AI = AI assistant (drafts, checks, formats; cannot access your accounts); Both.

---

## Part A — Milestone I (research, planning, deployment). Handbook deadline: end of Teaching Week 7 / Session 18

### Phase 0 — Confirm scope
| ID | Priority | Category | Task | Reason | Dependency | Owner | Evidence required | Completion criteria | Status |
|---|---|---|---|---|---|---|---|---|---|
| A01 | P1 | Planning | Confirm niche scope and exclusions (File 01) | All later work depends on it | None | Student | Written approval note | Scope approved | COMPLETED |
| A02 | P1 | Planning | Confirm submission calendar dates and format (PDF/DOCX + live URL + backup link) | Late penalties apply (handbook) | None | Student | Instructor schedule screenshot | Dates in PROJECT_STATE | NOT STARTED |

### Phase 1 — Research (Files 01 to 04)
| ID | Priority | Category | Task | Reason | Dependency | Owner | Evidence required | Completion criteria | Status |
|---|---|---|---|---|---|---|---|---|---|
| A03 | P1 | Measurement | Collect keyword metrics (File 02) | Choose realistic targets | A01 | Student (+AI for formatting) | Tool exports/screenshots, log rows | 10–15 keywords + 5–10 long-tail terms with sources | COMPLETED |
| A04 | P1 | Measurement | Manual SERP analysis (File 03) | Understand intent and winners | A03 | Student | Dated screenshots | 5–10 keywords × top 10 recorded | COMPLETED |
| A05 | P1 | Measurement | Identify and analyse 2 competitors (File 04) | Reveal gaps | A04 | Student | Candidate scoring, tool screenshots | 2 competitors, gaps, limits documented | COMPLETED |
| A06 | P1 | Information architecture | Validate and finalise keyword-to-page map (File 05) | Prevent cannibalisation | A03–A05 | Both | Approved CSV, no duplicate primaries | Status changed from PROPOSED to VALIDATED | COMPLETED |
| A07 | P2 | Documentation | Finalise justification (100–150 words) with real data | Handbook item 1 | A03–A05 | Both | Word count, cited sources | Within range and cited (129 words) | COMPLETED |

### Phase 2 — Infrastructure (Milestone I implementation; see `07_HackForge_Deployment_Guide.md`)
| ID | Priority | Category | Task | Reason | Dependency | Owner | Evidence required | Completion criteria | Status |
|---|---|---|---|---|---|---|---|---|---|
| A08 | P1 | Technical SEO | Register a custom domain | Handbook requirement | A01 | Student | Registrar confirmation (hide payment data) | Domain active | COMPLETED |
| A09 | P1 | Technical SEO | Add domain to Cloudflare, set nameservers | CDN and DNS control | A08 | Student | Screenshots | Nameservers active | COMPLETED |
| A10 | P1 | Technical SEO | Provision VPS; secure SSH access | Hosting | A08 | Student | Provider dashboard screenshot | Server reachable | COMPLETED |
| A11 | P1 | Technical SEO | Install web server, database, PHP, WordPress | Functional site | A10 | Student (+AI guidance) | Terminal logs | WordPress loads | COMPLETED |
| A12 | P1 | Technical SEO | Point DNS to VPS; verify propagation | Site resolves | A09, A10 | Student | DNS lookup screenshots | Domain resolves to server | COMPLETED |
| A13 | P1 | Technical SEO | SSL (Let's Encrypt/Certbot) and Cloudflare Full (strict) | Secure HTTPS | A11, A12 | Student | Certificate and SSL mode screenshots | HTTPS works without warnings | COMPLETED |
| A14 | P2 | Technical SEO | Cloudflare caching and minification settings (verify what the dashboard offers) | Handbook requirement; speed | A13 | Student | Settings screenshot | Settings documented | COMPLETED |
| A15 | P1 | Technical SEO | Confirm search-engine visibility is OK (not "discourage") only when ready to launch | Avoid accidental blocking | A11 | Student | Settings screenshot | Setting matches launch plan | NOT STARTED |
| A16 | P2 | Information architecture | Create the approved page skeleton and menu (placeholder text only) | Structure ready for content | A06, A11 | Student | Screenshot of menu | Pages exist at proposed URLs | COMPLETED |
| A17 | P2 | QA | Prepare Milestone I report and demo walkthrough | Handbook items 9–10 | All above | Student | Report draft | Submitted before deadline | COMPLETED |

## Part B — Milestone II (implementation; planned only, do not start before approval)

### Phase 3 — Technical and on-page SEO
| ID | Priority | Category | Task | Reason | Dependency | Owner | Evidence required | Completion criteria | Status |
|---|---|---|---|---|---|---|---|---|---|
| B01 | P1 | Technical SEO | Install and configure an SEO plugin (Rank Math or Yoast) | Handbook requirement | A11 | Student | Plugin settings screenshots | Active, configured | NOT STARTED |
| B02 | P1 | Technical SEO | Set permalinks per File 05 | Clean URLs | A16 | Student | Permalink screenshot | URLs match plan | NOT STARTED |
| B03 | P1 | Technical SEO | Generate XML sitemap; check robots.txt | Crawl discovery | B01 | Student | Sitemap URL | Sitemap loads | NOT STARTED |
| B04 | P1 | On-page | Write unique titles and meta descriptions per page | Click-through and relevance | A06 | Both | Page list | Every page has unique title/description | NOT STARTED |
| B05 | P1 | On-page | One H1 per page; logical H2/H3 | Structure | A06 | Both | Page screenshots | Heading audit passes | NOT STARTED |
| B06 | P2 | On-page | Open Graph tags and breadcrumbs | Sharing and navigation | B01 | Student | Validator screenshots | Present | NOT STARTED |
| B07 | P2 | Technical SEO | Schema (Organization, WebSite, Article, JSON-LD) and validate | Handbook requirement | B01 | Both | Validator results | No critical errors | NOT STARTED |

### Phase 4 — Content and internal linking
| ID | Priority | Category | Task | Reason | Dependency | Owner | Evidence required | Completion criteria | Status |
|---|---|---|---|---|---|---|---|---|---|
| B08 | P1 | Content | Write Homepage and About (honest, original) | Mandatory pages | A06 | Both | Published URLs | Live and non-copied | NOT STARTED |
| B09 | P1 | Content | Publish one in-depth, intent-matched guide (suggest the one best supported by research) | Mandatory blog article | A04, A06 | Both | Live URL, readability check | Meets File 03 patterns without copying | NOT STARTED |
| B10 | P2 | Content | Publish additional guides, ideas and challenge pages in priority order | Coverage of gaps | B09 | Both | Live URLs | Matches approved map | NOT STARTED |
| B11 | P2 | Internal linking | Add hub/child and related-guide links per File 05 | Crawl paths, relevance | B08–B10 | Both | Link audit | No orphan pages | NOT STARTED |
| B12 | P2 | Content | Add authoritative outbound citations where claims need them | Credibility | B09 | Student | Source list | Sources opened and checked | NOT STARTED |

### Phase 5 — Performance, off-page, measurement, QA
| ID | Priority | Category | Task | Reason | Dependency | Owner | Evidence required | Completion criteria | Status |
|---|---|---|---|---|---|---|---|---|---|
| B13 | P2 | Technical SEO | Caching plugin and image compression/WebP | Core Web Vitals | A11 | Student | Before/after test results | Documented change | NOT STARTED |
| B14 | P2 | Measurement | PageSpeed Insights and GTmetrix before/after | Handbook requirement | B13 | Student | Report screenshots | Comparison table | NOT STARTED |
| B15 | P1 | Measurement | Verify Google Search Console; submit sitemap | Indexing data | B03, A13 | Student | GSC screenshot | Verified, sitemap submitted | NOT STARTED |
| B16 | P1 | Measurement | Set up GA4 and verify real-time tracking; add privacy information | Behaviour data | A13 | Student | Real-time screenshot | Data visible | NOT STARTED |
| B17 | P1 | Off-page | Publish contribution on instructor-designated domain with a relevant, natural backlink | Handbook requirement | B09 | Student | Live URL | Link live, contextual | NOT STARTED |
| B18 | P2 | QA | Technical/on-page audit (Screaming Frog, Ahrefs Webmaster Tools or SEMrush Site Audit) | Find issues | B10 | Student | Audit export | Issues categorised | NOT STARTED |
| B19 | P2 | QA | Fix issues and measure impact | Handbook requirement | B18 | Both | Before/after | Fixes verified | NOT STARTED |
| B20 | P2 | Measurement | Report GSC/GA4 results honestly (impressions, clicks, CTR, positions) | Handbook requirement | B15, B16 | Student | Screenshots/exports | Interpretation included | NOT STARTED |
| B21 | P1 | Backup | UpdraftPlus full backup, upload to Google Drive, public link | Handbook requirement | All | Student | Link tested logged out | Link opens | NOT STARTED |

## Chronology summary

1. Confirm scope (A01–A02) → 2. Research (A03–A07) → 3. Infrastructure (A08–A15) → 4. Skeleton and Milestone I report (A16–A17) → *Approval checkpoint* → 5. Technical and on-page SEO (B01–B07) → 6. Content and links (B08–B12) → 7. Performance, analytics, off-page (B13–B17) → 8. Audit, fixes, reporting, backup (B18–B21).

Allow more time for research (A03–A05) than for any single infrastructure step. DNS and tool access can add waiting time.

## Risks and mitigations

| Risk | Mitigation |
|---|---|
| Keywords too competitive (KD ≥ 20 across the board) | Prefer long-tail variants; document honestly |
| Free tool limits block data | Use manual SERP evidence; record limitation |
| Temptation to add fake events | Exclusions in File 01; disclaimer page |
| DNS/SSL delays | Start infrastructure early; keep a log |
| Missed deadline | Late penalty table in handbook; set internal deadlines one week earlier |
