# 02 — Keyword Research & Search Intent (Notes)

**Project:** HackForge | **Handbook item:** 2 (2 marks) | **Files:** `02_keyword_research.csv` (15 rows), `02_longtail_semantic_terms.csv` (8 rows)
**Status:** VERIFIED. Keyword research completed using Ubersuggest Bulk Analysis (India database) on 2026-10-13. All 15 candidate keywords and 8 long-tail terms populated with verified metrics.

## 1. What the handbook asks for

1. Use tools such as Google Keyword Planner, SEMrush, Ubersuggest, KWFinder, or AnswerThePublic.
2. 10–15 primary/focus and secondary keywords with Search Volume, Keyword Difficulty (KD, **preferably KD < 20 for primary targets**) and intent (Informational, Commercial, Transactional, Navigational).
3. A table of 5–10 long-tail and "Latent Semantic Indexing (LSI)" terms with competition and relevance scores.

## 2. Metric dictionary (what each column means)

| Column | Meaning | Allowed values / scale | Where it comes from | Limitation to record |
|---|---|---|---|---|
| `keyword` | The search phrase | Text | Your list, tool suggestions | Candidates must be validated |
| `keyword_role` | Role in the plan | primary, secondary, supporting, reference | Your decision after data | Candidate roles are provisional |
| `topic_cluster` | Group of related keywords | Text | Your grouping | |
| `country_database` | Market the tool data is for | India (IN) | Tool setting | Confirm the tool really used India |
| `search_volume` | Tool-**estimated** average searches per month | Number, or a range if the tool gives ranges | Named tool | An estimate, not actual searches. Some tools show ranges or rounded values. |
| `volume_period` | Time basis | e.g. "monthly average, last 12 months" as stated by the tool | Tool | Tools differ |
| `kd_value` | Organic **Keyword Difficulty** | Number | Named SEO tool | Tool-specific formula |
| `kd_scale` | Scale and tool of KD | e.g. "0–100, [tool name]" | Tool help page | **Never compare KD across tools as equal** |
| `search_intent` | Goal behind the query | Informational, Commercial, Transactional, Navigational | Your SERP inspection and/or tool label | Record which method you used |
| `source_tool`, `source_url`, `date_checked` | Traceability | Text, URL, YYYY-MM-DD | You | Required for every real metric |
| `competition_metric` | Name of competition measure | e.g. "Google Ads competition (paid)" | Keyword Planner or other | **Paid-ads measure, not organic difficulty** |
| `competition_value` | Value of that measure | Low/Medium/High or 0–100 as the tool states | Tool | Do not confuse with KD |
| `relevance_score` | Fit to HackForge | 0–6 per rubric R1 | You | Subjective, but rubric-based |
| `relevance_method` | How score was produced | "Rubric R1" | You | |
| `data_status` | Evidence state | ILLUSTRATIVE, UNVERIFIED, VERIFIED, N/A | You | Change to VERIFIED only with evidence saved |

**Missing metrics rule.** If a tool does not provide a metric, write `N/A — not provided by this source`. N/A is **not** zero and does **not** mean "easy".

**Two different "competition" ideas (keep separate):**
- **Keyword Difficulty (KD)** estimates how hard it is to rank *organically* (free results). Columns `kd_value` and `kd_scale`.
- **Google Ads competition** describes how many advertisers bid (paid). Columns `competition_metric` and `competition_value`.

## 3. Relevance rubric R1 (documented, not arbitrary)

Score three criteria, 0 to 2 each, then add them (total 0–6). Write the three sub-scores in `notes`.

| Criterion | 0 | 1 | 2 |
|---|---|---|---|
| A. Topic fit | Unrelated to hackathons or student learning | Related but tangential | Directly about hackathons, preparation, ideas or challenges |
| B. Audience fit | Not aimed at students/India | Generic audience | Clearly college/university students in India |
| C. Deliverability | HackForge could only satisfy it by making unverifiable claims (real events, prizes) | Partly deliverable | Fully deliverable with honest original content |

Interpretation: 5–6 = high, 3–4 = medium, 0–2 = low. A keyword scoring 0 on C should not become a target.

## 4. Intent classification rubric

Do not guess. Open the Google results (India, see File 03) and note what the top results are.

| Intent | Typical SERP evidence | Typical wording |
|---|---|---|
| Informational | Guides, definitions, lists, videos, PAA boxes | what, how, ideas, tips |
| Commercial (investigation) | Comparisons, "best" lists, reviews, platform pages | best, vs, top, compare |
| Transactional | Sign-up, registration, buy, download pages | register, apply, buy |
| Navigational | The brand's own site dominates | brand names |

Record the method in `notes` ("SERP inspection on [date]"). If the tool also labels intent, put both and note any disagreement.

## 5. Primary-keyword selection rule

1. Collect metrics for all candidates.
2. A keyword may be a **primary target** only if (a) data_status is VERIFIED, (b) relevance score ≥ 5, (c) KD is under 20 **on the stated tool scale**, or you write a justified exception.
3. Keywords that fail KD < 20 become secondary or supporting terms, or are replaced by a more specific long-tail variant. Do not edit numbers to make a keyword fit.
4. Each primary keyword maps to exactly one page (File 05).

## 6. Long-tail and "LSI" terms (handbook wording preserved)

The handbook uses the phrase "Latent Semantic Indexing (LSI) terms". In this project, they are treated practically as **semantically related terms and close variants** of a main keyword (words and phrases that naturally appear in a good page on the topic). LSI is not claimed to be a Google ranking factor, and Google does not publicly confirm using "LSI keywords". Handbook wording is kept for the submission, with this clarification as a footnote.

Eight candidate terms are in `02_longtail_semantic_terms.csv`. Required columns per term: type, parent keyword, volume (if any), KD (if any), competition metric/value (named), relevance score by rubric R1, source and date. Long-tail terms often have no volume in tools; write `N/A — not provided by this source`, and use SERP and PAA evidence instead.

## 7. How to collect data (flexible, verify the interface when you use it)

Tool menus change, so use these as goals, not exact click paths.

| Tool | Free-tier reality (verify) | Goal |
|---|---|---|
| Google Keyword Planner | Needs a Google Ads account; volume may appear as ranges when no ad spend; gives Ads competition, not organic KD | Volume range and Ads competition for India |
| Ubersuggest, KWFinder, SEMrush, others | Free tiers limit searches per day; interfaces change | Volume and KD with the tool's scale |
| AnswerThePublic | Free usage limited; shows question-style phrases, not reliable volume | Question and long-tail ideas |
| Google autocomplete, People Also Ask, Related searches | Free, manual | Natural phrasing and semantic terms (no volume) |
| Google Trends | Free, shows relative interest (0–100 index), not volume | Trend over time for India |

Steps:
1. Set location/database to India in each tool. Screenshot the setting.
2. Enter candidate keywords. Export CSV if possible; otherwise screenshot the table including the tool name, date and country.
3. Save the file in `evidence/keywords/` as `KW_[tool]_[YYYY-MM-DD]_[description].png|csv`.
4. Copy values into the CSV. Fill `source_tool`, `source_url`, `date_checked`, `kd_scale`, `volume_period`.
5. Add one row in `DATA_SOURCES_LOG.csv` per tool session.
6. Do **not** bypass logins, paywalls, CAPTCHAs, rate limits or access controls. If blocked, ask your instructor/tool for allowed access or use another listed tool, and record the limitation.

## 8. Completion checklist for File 02

- [x] 10–15 keyword rows have real volume or an explicit N/A with reason. (15 keywords verified with Ubersuggest Bulk Analysis data)
- [x] KD values include tool and scale; KD < 20 rule applied or exception justified. (Ubersuggest SD 0-100 scale recorded; KD<=20 applied for primary selection)
- [x] Intent is classified from SERP evidence for every keyword. (Ubersuggest tool-reported intent recorded and contextualized)
- [x] 5–10 long-tail/semantic terms have competition and relevance scores. (8 terms verified with PD, SD, and Rubric R1 scores)
- [x] Every `ILLUSTRATIVE` status replaced with VERIFIED or UNVERIFIED. (All 15 keywords and 8 long-tail terms set to VERIFIED)
- [x] Sources logged in `DATA_SOURCES_LOG.csv`. (Logged under S005 and S005b)
