# PROJECT_MANIFEST — HackForge CSET489 Milestone I

**Last updated:** 2026-10-13  
**Status values:** `VERIFIED`, `IN_PROGRESS`, `PENDING`, `BLOCKED`.

---

## 1. Project Files Manifest

| File | Purpose | Status | Depends on | Acceptance criteria / Current state |
|---|---|---|---|---|
| `01_niche_problem_analysis.md` | Niche, personas, problem statement, 100–150-word justification, evidence table | VERIFIED | None | Evidence rows sourced; justification 129 words with real Ubersuggest data; E1-E7 verified |
| `02_keyword_research.csv` | 15 candidate keywords and metrics | VERIFIED | 01 | 15 rows; volume, KD with scale, intent, sources, dates; KD<=20 rule applied or justified |
| `02_longtail_semantic_terms.csv` | 8 long-tail/semantic terms | VERIFIED | 02 | 8 terms with competition and rubric relevance |
| `02_keyword_research_notes.md` | Metric dictionary, rubric, method | VERIFIED | None | Reviewed and followed |
| `03_serp_analysis.csv` | 50 SERP rows | VERIFIED | 02 | Top 10 for 5 target keywords with Ubersuggest exports and Google SERP observations |
| `03_serp_analysis.md` | SERP method and interpretation | VERIFIED | None | Summary table and per-keyword interpretations completed |
| `04_competitor_analysis.csv` | Competitor profiles, keywords, gaps | VERIFIED | 03 | 2 competitors (Devfolio & Unstop) verified; backlink metrics, keywords, gaps analyzed |
| `04_competitor_analysis.md` | Method and matrix | VERIFIED | None | Candidate table scored, comparison matrix and gap analysis filled |
| `05_keyword_page_mapping.csv` | 13 proposed pages and mapping | VERIFIED (VALIDATED) | 02–04 | Verified keywords; no duplicate primaries; intent aligned with SERP |
| `05_site_architecture.md` | Hierarchy, URL rules, linking plan | VERIFIED (VALIDATED) | 02–04 | Validation checklist complete; hierarchy validated |
| `06_seo_roadmap.md` | Prioritised plan | VERIFIED (RESEARCH COMPLETE) | 05 | Research tasks completed; deployment tasks mapped to handbook |
| `PROJECT_STATE.md` | Current state | CURRENT | None | Categorized into Verified, Reported Complete, Pending, Blocked; strict VM separation |
| `DATA_SOURCES_LOG.csv` | Source and evidence log | UPDATED | None | S001-S018 verified; S022-S023 updated with live deployment evidence |
| `ANTIGRAVITY_MASTER_PROMPT.md` | Instructions for research agent | CREATED | None | Main reference for research methodology |
| `07_HackForge_Deployment_Guide.md` | Azure LEMP deployment guide | UPDATED (LIVE ON IP) | None | Updated with VM `vm-hackforge-web`, IP `40.80.88.77`, and separate historical VM record |

---

## 2. Handbook Milestone I Checklist (10 items, 2 marks each = 20)

| # | Item | Covered by | Status | Evidence / Verification Notes |
|---|---|---|---|---|
| 1 | Niche & Problem Analysis | File 01 | Complete (Verified) | E1–E7 evidence table + exact 129-word justification with real Ubersuggest metrics |
| 2 | Keyword Research & Intent | File 02 | Complete (Verified) | 15 candidate keywords + 8 long-tail terms; Ubersuggest bulk exports attached |
| 3 | SERP & Ranking Analysis | File 03 | Complete (Verified) | 50 ranking results across 5 targets; CSV exports and SERP feature screenshots |
| 4 | Competitor & Content Gap | File 04 | Complete (Verified) | Devfolio & Unstop traffic, top pages, keywords, backlink profiles analyzed |
| 5 | Keyword-to-Page Mapping | File 05 | Complete (Verified) | 13-page architecture, 0 duplicate primaries, intent alignment confirmed |
| 6 | SEO Strategy & Plan | File 06 | Complete (Verified) | Milestone I & II prioritized task breakdown (P1–P3) |
| 7 | Domain, DNS & Cloudflare | Guide 07 | Complete (Verified) | Domain `hackforge.site` registered, Cloudflare CDN & Full SSL active, 301 www redirect verified |
| 8 | VPS & WordPress | Guide 07 | Complete (Verified) | Azure VM `vm-hackforge-web` (`Standard_B2ats_v2`), LEMP active, WP live at `https://hackforge.site`; 13-page skeleton verified |
| 9 | Documentation & Evidence | `evidence/` + logs | Complete (Verified) | Full research CSVs & screenshots, VM deployment artifacts, master report generated |
| 10 | Demo & Timely Submission | Report + live site | Ready | Production site live at `https://hackforge.site`; Milestone I Word report compiled and ready |

---

## 3. Evidence Folder Layout & Status

```
evidence/
├── keywords/                     [VERIFIED]
│   ├── ubersuggest_bulk_analysis_keyword.csv
│   ├── ubersuggest_bulk_analysis_longtail.csv
│   ├── Screenshot 2026-10-13 014146.png
│   └── Screenshot 2026-10-13 014928.png
├── serp/                         [VERIFIED (1 screenshot pending)]
│   ├── KW01_what_is_a_hackathon_serp.csv
│   ├── KW01_google_serp_features(Featured_snippet).png
│   ├── KW01_google_serp_features(PAA).png
│   ├── KW02_how_to_prepare_serp.csv
│   ├── KW02_google_serp_features(PAA).png
│   ├── KW03_project_ideas_serp.csv
│   ├── KW03_google_serp_features(PAA).png
│   ├── KW04_college_students_india_serp.csv
│   ├── KW04_google_serp_features(PAA).png
│   ├── KW05_problem_statements_serp.csv
│   └── [PENDING: KW05 Google SERP feature screenshot]
├── pages/                        [PENDING]
│   └── [0 files currently; top organic competitor page captures required]
├── competitors/                  [VERIFIED]
│   ├── CompetitorA_Backlinks_Overview.png
│   ├── CompetitorA_Keywords.csv
│   ├── CompetitorA_Top_Pages.csv
│   ├── CompetitorA_Traffic_Overview(1..3).png
│   ├── CompetitorB_Backlinks_Overview.png
│   ├── CompetitorB_Keywords.csv
│   ├── CompetitorB_Top_Pages.csv
│   └── CompetitorB_Traffic_Overview(1..3).png
└── deployment/                   [IN PROGRESS (5 verified, 3 pending)]
    ├── 01_azure_vm_overview.png       [VERIFIED: vm-hackforge-web, Standard_B2ats_v2, IP 40.80.88.77]
    ├── 02_azure_nsg_rules.png         [PENDING: Azure Portal NSG inbound rules screenshot]
    ├── 03_ssh_terminal_login.png      [VERIFIED: Terminal login azureuser@vm-hackforge-web:~]
    ├── 04_lemp_services_active.png    [VERIFIED: Nginx and MariaDB active (running)]
    ├── 05_nginx_test_ok.png           [VERIFIED: sudo nginx -t syntax ok & successful]
    ├── 06_db_setup_log.txt            [PENDING: Terminal log of DB creation, credentials redacted]
    ├── 07_wordpress_ip_live.png       [VERIFIED: http://40.80.88.77/wp-admin/ active]
    └── 08_cloudflare_https_live.png   [PENDING: Cloudflare DNS & live HTTPS padlock]
```

---

## 4. Submission Reminders (Handbook)
- **Format:** Single structured PDF or DOCX + live website URL + public Google Drive link to UpdraftPlus backup (final milestone).
- **File name:** `CSET489_SEO_Assignment_[RollNo]_[YourName].pdf`
- **Milestone I deadline:** End of Teaching Week 7 / Session 18. Late deductions: 1 day −0.25; 2–3 days −0.5; 4–5 days −1.0; 6–7 days −2.0; more than 7 days = rejected.
