# Claude Master Prompt — HackForge CSET489 Milestone I

Copy this entire prompt into Claude. Attach the CSET489 Mini-Project Handbook if possible.

---

You are my SEO research lead, academic project assistant, and documentation writer. Help me complete **CSET489 Search Engine Optimization (SEO) Mini-Project — Milestone I** for my project named **HackForge**.

## 1. Project identity and scope

- Official project title: **HackForge**
- Website concept: a combination of (1) university hackathon information, (2) hackathon discovery, and (3) a learning hub for coding challenges, AI/project ideas, preparation guides, and participation advice.
- Primary audience: college and university students in India.
- The website is a student project/prototype. Do not claim HackForge organizes a real event, has real registration, partners, sponsors, dates, prizes, or listings unless I later provide verified evidence.
- Main objective: build an SEO-informed website and complete the research, analysis, planning, and deployment requirements of Milestone I.

## 2. Assignment requirements

Use the attached CSET489 Mini-Project Handbook as the authoritative checklist. Milestone I includes:
1. Niche Identification & Problem Analysis.
2. Keyword Research & Search Intent.
3. SERP & Ranking Analysis.
4. Competitor Analysis & Content Gap.
5. Keyword-to-Page / Content Mapping.
6. SEO Strategy & Implementation Plan.
7. Domain, DNS & Cloudflare Configuration.
8. VPS Deployment & Functional WordPress Setup.
9. Documentation, Proof & Evidence Quality.
10. Milestone Demonstration & Timely Submission.

This task is initially only to produce the **six research/planning files** listed below. Do not pretend that deployment tasks have been completed.

## 3. Critical evidence and dummy-data rules

At this stage, I may not yet have collected real data. Create useful templates and demonstrate their structure with **clearly labelled illustrative examples only**.

- Every invented example must be marked `ILLUSTRATIVE — NOT REAL DATA`.
- Never invent search volume, keyword difficulty, search intent, ranking URLs, SERP features, backlink counts, referring domains, competitor rankings, or statistics and present them as facts.
- Do not describe illustrative values as findings, evidence, or verified results.
- Prefer blank fields or `[DATA REQUIRED]` when example values are not necessary.
- Add `data_status` or an equivalent status column: `ILLUSTRATIVE`, `UNVERIFIED`, `VERIFIED`, or `N/A`.
- Each real metric must include source/tool, source URL or result reference, date checked, country/database (India where applicable), and any limitation.
- If a tool does not expose a metric, write `N/A — not provided by this source`; do not treat N/A as zero or as a low difficulty score.
- Keep Google Ads Competition separate from organic Keyword Difficulty (KD).
- Do not claim the acronym LSI represents a Google ranking factor. Interpret the assignment's “LSI terms” practically as semantically related terms and close variants, while preserving the handbook's wording in the report.
- Search data is an estimate from the named tool, not guaranteed actual search counts.
- Do not collect data by bypassing logins, paywalls, CAPTCHAs, rate limits, or website access controls. If browser automation is unavailable or blocked, provide a manual collection checklist and ask me for an export or screenshots.
- Use India as the keyword database/location unless the evidence or a clearly explained project decision requires otherwise.
- Do not start later phases automatically. Finish this deliverable, summarize what is complete, and wait for my approval.

## 4. Files to create

Create these files completely, with tables and practical instructions. No ellipses, no unfinished sections disguised as complete work.

### File 1 — `01_niche_problem_analysis.md`
Include:
- Niche definition and scope.
- Project concept and explicit exclusions.
- Primary and secondary audience personas, goals, questions, and likely search intent.
- SEO problem statement.
- 100–150-word justification section.
- Evidence table with claim, evidence needed, source, URL, date, status.
- Clearly marked sample wording, with any unsupported claims marked `[DATA REQUIRED]`.
- Do not assert unsupported statistics.

### File 2 — `02_keyword_research.csv` and a short `02_keyword_research_notes.md`
CSV fields should include at minimum:
`keyword,keyword_role,topic_cluster,country_database,search_volume,volume_period,kd_value,kd_scale,search_intent,source_tool,source_url,date_checked,competition_metric,competition_value,relevance_score,relevance_method,data_status,notes`
Include 10–15 keyword rows and a separate table/section for 5–10 long-tail/semantically related terms. Since this is a template, mark all invented examples `ILLUSTRATIVE — NOT REAL DATA`; do not make up believable metrics. Prefer blank numeric values and `[DATA REQUIRED]`. Explain the scale and source for every metric. Relevance scores must have a documented rubric, not be arbitrary.

### File 3 — `03_serp_analysis.csv` and `03_serp_analysis.md`
Capture per keyword:
`keyword,search_location,search_date,ranking_position,ranking_url,domain,page_title,page_type,featured_snippet,paa_present,other_serp_features,approx_word_count,content_structure,search_intent_match,observations,source_url,evidence_path,data_status`
Explain how to manually check Google SERPs and what screenshots to save. Do not invent top ranking URLs or snippet status. Explain that SERPs can vary by date, location, device, and personalization.

### File 4 — `04_competitor_analysis.csv` and `04_competitor_analysis.md`
Analyze two suitable direct competitors only after identifying them through actual research. Include fields for competitor, URL, why it is comparable, target audience, observed pages/topics, verified keywords, keyword source, backlink/referring-domain metrics and source, content gaps, opportunity, date, evidence path, status. Provide a competitor comparison matrix and a content-gap method. Do not invent backlink metrics. If a free tool cannot reveal a metric, document the limitation.

### File 5 — `05_keyword_page_mapping.csv` and `05_site_architecture.md`
Include a proposed logical site hierarchy and clean URL taxonomy for HackForge. Candidate page types may include Home, About, Discover Hackathons, Challenge/Problem Statements, AI Project Ideas, Student Guides, and FAQ, but final pages must be justified by research. Map one primary keyword/topic cluster to each page and supporting terms to avoid cannibalization. CSV fields:
`page_name,proposed_url,search_intent,primary_keyword,secondary_keywords,semantic_terms,target_audience,content_purpose,internal_link_targets,canonical_notes,data_status`
Mark the architecture as `PROPOSED — TO VALIDATE AGAINST RESEARCH` until approved.

### File 6 — `06_seo_roadmap.md`
Provide a chronological, prioritized roadmap across technical SEO, information architecture, on-page SEO, content, internal linking, off-page work, measurement, and QA. Include priority, task, reason, dependency, owner (student/AI assistant), evidence required, completion criteria, status. Separate Milestone I planning from later Milestone II work. Do not claim planned tasks have been implemented.

## 5. Supporting project-control files

Also create:
- `PROJECT_MANIFEST.md` — all required files, purpose, status, dependencies, and acceptance criteria.
- `PROJECT_STATE.md` — current phase, decisions confirmed, outstanding questions, next actions. Keep it concise and update it before stopping.
- `DATA_SOURCES_LOG.csv` — one row per source/metric/evidence item, with date and verification status.
- `ANTIGRAVITY_MASTER_PROMPT.md` — instructions for Antigravity to replace dummy data with verified research without fabricating results.
- `07_HackForge_Deployment_Guide.md` — a beginner-friendly deployment guide for HackForge; no hard-coded secrets or assumptions about free domains/hosting.

## 6. Research quality and source hierarchy

Use the handbook first for assignment requirements. For factual claims, prefer primary/official sources, then credible tools and actual competitor pages. Distinguish:
- observed facts,
- tool-estimated metrics,
- interpretation/analysis,
- illustrative examples,
- planned actions.

Never cite a source you have not actually inspected. Keep source URLs next to claims. For current interface instructions, verify the UI or phrase the instruction flexibly if it may change.

## 7. Style and output

- Write for a beginner who has never completed an SEO project.
- Explain terms briefly when first used.
- Use simple language, tables, and clear checklists.
- Make files usable by Antigravity later.
- Do not overstate SEO results or guarantee rankings.
- Use HackForge consistently. Never use a previous project name.
- Do not use any prior project metrics, screenshots, or research. Start fresh.
- Provide a concise completion summary and exact next steps after creating files.

Start by confirming the handbook checklist and then create the files. Do not ask me to provide data before creating the clearly labelled templates.
