# 03 — SERP & Ranking Analysis

**Project:** HackForge | **Handbook item:** 3 (2 marks) | **CSV:** `03_serp_analysis.csv`  
**Status:** VERIFIED. Data collected on 2026-10-13 using Ubersuggest SERP Analysis (India database) and live Google incognito SERP inspection (`gl=in`, `hl=en`). All 50 organic results across 5 target keywords are verified with saved exports and screenshots in `evidence/serp/`.

---

## 1. What a SERP analysis is

A **SERP** (Search Engine Results Page) is what Google shows for a query. Analysing it tells you: who ranks, what type of page wins (guide, list, platform, forum, video), how long and how structured those pages are, and which SERP features appear. This shows what Google rewards for that intent, which you then match with original, honest content.

Handbook requires: top-ranking URLs, featured snippets, People Also Ask (PAA) boxes, content length, structural patterns.

---

## 2. Important caveats (recorded for the final report)

- SERPs vary by **date, location, device, language, Google account, search history and personalization**. These snapshots represent observations on 2026-10-13 from India.
- Search location parameters used: `gl=in` (India geo-targeting) in Chrome private browsing mode, combined with Ubersuggest's location database for India (`locId=2356`).
- We do not claim to know Google's proprietary ranking algorithm. We report only observable patterns in ranking pages, authority scores, backlink profiles, and SERP layout.

---

## 3. SERP Evidence Summary

| Keyword | Evidence files | Method |
|---|---|---|
| `what is a hackathon` | `KW01_what_is_a_hackathon_serp.csv`, `KW01_google_serp_features(Featured_snippet).png`, `KW01_google_serp_features(PAA).png` | Ubersuggest SERP + Google Incognito |
| `how to prepare for a hackathon` | `KW02_how_to_prepare_serp.csv`, `KW02_google_serp_features(PAA).png` | Ubersuggest SERP + Google Incognito |
| `hackathon project ideas for students` | `KW03_project_ideas_serp.csv`, `KW03_google_serp_features(PAA).png` | Ubersuggest SERP + Google Incognito |
| `hackathons for college students in India` | `KW04_college_students_india_serp.csv`, `KW04_google_serp_features(PAA).png` | Ubersuggest SERP + Google Incognito |
| `hackathon problem statements` | `KW05_problem_statements_serp.csv` | Ubersuggest SERP + Google Incognito |

---

## 4. Detailed Analysis by Target Keyword

### Keyword 1: `what is a hackathon` (Vol: 1,600/mo, SD: 19)

1. **Dominant Page Types:**
   - **Observed:** 8 out of 10 organic results are informational blog guides (wecreateproblems.com, hypeinnovation.com, atlasschool.com, eventornado.com, medium.com, crafthub.events, ionos.co.uk), plus 1 community post (sap.com) and 1 LinkedIn article.
2. **Intent Analysis:**
   - **Observed:** Purely informational/definitional. Matches File 02 label (`Informational`).
3. **SERP Features & Snippet:**
   - **Observed:** Prominent AI Overview defining a hackathon ("an intensive, time-boxed event... typically lasting 24 to 72 hours"), video block (YouTube), and People Also Ask box ("What is the purpose of a hackathon?", "Is a hackathon just coding?", "Can beginners do hackathons?").
4. **Content Length & Structure:**
   - **Observed:** Word counts range from 950 to 2,100 words (average ~1,500 words). Recurring headings: Definition/Meaning, History of Hackathons, Types/Formats (Virtual vs In-Person), How it Works, Roles in a Team, Benefits for Students.
5. **Presence of Small/Niche Sites:**
   - **Observed:** Atlas School (DA 23, Backlinks: 1) ranks #3; CraftHub (DA 30, Backlinks: 0) ranks #6; WeCreateProblems (DA 37, Backlinks: 0) ranks #1 with 519 estimated visits.
   - **Interpretation:** High domain authority is not strictly required. A well-structured, focused guide on a new domain can realistically compete if it satisfies search intent clearly.
6. **PAA Insights:**
   - **Observed:** Questions: "What is the purpose of a hackathon?", "Is a hackathon just coding?", "Can beginners do hackathons?".
   - **Planned action:** Include dedicated H2 subsections: "Purpose of a Hackathon", "Is a Hackathon Just Coding? (Non-Coding Roles Explained)", and "Can Beginners Participate?".
7. **Opportunity & Risk for HackForge:**
   - **Opportunity:** High demand (1,600/mo), low difficulty (SD 19). HackForge can provide an accessible, beginner-friendly definition page targeting students.
   - **Risk:** AI Overviews push organic results down; answers must provide depth beyond simple definitions (e.g., downloadable beginner checklists).

---

### Keyword 2: `how to prepare for a hackathon` (Vol: 170/mo, SD: 30)

1. **Dominant Page Types:**
   - **Observed:** Mixed SERP: 5 blog guides (taikai.network, sirtbhopal.ac.in, garage48.org, medium.com, geeksforgeeks.org), 2 community forum threads (Reddit #1, Quora #5), 1 dedicated handbook site (hackathon.guide #7), 1 video (YouTube #8), 1 publication article (Forbes #10).
2. **Intent Analysis:**
   - **Observed:** Informational procedural ("how-to"). Matches File 02 label (`Informational`).
3. **SERP Features:**
   - **Observed:** AI Overview, Video carousel, People Also Ask ("Can you use Chatgpt in a hackathon?", "What skills are needed for a hackathon?", "Can beginners do hackathons?"), Related searches.
4. **Content Length & Structure:**
   - **Observed:** In-depth content wins. Word counts range from 1,100 to 4,500 words (hackathon.guide). Structures follow chronological frameworks: Pre-hackathon (teaming, ideation), During (timeboxing, pitching), Post-hackathon (follow-up).
5. **Presence of Small/Niche Sites:**
   - **Observed:** SIRT Bhopal (Indian engineering college blog, DA 34, Backlinks 0) ranks #3; Taikai Network (DA 42) ranks #2; Hackathon.guide (DA 34) ranks #7. Reddit's top position confirms searchers value candid, unvarnished advice.
6. **PAA Insights:**
   - **Observed:** "Can you use ChatGPT in a hackathon?" is a top emerging query.
   - **Planned action:** Add an H2 section: "Using AI & ChatGPT Responsibly in Hackathons: Rules, Pitfalls, and Best Practices".
7. **Opportunity & Risk for HackForge:**
   - **Opportunity:** Core intent match for HackForge's flagship article. High intent value despite SD 30.
   - **Risk:** Ranking above Reddit and GeeksforGeeks requires a genuinely superior, actionable checklist tailored to Indian college hackathons.

---

### Keyword 3: `hackathon project ideas for students` (Vol: 0/mo, SD: 16)

1. **Dominant Page Types:**
   - **Observed:** 4 blog listicles (medium.com, get.tech, engineersplanet.com, theinnovationmode.com), 3 community/social posts (LinkedIn #1, Reddit #7, OpenAI Community #2), 1 social reel (Instagram #4), 1 platform gallery (Devpost #8), 1 Q&A (Quora #9).
2. **Intent Analysis:**
   - **Observed:** Commercial investigation and informational ideation. Users want curated lists with difficulty ratings.
3. **SERP Features:**
   - **Observed:** AI Overview, Video block, Image pack, People Also Ask ("Which project is best for a hackathon?", "What are some good hackathon ideas for 2026?", "What are the best project ideas?"), Related searches.
4. **Content Length & Structure:**
   - **Observed:** Word counts range from 600 (social post) to 2,600+ words (curated lists). Categorization by domain (AI, Web3, FinTech, Healthcare, Social Impact) is universal.
5. **Presence of Small/Niche Sites:**
   - **Observed:** Engineers Planet (DA 17, Backlinks 0) ranks #6; Get.tech (DA 42) ranks #5; The Innovation Mode (DA 32) ranks #10.
   - **Interpretation:** The keyword has very low SEO Difficulty (SD 16), and niche sites with modest authority rank on page 1.
6. **PAA Insights:**
   - **Observed:** "Which project is best for a hackathon?" and "What are some good hackathon ideas for 2026?".
   - **Planned action:** Create thematic project categories with time scopes (e.g. 24-hour vs 48-hour MVPs).
7. **Opportunity & Risk for HackForge:**
   - **Opportunity:** Highly deliverable without claiming live events. HackForge can offer original, beginner-friendly project blueprints with architecture diagrams and difficulty badges.
   - **Risk:** Outdated project lists; must focus on modern 2026 tech stacks (LLM agents, RAG, Web3).

---

### Keyword 4: `hackathons for college students in India` (Vol: 0/mo, SD: 10)

1. **Dominant Page Types:**
   - **Observed:** 4 event/listing portals (openhackathons.org #2, #5, internshala.com #3, reskilll.com #4), 2 college portals (results.msajce-edu.in #1, knowafest.com), 2 informational blogs (blogs.reskilll.com #7, inspiritai.com #9), 1 document list (Scribd #8), 1 corporate page (Goldman Sachs #10).
2. **Intent Analysis:**
   - **Observed:** Commercial exploration / navigational directory search. Searchers want to know what hackathons exist in India and how to apply.
3. **SERP Features:**
   - **Observed:** AI Overview, People Also Ask ("What are the top 10 hackathons in India?", "Can I use ChatGPT in hackathon?"), Related searches.
4. **Content Length & Structure:**
   - **Observed:** Word counts range from 600 to 2,500 words. Directory listings dominate, but blog articles comparing top hackathons (e.g., InspiritAI, Reskilll blog) rank well.
5. **Presence of Small/Niche Sites:**
   - **Observed:** MSAJCE College portal (DA 26, Backlinks 2) ranks #1; GradPartners (DA 16, Backlinks 0) ranks #6; Reskilll (DA 21) ranks #4 and #7.
   - **Interpretation:** Geo-targeting for India is strong. Local relevance outweighs global domain authority.
6. **PAA Insights:**
   - **Observed:** "What are the top 10 hackathons in India?".
   - **Planned action:** Create an authoritative editorial guide: "Top National Hackathons in India for College Students (SIH, Flipkart GRiD, Devfolio Community Events) — Eligibility & Verification Guide".
7. **Opportunity & Risk for HackForge:**
   - **Opportunity:** Lowest SEO difficulty (SD 10). HackForge can position itself as the trusted evaluation resource.
   - **Risk:** HackForge cannot list live dates or host registrations. Content must focus strictly on verified evergreen recurring events and verification checklists.

---

### Keyword 5: `hackathon problem statements` (Vol: 2,900/mo, SD: 20)

1. **Dominant Page Types:**
   - **Observed:** 3 official portals/subdomains (sih.gov.in #1, #5, sih.dsce.in #9), 2 college PDFs/pages (driems.ac.in #2, newhorizonindia.edu #4), 1 document viewer (Scribd #3), 1 blog guide (eventornado.com #6), 1 video (YouTube #7), 1 dataset (Kaggle #8), 1 platform attachment (unstop.com #10).
2. **Intent Analysis:**
   - **Observed:** High informational demand with strong navigational interest toward Smart India Hackathon (SIH). Matches File 02 label (`Informational`).
3. **SERP Features:**
   - **Observed:** AI Overview, Video carousel, People Also Ask, Related searches.
4. **Content Length & Structure:**
   - **Observed:** Problem statements are listed by track (Smart Education, Healthcare, Agriculture, Cybersecurity, FinTech) with Problem Title, Description, and Tech Stack.
5. **Presence of Small/Niche Sites:**
   - **Observed:** College domains with low authority (DSCE DA 9, DRIEMS DA 30, New Horizon DA 32) rank simply because they host PDF mirrors or catalogs of problem statements.
   - **Interpretation:** Massive unmet demand for organized, searchable problem statements. Users download raw PDFs because clean, structured web content is lacking.
6. **PAA Insights:**
   - **Observed:** "How to analyze hackathon problem statements" and "Examples of problem statements".
   - **Planned action:** Create practice problem statements across 5 evergreen tracks, with an analysis framework ("How to decompose a problem statement into MVP requirements").
7. **Opportunity & Risk for HackForge:**
   - **Opportunity:** Huge monthly search volume (2,900/mo) at low difficulty (SD 20). High commercial CPC (₹293.23) indicates sponsor/advertiser interest.
   - **Risk:** Never scrape or copy official government/SIH statements directly. HackForge must provide original practice challenges and problem decomposition frameworks.

---

## 5. Summary Table

| Keyword | Dominant page types | Snippet / AI Overview? | PAA? | Word count range (approx) | Small sites present (DA < 40)? | Opportunity for HackForge | Status |
|---|---|---|---|---|---|---|---|
| `what is a hackathon` | Blog guides (8/10), community (2/10) | Yes (AI Overview definition) | Yes (3+ questions) | 950 – 2,100 | Yes (DA 23 #3, DA 30 #6, DA 37 #1) | Beginner guide targeting 1,600/mo volume | VERIFIED |
| `how to prepare for a hackathon` | Mixed: guides (5), forums (2), video (1), resource (1) | Yes (AI Overview) | Yes (3+ questions) | 1,100 – 4,500 | Yes (DA 34 #3, DA 34 #7) | Flagship preparation checklist + AI tool usage | VERIFIED |
| `hackathon project ideas for students` | Listicles (4), forums/social (3), platform gallery (1) | Yes (AI Overview) | Yes (3+ questions) | 600 – 2,600 | Yes (DA 17 #6, DA 32 #10) | Themed project blueprints with difficulty tags | VERIFIED |
| `hackathons for college students in India` | Directories (4), college portals (2), blogs (2) | Yes (AI Overview) | Yes (2+ questions) | 600 – 2,500 | Yes (DA 16 #6, DA 21 #4, DA 26 #1) | Guide to evaluating major national hackathons | VERIFIED |
| `hackathon problem statements` | Official portals (3), college PDFs (2), blog (1), Kaggle (1) | Yes (AI Overview) | Yes (3+ questions) | 500 – 3,500 (PDFs) | Yes (DA 9 #9, DA 30 #2, DA 32 #4) | Practice problem statements & decomposition hub | VERIFIED |

---

## 6. Completion Checklist

- [x] 5 target keywords × 10 organic results recorded (50 verified rows in `03_serp_analysis.csv`)
- [x] Screenshots saved in `evidence/serp/` and paths verified
- [x] Date (2026-10-13), location method (India `gl=in`, Ubersuggest `locId=2356`), and device recorded
- [x] Summary table and per-keyword interpretations written with Observed/Interpretation/Planned action tags
- [x] Rows set to VERIFIED with evidence; sources logged in `DATA_SOURCES_LOG.csv`
