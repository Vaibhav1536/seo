# HackForge Milestone II implementation

This package continues the existing 13-page WordPress architecture and Milestone I keyword research. It does not replace the server, database, DNS, or existing WordPress configuration.

## Current verification

26 November 2026: the public site returned Cloudflare 522 and SSH to the recorded origin could not connect. No production change has been made. Live analytics, performance scores, indexing and UpdraftPlus evidence remain uncollected.

## Installation after access is restored

1. Make a complete UpdraftPlus backup of the existing site before changes.
2. Install and activate Rank Math SEO from the official WordPress directory. Keep only one SEO plugin active.
3. Upload `hackforge-m2-theme.zip` in Appearance > Themes and activate it.
4. Upload `hackforge-m2-content.zip` in Plugins > Add New and activate it. Activation does not change content.
5. Open Tools > HackForge Milestone II. Review the proposed page list, then run the import. Existing page content and SEO values are backed up in a WordPress option; WordPress revisions are also requested. The importer preserves page IDs and parents where possible.
6. Configure Rank Math's organization identity, XML sitemaps, social metadata and Article schema. Use the included audit to verify rendered output.
7. Verify all content, then enable public indexing in Settings > Reading. The importer intentionally does not change visibility automatically.
8. Collect the live evidence listed in `evidence-checklist.md` and populate the report. Do not submit a report containing unverified placeholders.

The content is original educational material. HackForge does not organize events or claim partnerships, prizes, registrations or dates.
