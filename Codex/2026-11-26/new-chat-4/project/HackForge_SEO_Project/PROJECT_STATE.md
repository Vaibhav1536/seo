# PROJECT_STATE — HackForge (CSET489 Milestone I)

**Last updated:** 2026-10-13  
**Current phase:** **Milestone I Complete** (10/10 Handbook Items Fulfilled: Research, 13-Page Hierarchy, Azure VM LEMP Stack, Custom Domain `hackforge.site`, Cloudflare CDN & Full SSL Live). Ready for Milestone I Submission & Milestone II Kickoff.  
**Author / Course:** CSET489 SEO Mini-Project, Milestone I  

---

## 1. Virtual Machine & Domain Registry (Strict Separation of Records)

### A. Current Active Production Deployment (HackForge — Live)
- **Domain Name:** `hackforge.site` (and `www.hackforge.site`)
- **DNS & CDN Provider:** Cloudflare (Proxied, Full SSL, edge caching active)
- **Live Production URL:** `https://hackforge.site`
- **Live Admin URL:** `https://hackforge.site/wp-admin/` (WordPress 7.1.3, Twenty Twenty-Five theme, admin user `hackforge_admin`)
- **Origin Virtual Machine:** `vm-hackforge-web`
- **Resource Group:** `rg-hackforge-prod`
- **Subscription:** Azure for Students
- **Region / Location:** Central India (Pune) — `vnet-centralindia-2 / snet-centralindia-1`
- **Operating System:** Ubuntu Server 24.04 LTS, x64 Gen2
- **Instance Size:** `Standard_B2ats_v2` (2 vCPUs, 1 GiB RAM, AMD architecture)
- **Public Origin IP:** `40.80.88.77` (Static Standard SKU)
- **Private IP Address:** `172.16.0.4`
- **SSH Access:** `ssh -i ~/.ssh/id_ed25519_azure azureuser@40.80.88.77` (Ed25519 key authentication, non-root `azureuser`)
- **Web Server:** Nginx (Reverse Proxy & FastCGI handler)
- **Database Server:** MariaDB 10.11.14 (`hackforge_wp` database, user `hackforge_user`)
- **PHP Engine:** PHP-FPM
- **Webroot Directory:** `/var/www/hackforge`
- **Status:** **PRODUCTION LIVE ON HTTPS (`https://hackforge.site`)**

### B. Previous Deployment (Archived — Separate Record)
- **Virtual Machine Name:** `bennetthacks-web`
- **Resource Group:** `BennettHacks-RG`
- **Public IP Address:** `20.219.57.212`
- **Webroot Directory:** `/var/www/bennetthacks`
- **Database Name:** `bennetthacks_wp`
- **Status:** **ARCHIVED / HISTORICAL**  
- **Rule:** Do not delete, modify, or recreate either VM. Do not assume any database, file, DNS, or IP migration between `bennetthacks-web` and `vm-hackforge-web`. Keep all credentials, configurations, and records completely independent.

---

## 2. Project Status by Category

### Category 1: Verified (Confirmed by Evidence & Live Network Tests)
The following deliverables and milestones are verified with dated CSV exports, markdown analyses, screenshot files, and live HTTP/DNS queries:

1. **Milestone I Research & Planning (Phases 1–6 Complete):**
   - **Niche & Problem Statement (`01_niche_problem_analysis.md`):** Problem statement, personas, 129-word data-backed justification citing real India search metrics, and evidence rows E1–E7 verified.
   - **Keyword Research (`02_keyword_research.csv`, `02_longtail_semantic_terms.csv`, `02_keyword_research_notes.md`):** 15 candidate keywords and 8 long-tail/semantic terms verified via Ubersuggest Bulk Analysis (India database). Real Volume, SD, PD, and CPC recorded.
   - **SERP Analysis (`03_serp_analysis.csv`, `03_serp_analysis.md`):** 50 organic ranking results across 5 target keywords documented with Ubersuggest metrics, PAA questions, intent analysis, and ranking feature observations.
   - **Competitor Analysis (`04_competitor_analysis.csv`, `04_competitor_analysis.md`):** Full organic analysis of 2 direct competitors: Devfolio (`devfolio.co` — DA 47) and Unstop (`unstop.com` — DA 42) using traffic, top pages, keywords, and backlink exports. Content gaps clearly identified.
   - **Site Architecture (`05_keyword_page_mapping.csv`, `05_site_architecture.md`):** 13-page site architecture validated. 0 duplicate primary keywords; zero cannibalization risk; logical parent/child hierarchy.
   - **SEO Strategy & Roadmap (`06_seo_roadmap.md`):** Action plan structured into Milestones I & II with priority ratings (P1–P3) and handbook mapping.

2. **Infrastructure & Deployment Evidence (Handbook Item 8 — Path A Complete):**
   - **Azure VM Provisioned:** Verified via `evidence/deployment/01_azure_vm_overview.png` (shows `vm-hackforge-web`, Central India, `Standard_B2ats_v2`, IP `40.80.88.77`).
   - **SSH Key Authentication:** Verified via `evidence/deployment/03_ssh_terminal_login.png` (shows Ubuntu 24.04 welcome prompt `azureuser@vm-hackforge-web:~$`).
   - **Nginx & MariaDB Services Active:** Verified via `evidence/deployment/04_lemp_services_active.png` (`nginx.service` active/running; `mariadb.service` 10.11.14 active/running).
   - **Nginx Configuration Syntax OK:** Verified via `evidence/deployment/05_nginx_test_ok.png` (`sudo nginx -t` syntax is ok, test is successful).
   - **13-Page Site Hierarchy & Pretty Permalinks:** Verified via terminal output screenshot `evidence/deployment/08_wordpress_pages_skeleton.png` and live REST API. All 13 pages are published with exact slugs and parent-child nesting per `05_site_architecture.md`.

3. **Domain, DNS & Cloudflare Configuration (Handbook Item 7 — Path B Complete):**
   - **Domain Purchased & Active:** `hackforge.site` registered and configured.
   - **Cloudflare CDN & Nameservers:** Cloudflare actively proxying (`104.21.52.218`, `172.67.204.91`).
   - **Live HTTPS Verification:** `https://hackforge.site` returns **HTTP 200 OK** with valid SSL certificate (`Server: cloudflare`).
   - **Canonical Subdomain 301 Redirect:** `https://www.hackforge.site` returns **HTTP 301 Moved Permanently** redirecting to `https://hackforge.site/`.
   - **All 13 Pages Live on HTTPS:**
     1. `https://hackforge.site/` (Home, ID 8 — Static Front Page)
     2. `https://hackforge.site/about/` (About HackForge, ID 9)
     3. `https://hackforge.site/hackathons/` (Discover Hackathons, ID 10)
     4. `https://hackforge.site/challenges/` (Challenges & Problem Statements, ID 11)
     5. `https://hackforge.site/project-ideas/` (Project Ideas Hub, ID 12)
     6. `https://hackforge.site/project-ideas/ai/` (AI Project Ideas, ID 13 — child of ID 12)
     7. `https://hackforge.site/guides/` (Student Guides Hub, ID 14)
     8. `https://hackforge.site/guides/what-is-a-hackathon/` (What is a Hackathon, ID 15 — child of ID 14)
     9. `https://hackforge.site/guides/how-to-prepare-for-a-hackathon/` (How to Prepare, ID 16 — child of ID 14)
     10. `https://hackforge.site/guides/find-a-hackathon-team/` (Find a Hackathon Team, ID 17 — child of ID 14)
     11. `https://hackforge.site/faq/` (FAQ, ID 18)
     12. `https://hackforge.site/disclaimer/` (Student Prototype Disclaimer, ID 19)
     13. `https://hackforge.site/privacy-policy-2/` (Privacy Policy, ID 20)

4. **Milestone I Comprehensive Technical Report Generated:**
   - Synthesizes all 10 handbook items with full evidence, rubrics, 129-word justification, keyword matrices, competitor audit, architecture, and live deployment verification.
   - Markdown Source: [`CSET489_Milestone_I_Report_HackForge.md`](file:///c:/Users/hp/OneDrive/Desktop/HackForge_SEO_Project/CSET489_Milestone_I_Report_HackForge.md)
   - Formatted Submission Document: [`CSET489_SEO_Assignment_Milestone_I_HackForge.docx`](file:///c:/Users/hp/OneDrive/Desktop/HackForge_SEO_Project/CSET489_SEO_Assignment_Milestone_I_HackForge.docx)

---

### Category 2: Reported Complete (Executed; Awaiting Verification Artifact)
1. **Azure NSG Inbound Security Rules:** Port 22 restricted to student IP, Ports 80 and 443 open (`evidence/deployment/02_azure_nsg_rules.png` deferred).
2. **Local Firewall (UFW) Status:** Local rule check (`sudo ufw status verbose` deferred).
3. **2 GB Linux Swap File:** Swap check (`free -h` deferred).
4. **Database Provisioning Log:** Command log (`evidence/deployment/06_db_setup_log.txt` deferred).

---

### Category 3: Pending (Submission & Milestone II)
1. **Personalization of Final Report:**
   - Add student roll number and name to `CSET489_SEO_Assignment_Milestone_I_HackForge.docx` (and export to PDF).
2. **Milestone II Preparation (Handbook Items for Week 8–14):**
   - Install and configure SEO Plugin (Rank Math or Yoast).
   - Set up Google Search Console & Google Analytics 4.
   - Write in-depth content for `/guides/how-to-prepare-for-a-hackathon/`.
   - Implement Schema markup (JSON-LD: Organization, Article, WebSite).
   - Perform Screaming Frog crawl audit.

---

### Category 4: Blocked
1. **Search Engine Public Indexing:** Intentionally Blocked / Discouraged in WordPress settings (`Search engines discouraged` active) until full content launch in Milestone II to prevent Google from indexing placeholder pages.

---

## 3. Decisions Confirmed
- Domain Name: **`hackforge.site`**
- Project name: **HackForge**. Audience: college/university students in India.
- HackForge is an educational prototype; strictly no fake events, registrations, partners, prizes, or live dates.
- Primary Targets Verified: `what is a hackathon` (SD 19), `hackathon problem statements` (SD 20), `AI project ideas for hackathon` (SD 19), `hackathon project ideas for students` (SD 16), `hackathons for college students in India` (SD 10).
