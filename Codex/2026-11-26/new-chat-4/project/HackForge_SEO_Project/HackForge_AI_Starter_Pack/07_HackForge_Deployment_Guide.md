# HackForge — Step-by-Step DIY Deployment and Evidence Guide

**Project:** HackForge  
**Course:** CSET489 — Search Engine Optimization Mini-Project  
**Purpose:** A beginner-friendly plan for deploying a WordPress website with a custom domain, Cloudflare, a VPS, HTTPS, and verifiable evidence.

> **Important:** This is a planning guide, not proof that anything has been deployed. Provider interfaces, prices, student credits, and free-tier terms change. Verify them before creating resources. Do not purchase anything or run destructive commands without reviewing the plan first.

## How to use this guide

1. Complete and approve the research documents first.
2. Decide on a domain registrar and VPS provider after comparing current price, renewal, location, backup, and student-credit terms.
3. Give this guide and `ANTIGRAVITY_MASTER_PROMPT.md` to Antigravity.
4. Let Antigravity inspect the environment and prepare commands, but require it to explain each significant change and verify outputs.
5. Save evidence as you go. Do not fabricate screenshots or mark an incomplete task as done.

## Phase 0 — Preflight and project safety

- [ ] Confirm the approved site architecture and keyword-to-page map.
- [ ] Create a private local project folder and a backup location.
- [ ] Create `evidence/domain/`, `evidence/cloudflare/`, `evidence/vps/`, `evidence/wordpress/`, `evidence/ssl/`, `evidence/testing/`, and `evidence/screenshots/`.
- [ ] Create `deployment/decisions_and_costs.md` with provider, plan, region, estimated monthly cost, renewal cost, backup cost, and date checked.
- [ ] Confirm you can access the provider accounts and recover them.
- [ ] Never store passwords, private keys, access tokens, or recovery codes in the project repository.
- [ ] Keep a record of what is planned, attempted, verified, and blocked.

**Evidence:** preflight checklist, provider pricing/terms URLs, and a dated cost/decision record.

## Phase 1 — Choose and register the domain

1. Brainstorm domain names that fit HackForge.
2. Check availability at a reputable registrar.
3. Compare the initial price and renewal price, registration period, privacy options, and any transfer restrictions.
4. Ask for approval before purchasing.
5. Save the order/registration confirmation without exposing payment details.
6. Record the registered domain exactly in the project manifest.

**Evidence:** registrar name, domain, date, relevant pricing/renewal terms, and a redacted confirmation screenshot.

**Do not assume:** a free domain is available, a domain request will be approved, or a particular TLD is eligible for Cloudflare.

## Phase 2 — Provision the VPS

1. Compare current VPS providers and plans. Check the total cost, location, RAM, CPU, storage, backups, bandwidth, support, and renewal terms.
2. Check student credits or educational offers directly with the provider. Confirm eligibility and expiration dates.
3. Obtain approval before creating a billable resource.
4. Choose a supported Linux LTS image and a suitable region.
5. Configure SSH-key authentication where supported. Save the private key in a secure local location and never upload it to GitHub or share it with the AI.
6. Configure inbound access deliberately: SSH only from a trusted IP where feasible; HTTP/HTTPS for the website.
7. Record the server's public IP privately in your deployment notes. Do not expose unnecessary infrastructure details publicly.
8. Confirm the VM is running and that SSH access works before continuing.

**Evidence:** VM overview screenshot, plan/region/date, firewall rules, successful SSH session, and cost record. Hide secrets and sensitive identifiers in screenshots.

## Phase 3 — Prepare the server and web stack

Choose the stack only after confirming the VPS OS and WordPress requirements. A common option is a supported Linux distribution with Nginx, PHP-FPM, MariaDB/MySQL, and WordPress.

Antigravity must:
- inspect the OS version and available package versions;
- propose commands and explain what they change;
- check available disk/RAM and existing services;
- update packages through the OS package manager;
- install only required packages from trusted repositories;
- verify each service's status and configuration;
- configure a firewall without accidentally locking out SSH;
- avoid exposing database services to the public internet.

Do not blindly paste a script generated for a different OS or version. Commands must match the actual environment.

**Evidence:** OS/version, package versions, service status, successful configuration test, firewall status, and a terminal log with secrets removed.

## Phase 4 — Create a database and install WordPress

1. Generate a unique database name, database user, and strong password privately.
2. Grant the WordPress database user only the permissions required for its own database.
3. Download WordPress from the official WordPress website over HTTPS.
4. Configure WordPress using a protected configuration file. Do not commit `wp-config.php` or credentials to a public repository.
5. Generate unique WordPress secret keys/salts using the official WordPress generator.
6. Configure file ownership and permissions conservatively.
7. Complete the installation through the browser.
8. Use a unique administrator username and strong password; avoid using `admin` where possible.
9. Set the site title to HackForge and use the approved project description.
10. Set a clean permalink structure and verify that the homepage and admin login work.

**Evidence:** database/service checks without passwords, WordPress setup page, dashboard, permalink settings, homepage, and relevant logs with secrets removed.

## Phase 5 — Configure DNS and Cloudflare

1. Create or sign in to Cloudflare and add the purchased domain.
2. Review the DNS records Cloudflare discovers; do not delete records without understanding them.
3. At the registrar, set the exact authoritative nameservers provided by Cloudflare.
4. Wait for the registrar and Cloudflare to confirm the zone is active.
5. Add the appropriate A/AAAA/CNAME records for the actual VPS and chosen host configuration. Do not copy example IPs.
6. Check DNS resolution using Cloudflare's dashboard and an independent DNS lookup tool.
7. Configure TLS after deciding how HTTPS will be secured between the visitor, Cloudflare, and origin server.
8. Use Cloudflare **Full (Strict)** only after the origin presents a valid certificate trusted by Cloudflare, or a correctly configured Cloudflare Origin CA certificate.
9. Enable HTTPS redirects only after the HTTPS route has been tested. Avoid redirect loops.
10. Enable performance settings carefully. Test the site after each change; minification and caching can sometimes break themes or scripts.
11. Purge or adjust cache only when needed, and do not cache authenticated WordPress admin pages.

**Evidence:** registrar nameserver settings, Cloudflare zone status, DNS records, independent DNS lookup results, TLS settings, and successful HTTPS test. Capture actual screens and dates.

## Phase 6 — SSL and final deployment verification

- [ ] Domain resolves to the intended server/proxy.
- [ ] HTTP redirects to HTTPS without loops.
- [ ] Certificate is valid for the domain.
- [ ] Homepage loads over HTTPS.
- [ ] WordPress admin login works over HTTPS.
- [ ] Internal links use the correct canonical domain and HTTPS.
- [ ] No mixed-content warnings appear.
- [ ] Server firewall does not expose database ports publicly.
- [ ] WordPress core, theme, and plugins are updated.
- [ ] Backups are configured and a restoration plan is documented.
- [ ] Caching does not break navigation, forms, CSS, or JavaScript.
- [ ] Site works on mobile and desktop.
- [ ] Temporary noindex/password protection is removed only after explicit launch approval.
- [ ] No fake event details or nonfunctional registration promises are published.

**Evidence:** browser screenshots, certificate test result, redirect test, page test results, and dated verification checklist.

## Phase 7 — SEO setup and content

Based on the approved keyword-to-page mapping:
- Build only the justified pages.
- Use clear, descriptive URLs.
- Add a unique title and useful meta description to each indexable page.
- Use a clear heading hierarchy and helpful original content.
- Add relevant internal links.
- Add descriptive alt text to meaningful images.
- Check canonical URLs and XML sitemap.
- Check robots.txt and indexability.
- Add structured data only where accurate and appropriate.
- Do not keyword-stuff, invent testimonials, or claim events/partnerships that do not exist.

Record the actual implementation and test result for each task.

## Phase 8 — Evidence and documentation

Use this folder structure:

```text
evidence/
├── research/
│   ├── raw/
│   └── exports/
├── domain/
├── cloudflare/
├── vps/
├── wordpress/
├── ssl/
├── testing/
└── screenshots/
```

For each evidence item, record:
- evidence filename;
- task it proves;
- date/time collected;
- source or command;
- observed result;
- status: `PLANNED`, `ATTEMPTED`, `VERIFIED`, or `BLOCKED`;
- limitation or next action.

Keep raw exports unchanged. Never manufacture or edit evidence to imply a result that did not happen. Redact passwords, tokens, private keys, email recovery codes, payment details, and other secrets.

## Phase 9 — Final acceptance checklist

- [ ] All six research/planning files have been reviewed and verified.
- [ ] Sample values are removed or visibly retained only as labelled examples.
- [ ] Source URLs, dates, and evidence paths are present.
- [ ] Domain and Cloudflare status are verified.
- [ ] VPS and WordPress installation are functional.
- [ ] HTTPS and redirects are tested.
- [ ] HackForge pages reflect the approved architecture and research.
- [ ] Screenshots and terminal logs exist and contain no secrets.
- [ ] Costs and provider terms are documented.
- [ ] Known limitations are honestly reported.
- [ ] The live URL is included only after the site actually works.
- [ ] The report distinguishes completed work from planned work.

## What Antigravity must do before any risky step

Before purchases, DNS changes, firewall changes, database deletion, package removal, or public launch, it must explain:
1. what it plans to do;
2. why the action is required;
3. likely cost or risk;
4. how success will be verified;
5. how to recover or roll back;
6. what approval is needed.

**Never paste real secrets into this guide.** Use placeholders such as `[DOMAIN]`, `[VPS_PUBLIC_IP]`, and `[SECRET_STORED_SECURELY]`.
