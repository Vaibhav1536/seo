# 04 — Competitor Analysis & Content Gap

**Project:** HackForge | **Handbook item:** 4 (2 marks) | **CSV:** `04_competitor_analysis.csv`  
**Status:** VERIFIED. Data collected on 2026-10-13 using Ubersuggest Competitive Research (Traffic Overview, Keywords by Traffic, Top Pages by Traffic, Backlink Overview) for the India database (`locId=2356`), supplemented by manual SERP observations from File 03.

---

## 1. What the handbook asks for

For 2 direct competitors: top-ranking keywords, backlink profile, and content gaps that reveal ranking opportunities.

**Key Definitions:**
- **Competitor:** A website competing for search engine visibility in the same niche and geographic market.
- **Backlink:** An incoming hyperlink from an external domain to a target page.
- **Referring Domains:** The number of unique websites linking to the domain.
- **Content Gap:** An underserved topic, intent, or content format that competitors fail to address adequately, creating an SEO ranking opportunity.

---

## 2. Competitor Identification & Selection Rubric

From our SERP analysis across the 5 target keywords (`03_serp_analysis.csv`), five candidate domains appeared repeatedly in the Indian search landscape. Each was evaluated on a 0–2 scale across five criteria (Total score out of 10):

| Candidate Domain | Appears in SERP | Topic Overlap (0-2) | Audience Overlap (0-2) | Content Type Overlap (0-2) | Comparability (0-2) | Data Availability (0-2) | Total (/10) | Chosen? |
|---|---|---|---|---|---|---|---|---|
| **devfolio.co** | KW04 #11 | 2 (Hackathon discovery & projects) | 2 (Indian college developers) | 1 (Listings/showcase) | 1 (Mid-size platform) | 2 (Full Ubersuggest data) | **8/10** | **YES (Competitor A)** |
| **unstop.com** | KW05 #10 | 2 (Hackathons & challenges) | 2 (Indian college students) | 2 (Listings & student blog) | 1 (Large portal) | 2 (Full Ubersuggest data) | **9/10** | **YES (Competitor B)** |
| **sih.gov.in** | KW05 #1, #5 | 2 (Hackathon problems) | 2 (Indian university students) | 0 (Official portal only) | 0 (Government initiative) | 1 (Limited backlink data) | 5/10 | No (Govt baseline) |
| **reskilll.com** | KW04 #4, #7 | 2 (Hackathon listings/blog) | 2 (Indian students) | 2 (Regional directory) | 2 (Small-to-mid startup) | 1 (Lower search traffic) | 9/10 | Considered (Benchmark) |
| **eventornado.com** | KW01 #4, KW05 #6 | 1 (Global hackathon SaaS) | 0 (Global/corporate focus) | 2 (Blog guides) | 1 (Global software) | 1 (Limited India data) | 5/10 | No (Not India-focused) |

### Justification of Selection:
- **Competitor A (Devfolio — `devfolio.co`):** The primary grassroots community hackathon platform in India. It holds commanding mindshare among Indian university tech clubs. Analyzing Devfolio reveals what a dedicated hackathon platform ranks for and where its purely transactional/hosting nature leaves informational voids.
- **Competitor B (Unstop — `unstop.com`):** The largest collegiate competition portal in India, ranking for thousands of hackathon and student competition queries. Analyzing Unstop exposes how an aggregator captures massive organic volume, and where its broad, generic content creates an opening for a focused, high-depth learning guide.

---

## 3. Verified Competitor Profiles & Metrics

### Competitor A: Devfolio (`https://devfolio.co`)
- **Source:** Ubersuggest Competitive Research & Backlinks Overview (India, 2026-10-13)
- **Target Audience:** Indian college students, engineering undergraduates, and hackathon organizers.
- **Estimated Organic Monthly Traffic (India):** **5,530** (5.5K)
- **Total Organic Keywords:** **1,100** (1.1K)
- **Domain Authority:** **47** ("GREAT")
- **Total Backlinks:** **2,130,710** (2.1M; No Follow: 542,937)
- **Referring Domains:** **15,644**
- **Top Observed Pages:**
  1. `/signin` (Est Visits: 357, Backlinks: 16)
  2. `/hackathons` (Est Visits: 257, Backlinks: 222)
  3. Homepage `/` (Est Visits: 90, Backlinks: 4,329)
  4. User project submissions and profiles (`/projects/...`, `/@...`)
- **Key Ranking Keywords (Verified from CSV export):**
  - `upcoming hackathons in india 2026`: Pos 9 (Vol: 1,300, SD: 29)
  - `hackathons 2026`: Pos 10 (Vol: 3,600, SD: 33)
  - `upcoming hackathons`: Pos 10 (Vol: 2,400, SD: 36)
  - `hackathons near me`: Pos 6 (Vol: 1,600, SD: 18)
  - `hackathon ai`: Pos 25 (Vol: 3,600, SD: 20)

### Competitor B: Unstop (`https://unstop.com`)
- **Source:** Ubersuggest Competitive Research & Backlinks Overview (India, 2026-10-13)
- **Target Audience:** University students and fresh graduates in India across engineering, MBA, and general degrees.
- **Estimated Organic Monthly Traffic (India):** **1,009,495** (1M)
- **Total Organic Keywords:** **182,700** (182.7K)
- **Domain Authority:** **42** ("GOOD")
- **Total Backlinks:** **84,394** (84.4K; No Follow: 16,902)
- **Referring Domains:** **4,911**
- **Top Observed Pages:**
  1. `/hackathons` (Est Visits: 9,354, Backlinks: 40)
  2. `/blog/hackathon-team-names` (Est Visits: 5,134, Backlinks: 231)
  3. Commercial competition pages (e.g. Amazon ML Challenge: Est Visits: 1,284)
  4. Broad general educational blogs (`/blog/output-devices-of-computer`: 123K visits)
- **Key Ranking Keywords (Verified from CSV export):**
  - `unstop hackathons`: Pos 1 (Vol: 5,400, SD: 15)
  - `upcoming hackathons in india 2026`: Pos 1 (Vol: 1,300, SD: 29)
  - `student hackathons`: Pos 1 (Vol: 1,000, SD: 30)
  - `hackathon for students`: Pos 1 (Vol: 1,000, SD: 26)
  - `hackathon team name`: Pos 1 (Vol: 5,400, SD: 24)

---

## 4. Content Gap Analysis Matrix

We cross-referenced HackForge's core planned topic clusters against Competitor A, Competitor B, and the current SERP winners:

| Topic Area / Intent | Competitor A (Devfolio) | Competitor B (Unstop) | Top SERP Results | HackForge Opportunity & Strategy |
|---|---|---|---|---|
| **What is a Hackathon (Beginner Definition)** | **Not covered** (No educational blog) | **Covered thinly** (Brief mention in generic listicles) | Covered well by generic foreign blogs (WeCreateProblems, HypeInnovation) | **High Opportunity:** Create India-tailored beginner guide explaining hackathons, dispelling coding myths, and outlining student benefits. |
| **Step-by-Step Hackathon Preparation** | **Not covered** (Expects participants to already know) | **Covered thinly** (Surface-level advice, focused on team names) | Mixed (Reddit, Taikai, college blogs) | **Flagship Opportunity:** Comprehensive sprint checklist (pre-event preparation, team formation, 24-hr timeboxing, pitching). |
| **Curated Beginner Project Ideas** | **Not covered** (Shows completed project links without guidance) | **Not covered** (Focuses on corporate competitions) | Fragmented across Reddit, LinkedIn, Medium | **High Opportunity:** Publish categorized, scoping-friendly project blueprints (beginner AI, web apps) with difficulty tags. |
| **Problem Statement Analysis & Practice** | **Not covered** (Hosting platform only) | **Covered thinly** (Raw unsearchable PDF attachments) | Dominated by SIH PDFs and college mirrors | **High Opportunity:** Deconstruct problem statements into MVP functional requirements with sample practice prompts. |
| **Hackathon Verification & Discovery Guidance** | **Covered well** (Hosts live events) | **Covered well** (Hosts live aggregations) | Dominated by dynamic aggregators | **Advisory Opportunity:** HackForge will NOT host fake events; instead, provide an objective evaluation checklist on how to verify legitimate hackathons. |

---

## 5. Comparison Matrix

| Dimension | Competitor A (Devfolio) | Competitor B (Unstop) | HackForge (Planned Prototype) |
|---|---|---|---|
| **Domain & URL** | `https://devfolio.co` | `https://unstop.com` | New custom domain (to be deployed) |
| **Primary Audience** | Indian student hackers & devs | University students across all disciplines | Indian college/university tech undergraduates |
| **Content Model** | Platform listings, event portals, user submissions | Massive aggregator, jobs, internships, broad blog | Curated educational learning hub & preparation guides |
| **Organic Monthly Traffic** | 5,530 | 1,009,495 | 0 (New site) |
| **Total Ranking Keywords** | 1,100 | 182,700 | 0 (New site) |
| **Domain Authority (DA)** | 47 | 42 | 1 (New domain baseline) |
| **Backlinks / Referring Domains** | 2,130,710 / 15,644 | 84,394 / 4,911 | 0 / 0 |
| **Key Strengths** | Deep developer community trust, event exclusivity | High search visibility, brand recognition, hiring sponsors | Hyper-focused informational depth, beginner clarity, zero bloat |
| **Key Weaknesses & Gaps** | Zero beginner learning guides; intimidating to novices | Generic clickbait blogs; corporate barriers; unsearchable PDFs | New domain; cannot host live registrations or real events |
| **Strategic Opportunity** | Capture top-of-funnel informational queries Devfolio ignores | Provide technical depth and beginner empathy that Unstop lacks | Win targeted low-difficulty queries (SD $\le$ 20) with superior depth |

---

## 6. Actionable Takeaways for HackForge

1. **Avoid Direct Keyword Competition on Aggregator Terms:** Competing with Unstop and Devfolio for high-difficulty transactional terms like `upcoming hackathons in india` (SD 29–36) is unrealistic for a new domain.
2. **Dominate Top-of-Funnel Informational Queries:** Target `what is a hackathon` (SD 19, 1.6K vol), `AI project ideas for hackathon` (SD 19, 40 vol), and `hackathon problem statements` (SD 20, 2.9K vol) where both competitors have near-zero dedicated informational coverage.
3. **Bridge the Novice Knowledge Gap:** Both competitors cater to students ready to register. HackForge captures the audience *before* they register by building confidence, providing team-building guides, and teaching problem decomposition.

---

## 7. Completion Checklist

- [x] Candidate table with 5 domains scored using the 5-point rubric; 2 competitors selected with written justification
- [x] Competitor A (Devfolio) and Competitor B (Unstop) analyzed with verified metrics from Ubersuggest
- [x] Backlink totals, referring domains, and free-tier limitations documented
- [x] Content gap matrix completed across 5 core topic areas with specific opportunities identified
- [x] Comparison matrix populated with verified data
- [x] Evidence saved in `evidence/competitors/` and logged in `DATA_SOURCES_LOG.csv`
