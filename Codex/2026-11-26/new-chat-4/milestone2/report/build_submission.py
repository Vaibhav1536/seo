from pathlib import Path
from copy import deepcopy
from io import BytesIO
from zipfile import ZipFile
import json, hashlib, shutil, csv
from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'CSET489_M2_SEO-012'
for sub in ['report','evidence/milestone1_historical','evidence/milestone2_records','backups','sources','qa']:
    (OUT/sub).mkdir(parents=True,exist_ok=True)
REF=ROOT/'milestone2/report/university-template.docx'
shutil.copy2(REF,OUT/'sources/Official_Milestone_II_Template.docx')
shutil.copy2(ROOT/'milestone2/EXECUTION_STATUS.md',OUT/'sources/Chronological_Work_Log.md')
hist=ROOT/'project/HackForge_SEO_Project/evidence'
if hist.exists(): shutil.copytree(hist,OUT/'evidence/milestone1_historical',dirs_exist_ok=True)
archive=[]
for f in sorted((Path.home()/'Downloads').glob('backup_2026-11-27-0242_HackForge_15e69c6894bf-*')):
    target=OUT/'backups'/f.name; shutil.copy2(f,target)
    archive.append({'name':f.name,'bytes':f.stat().st_size,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()})
total=sum(x['bytes'] for x in archive)
DRIVE='https://drive.google.com/drive/folders/1Ucnqu9UZeqhQ4bIVwHkLZfKVqgzWAj5h'
GUIDE='https://hackforge.site/guides/how-to-prepare-for-a-hackathon/'
results={
 'record_type':'Transcription of observed tool and browser results, not a fresh test or raw service export',
 'team':{'id':'SEO-012','name':'VibeCoders','leader':'Anshika Agrawal','contributions':'25% each; user-authorized editable placeholders, unverified'},
 'robots':{'guide':GUIDE,'content':'follow, index, max-snippet:-1, max-video-preview:-1, max-image-preview:large','verified':'27 November 2026'},
 'schema':{'types_in_source':['Organization','WebSite','WebPage','BreadcrumbList','Person','BlogPosting'],'google_valid_items':{'Article':1,'Breadcrumbs':1},'critical_errors':0,'warning':"Missing field 'image' (optional)",'crawl_time_IST':'2026-11-27 07:31:39','url':'https://search.google.com/test/rich-results/result?id=YeV32Hi9A113_tXhCl4h9A'},
 'pagespeed':{'baseline':{'time_IST':'2026-11-26 22:49:39','performance':100,'LCP_s':1.7,'TBT_ms':0,'CLS':0.001,'SEO':63,'url':'https://pagespeed.web.dev/analysis/https-hackforge-site/u8o0cezouq7peo0csdb84z?form_factor=mobile'},'final':{'time_IST':'2026-11-27 08:00:46','performance':96,'LCP_s':2.7,'TBT_ms':100,'CLS':0.001,'SEO':100,'accessibility':100,'best_practices':100,'url':'https://pagespeed.web.dev/analysis/https-hackforge-site/cgrd9l027jlnlxzc40u1z2?form_factor=mobile'},'settings':'Homepage; mobile; emulated Moto G Power; Lighthouse 13.6.0; Slow 4G; initial load','interpretation':'Performance did not improve. Final test includes GA4 and caching; causal effects were not isolated.'},
 'gtmetrix':{'url':'https://gtmetrix.com/reports/hackforge.site/M4gToNOW/','performance_percent':95,'structure_percent':99,'LCP_s':1.1,'TBT_ms':0,'CLS':0,'settings':'Seattle desktop Chrome 154; Lighthouse 12.6.1; unthrottled','grade':'not captured','page_size':'not captured','mobile_test':'not performed','before_after_pair':'not available'},
 'GA4':{'measurement_id':'G-KJLQJXC1SY','account':'417568709','property':'565980498','stream':'16425534653','installation':'GA Google Analytics by Jeff Starr; GA4 in page head','event':'guide_view','trigger':'window load on preparation-guide path','parameter':{'guide_name':'hackathon_preparation'},'realtime_observed':{'active_users':1,'guide_view':3,'page_view':3},'traffic_note':'Implementation verification visits; not organic traffic or ranking evidence'},
 'GSC':{'property':'https://hackforge.site/','type':'URL prefix','verification':'HTML tag through Rank Math','sitemap':'https://hackforge.site/sitemap_index.xml','status':'Success','last_read':'26 November 2026','discovered_pages_displayed':0,'performance':'Processing data, please check again in a day or so','indexing_totals':'unavailable','queries':'unavailable','exact_date_endpoints':'unavailable; 3 months selected'},
 'backup':{'refreshed_completion_UTC':'2026-11-27 02:42:17','refreshed_completion_IST':'2026-11-27 08:12:17','files':archive,'total_bytes':total,'decimal_MB':round(total/1_000_000,3),'folder':DRIVE,'public_sharing':'Anyone with the link; Viewer; permission metadata reconfirmed 27 November','incognito':'Earlier complete 02:13 set (five files) visible while signed out; refreshed 02:42 set has not had a new incognito check','refreshed_upload_status':'All five upload responses succeeded. Drive folder readback confirms all five refreshed filenames and matching byte sizes, alongside the five earlier files.'},
 'limits':['No saved current M2 screenshots recovered from working files','Azure auto-shutdown still 7 PM IST; unchanged without approval','WordPress stored site/home URLs remain HTTP although public HTTPS works; change may invalidate authentication cookies','SSH pending: current document root/database configuration not inspected live','Optional Article image warning remains','GTmetrix mobile, grade and page-size evidence missing','GSC metrics and queries still processing','Contribution percentages are placeholders']}
(OUT/'evidence/milestone2_records/Verified_Results.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
(OUT/'backups/Backup_Manifest.json').write_text(json.dumps(results['backup'],indent=2),encoding='utf-8')

pages=[('Home','https://hackforge.site/','HackForge | Hackathon Guides & Student Project Ideas',161),('About','https://hackforge.site/about/','About HackForge | Student Hackathon Learning',186),('Discover','https://hackforge.site/hackathons/','Hackathons for College Students in India | HackForge',198),('Challenges','https://hackforge.site/challenges/','Hackathon Problem Statements & Challenges | HackForge',261),('Ideas','https://hackforge.site/project-ideas/','Hackathon Project Ideas for Students | HackForge',275),('AI ideas','https://hackforge.site/project-ideas/ai/','AI Project Ideas for Hackathon Teams | HackForge',279),('Guides','https://hackforge.site/guides/','Student Hackathon Guides & Checklists | HackForge',148),('Beginner','https://hackforge.site/guides/what-is-a-hackathon/','What Is a Hackathon? Beginner Guide | HackForge',247),('Team guide','https://hackforge.site/guides/find-a-hackathon-team/','How to Find a Hackathon Team & Roles | HackForge',229),('Preparation',GUIDE,'How to Prepare for a Hackathon | HackForge',1474),('FAQ','https://hackforge.site/faq/','Student Hackathon FAQ | HackForge',214),('Disclaimer','https://hackforge.site/disclaimer/','Student Prototype Disclaimer | HackForge',130),('Privacy','https://hackforge.site/privacy-policy-2/','Privacy Policy & Website Data | HackForge',201)]
with (OUT/'evidence/milestone2_records/Live_Page_Audit.csv').open('w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f);w.writerow(['Page','URL','Observed unique title','Rendered main word count (includes headings)','H1 count','Robots','Broken images detected','Record date'])
    for name,url,title,words in pages:w.writerow([name,url,title,words,1,'index, follow',0,'27-11-2026'])
(OUT/'evidence/milestone2_records/Outbound_Link_Source.txt').write_text('Transcribed live DOM markup observed 27 November 2026; not a screenshot or newly downloaded HTML source.\n\n<a href="https://docs.github.com/en/get-started/using-git/about-git" target="_blank" rel="noopener">Git version control documentation</a>\n<a href="https://seonalabs.com" target="_blank" rel="noopener">SEO learning resources</a>\n\nBoth destinations opened successfully in the recorded session. No nofollow, sponsored or ugc tokens.\n',encoding='utf-8')
missing='''# Missing evidence and submission gates

- Current Milestone II screenshots: metadata/source, Rich Results Test, PageSpeed baseline/final, GTmetrix, GSC, GA4 realtime/custom event, cache test, backup completion and incognito access. Images displayed during browser work were not saved as local screenshot files. No replacement screenshots have been fabricated.
- GSC exact reporting dates, clicks, impressions, CTR, average position, top queries and indexing totals: service still processing. Unavailable does not mean zero.
- GTmetrix mobile test, letter grade, total page size and comparable before/after pair.
- A new anonymous check of refreshed 02:42 files. All five refreshed uploads and sizes are now confirmed by Drive readback. Earlier 02:13 set was verified in incognito; folder public-reader permission was reconfirmed through metadata.
- Current server root, database and Cloudflare SSL mode: live server verification requires authorized access; no SSH attempts are made here.
- Continuous hosting through 31 December 2026: Azure 7 PM IST shutdown conflicts with this; no cost-affecting change authorized.
- Stored WordPress HTTP site/home URL correction may invalidate the current login cookies; pending an agreed maintenance step.
- Contribution percentages: editable 25% placeholders, not verified values. Detailed Milestone II task-lead attribution requires team review.

Historical images in milestone1_historical are original Milestone I evidence only. The JSON/CSV/TXT records in milestone2_records are transcriptions of earlier observations, not fresh tests, screenshots or raw service exports.
'''
(OUT/'evidence/MISSING_EVIDENCE.md').write_text(missing,encoding='utf-8')

d=Document(REF); ps=list(d.paragraphs); tables=list(d.tables)
def text(p,s):
    # Retain the paragraph role and its first run formatting.
    if p.runs:
        p.runs[0].text=s
        for r in p.runs[1:]:r.text=''
    else:p.add_run(s)
def remove(p):
    p._element.getparent().remove(p._element)
def fill(t,rows):
    # Keep source header/column geometry and clone its source body-row pattern.
    for r in list(t.rows)[1:]:t._tbl.remove(r._tr)
    for vals in rows:
        tr=deepcopy(t.rows[0]._tr)
        # Header formatting is replaced with the retained source body role.
        for tc in tr.findall(qn('w:tc')):
            for el in list(tc):
                if el.tag!=qn('w:tcPr'):tc.remove(el)
            p=OxmlElement('w:p');r=OxmlElement('w:r');tt=OxmlElement('w:t');r.append(tt);p.append(r);tc.append(p)
        t._tbl.append(tr)
        row=t.rows[-1]
        for c,v in zip(row.cells,vals):c.text=str(v)
    for row in t.rows:
        for c in row.cells:
            for p in c.paragraphs:
                for r in p.runs:r.font.size=Pt(10)

text(ps[0],'CSET489 Mini-Project – Milestone II Report')
for i in list(range(1,15))+[22,30,31,33,36,37,38,39,40,43,48,50,59]:remove(ps[i])
text(ps[24],'Responsibilities below reproduce the team-provided role areas. Detailed Milestone II task leads remain for team confirmation. The 25% shares are editable placeholders, not verified contributions. Review copy: evidence and availability limitations remain.')
text(ps[27],'SEO plugin used: Rank Math SEO 1.0.283. Existing WordPress installation at hackforge.site; archived IP installation was not modified.')
text(ps[28],f'Schema validation: {GUIDE} Google Rich Results Test crawled successfully on 27-11-2026 at 07:31:39 IST. Article: 1 valid item; Breadcrumbs: 1 valid item; zero critical errors. One optional warning: missing image. Live graph also contains Organization, WebSite, WebPage and Person. Result: https://search.google.com/test/rich-results/result?id=YeV32Hi9A113_tXhCl4h9A. Screenshot file not recovered.')
text(ps[34],'The guide addresses informational intent: a student wants a practical preparation sequence before a hackathon. Rules, team roles, development setup, a seven-day plan, testing and pitching answer that question directly. Its target “how to prepare for a hackathon” is in the original Milestone I research; the template does not prescribe a minimum article word count.')
text(ps[44],'Top queries (up to 5): no query rows published by Search Console at the recorded check; no ranking or keyword visibility claims are made.')
interpretation='Search Console is still processing the newly verified property, so no published performance totals or query rows can be interpreted. We cannot identify gaining keywords, calculate CTR, or judge whether any target is ranking. The preparation guide targets “how to prepare for a hackathon” from Milestone I, while the other content covers beginner questions, project ideas and teamwork. Removing noindex, supplying unique metadata and submitting the sitemap improve crawl readiness, but they are not evidence of search visibility. After processing completes, we should record exact dates and compare the returned queries with the original keyword list. Verification visits in GA4 must remain separate from organic search results.'
assert 80<=len(interpretation.split())<=120
text(ps[45],interpretation)
text(ps[47],'Audit tools and date: Chrome live DOM review of all 13 published pages; WordPress Site Health; Google Rich Results Test; mobile PageSpeed Insights/Lighthouse; GTmetrix desktop report. Recorded 26–27 November 2026. No Screaming Frog, Ahrefs or SEMrush crawl is claimed.')
text(ps[51],'Caching worked in its consistency test, but the final mobile performance score did not improve: it fell from 100 to 96 after the deployment also added GA4. The runs do not isolate caching from third-party script cost or test variability. The initial Article schema attempt also failed to persist; an explicit page save corrected the live output and the subsequent Google test passed.')
text(ps[53],'The earlier complete 02:13 UTC set was opened successfully in Chrome incognito while signed out; five archives were visible. Public Viewer permission was saved after explicit authorization and reconfirmed by permission metadata. All five refreshed 02:42 archives and their sizes are now confirmed in the same Drive folder. A new incognito check of the refreshed set remains pending. Keep both sets; no previous backups are deleted by this packaging step.')
reflection='Removing the indexing restriction had the clearest technical effect: the page changed from noindex to index, follow, and Google’s live test could crawl it successfully. Unique metadata and a focused preparation guide made the site easier to understand, although Search Console has not yet provided ranking evidence. We would establish the baseline, analytics and backup destination earlier, then preserve screenshots immediately after every test. Adding GA4 introduced more client-side work, and the final mobile score fell despite successful caching, so optimization must be measured rather than assumed. We also learned that a schema editor can display a configuration that has not reached the live page until the page itself is saved. Browser-control interruptions reinforced the value of durable logs and independently verifiable backup files.'
assert 100<=len(reflection.split())<=150
text(ps[55],reflection)
text(ps[57],'We disclose that ChatGPT/Codex assisted with project-file review, content drafting, WordPress configuration, testing, evidence transcription and report preparation. The report distinguishes observed results, unavailable data and editable contribution placeholders. It does not claim independently written AI-assisted content or fabricate analytics. Team members must review attribution, replace placeholder shares and confirm the remaining evidence before submission. All external sources used in the article are identified in Section 4.')

members=[('Anshika Agrawal','E23CSEU1545','Leader'),('Aman Rai','E23CSEU1543','Member'),('Vaibhav Tiwari','E23CSEU1536','Member'),('Abhay Patel','E23CSEU1526','Member')]
fill(tables[0],[['Team ID (confirmed by team)','SEO-012'],['Team Name','VibeCoders'],['Live Website URL and hosting','https://hackforge.site/ — existing Azure VM vm-hackforge-web'],['Blog Article URL',GUIDE],['UpdraftPlus Backup Link (Google Drive, public)',DRIVE],['Report prepared','27-11-2026; review copy with stated limitations']])
fill(tables[1],[[i+1,n,e,r] for i,(n,e,r) in enumerate(members)])
fill(tables[2],[['Technical, on-page SEO and schema','1','E23CSEU1526 (supplied on-page role)','Team review of task attribution'],['Performance and security optimization','2','E23CSEU1536 (deployment role)','Confirm M2 execution attribution'],['Website content creation','3','Not separately confirmed','E23CSEU1545: keyword research'],['Outbound links in the blog article','4','Not separately confirmed','E23CSEU1526: SEO/testing role'],['GSC and GA4 setup and reporting','5–6','Not separately confirmed','Confirm task lead'],['SEO audit and corrective actions','7–8','Not separately confirmed','E23CSEU1543: competitor/SERP role'],['Backup and report compilation','9–10','E23CSEU1526 (documentation role)','E23CSEU1536: deployment role']])
fill(tables[3],[[e,n,'25% PLACEHOLDER – edit'] for n,e,r in members])
fill(tables[4],[['Unique title and meta description on every page','Y','All 13 live pages checked; unique values observed','Capture missing'],['One H1 per page, logical H2/H3 structure','Y','One H1 on each page; guide uses H2/H3 sections','Capture missing'],['SEO-friendly permalinks (/%postname%/)','Y','Readable slugs; existing page hierarchy preserved','Capture missing'],['XML sitemap generated (give URL)','Y','https://hackforge.site/sitemap_index.xml; GSC Success','Capture missing'],['Breadcrumbs enabled','Y','Rank Math shortcode; visible Home > Guides > preparation guide','Capture missing'],['OpenGraph / social tags','Y','Homepage og:title, description, URL, type and site name observed','Capture missing'],['Schema: Organization or WebSite','Y','Organization and WebSite in live JSON-LD graph','Capture missing'],['Schema: Article (on blog post)','Y','BlogPosting on guide; Google Articles validation passed','Capture missing'],['Internal links between pages','Y','Homepage 10, About 6, guide 6 body internal links (Rank Math record)','Capture missing']])
fill(tables[5],[['PageSpeed Insights performance score','100','96','PSI mobile','26-11 / 27-11-2026'],['Largest Contentful Paint (LCP, s)','1.7','2.7','PSI mobile','Same runs'],['Interaction to Next Paint (INP, ms) or Total Blocking Time (TBT, ms)','TBT 0','TBT 100','PSI mobile','Same runs'],['Cumulative Layout Shift (CLS)','0.001','0.001','PSI mobile','Same runs'],['GTmetrix grade','Not recorded','Letter grade not captured; desktop performance 95%, structure 99%','GTmetrix desktop only','27-11-2026'],['Total page size (MB)','Not captured','Not captured','GTmetrix detail unavailable','27-11-2026']])
fill(tables[6],[['Caching','WP Super Cache 3.1.5; simple mode; logged-in visitors excluded; two fetched cached copies had matching timestamps.'],['Image compression and WebP conversion','No content-image compression/conversion result verified. No broken images detected in the live-page audit; do not claim WebP completion.'],['Cloudflare CDN and SSL mode','Existing Cloudflare/domain hosting retained; public HTTPS works. Exact Cloudflare SSL mode not inspected. Stored WordPress site/home URLs remain HTTP; correction pending to preserve current login.'],['Other (minification, lazy loading, etc.)','No additional minification or lazy-loading change claimed. Final mobile test includes GA4; performance declined. Lighthouse SEO rose from 63 to 100 after indexing/SEO corrections.']])
fill(tables[7],[['Homepage','https://hackforge.site/','HackForge brand; supports M1 student hackathon topic','161 rendered-main words','10','0'],['About Us','https://hackforge.site/about/','HackForge brand; not a separate researched query','184 editor / 186 rendered','6','0'],['Blog Article',GUIDE,'how to prepare for a hackathon','1,452 body; 1,453 editor after shortcode','6','2']])
fill(tables[8],[['Blog article URL',GUIDE],['Link 1: seonalabs.com page linked','https://seonalabs.com/'],['Link 1: anchor text','SEO learning resources (3 words)'],['Link 2: authority page linked','https://docs.github.com/en/get-started/using-git/about-git'],['Link 2: anchor text','Git version control documentation (4 words)'],['rel attribute of both links (from the page source)','noopener only; target=_blank. No nofollow, sponsored or ugc. Both destinations opened. Source transcription saved; required source screenshot missing.']])
fill(tables[9],[['GSC property type and verification method','URL prefix https://hackforge.site/; HTML verification tag through Rank Math','Capture missing'],['Sitemap submitted (URL and status)','https://hackforge.site/sitemap_index.xml — Success; last read 26-11-2026; 0 discovered pages displayed at that read','Capture missing'],['Pages indexed / not indexed','Processing data; no totals available. Not interpreted as zero.','Capture missing'],['GA4 Measurement ID and installation','G-KJLQJXC1SY; GA Google Analytics plugin; GA4 tag in head verified in live source','Capture missing'],['Real-time report showing an active user','1 active user observed in realtime; implementation test visits, not organic traffic','Capture missing'],['Custom event created (event name and trigger)','guide_view on window load of preparation guide; guide_name=hackathon_preparation; 3 events observed in realtime','Capture missing']])
fill(tables[10],[['Exact endpoints unavailable; UI selected 3 months; checked 27-11-2026','Unavailable','Unavailable','Unavailable','Unavailable']])
fill(tables[11],[['No query data published','Unavailable','Unavailable','Unavailable','Cannot compare until queries appear']])
issues=[['1','Global noindex blocked search availability','Technical','High','13 pages','https://hackforge.site/'],['2','Azure automatic shutdown at 7 PM IST','Availability','High','Entire site','https://hackforge.site/'],['3','Missing/automatic metadata on content skeleton','On-page','Medium','13 pages','https://hackforge.site/about/'],['4','Article schema not persisted initially','Structured data','Medium','Preparation guide',GUIDE],['5','No page cache detected','Performance','Medium','Site-wide','https://hackforge.site/'],['6','Final mobile regression after GA4/caching deployment','Performance/mobile','Medium','Homepage','https://hackforge.site/'],['7','WordPress site/home addresses stored as HTTP','Technical/security','Medium','Site-wide','https://hackforge.site/'],['8','No Article image','Structured data','Low','Preparation guide',GUIDE],['9','Placeholder footer links observed in initial review','Link health','Low','Theme footer','https://hackforge.site/']]
fill(tables[12],issues)
fill(tables[13],[['1','Cleared discourage-indexing setting','noindex; Google test unavailable','Live index, follow; Google crawled successfully','Y'],['2','No cost-affecting change made','7 PM IST shutdown enabled','Unchanged; continuous availability unresolved','N'],['3','Wrote and saved unique snippets','Automatic/default metadata','13 live pages checked with unique metadata','Y'],['4','Explicitly saved BlogPosting and assigned author','Only BreadcrumbList in output','Article + Breadcrumbs valid in Google test','Y'],['5','Enabled simple page cache','No cache detected','Cache test: two matching timestamps','Y'],['6','Measured final deployment including GA4','100; LCP1.7; TBT0; CLS0.001','96; LCP2.7; TBT100; CLS0.001','N'],['7','Preserved authenticated session','HTTP stored URL values','Public HTTPS works; stored values unchanged','Partly'],['8–9','No unsupported fix claimed','Optional image / footer findings','Image warning remains; footer recheck pending','N']])
fill(tables[14],[['Backup date','27-11-2026 08:12:17 IST (02:42:17 UTC); earlier set 07:43:54 IST retained'],['Contents included (database, plugins, themes, uploads, others)','All five refreshed archives preserved locally and verified in Drive by name and byte size; SHA-256 manifest supplied.'],['Total size (MB)',f'{total:,} bytes = {total/1_000_000:.3f} MB (decimal)'],['Google Drive link, shared as "Anyone with the link"',DRIVE+' — public Viewer permission reconfirmed. Earlier set anonymously verified; refreshed set needs a new anonymous check.']])
fill(tables[15],[['ChatGPT / Codex','Project review, AI-assisted original drafting, WordPress/GA4 implementation, tests, evidence transcription and report generation. Results are observed, not generated scores.','1–11']])
fill(tables[16],[['Not assigned','No current Milestone II screenshot files recovered. Required captures listed in evidence/MISSING_EVIDENCE.md.','1–9'],['Historical files only','Original Milestone I screenshots retained separately; not reused as proof of current M2 results.','Appendix']])

# Source headings and page geometry are retained; intentional pagination supports the requested length.
for i in [23,26,29,32,41,42,46,52,54,58]:ps[i].paragraph_format.page_break_before=True
# Keep headings with following tables and permit long table rows to grow naturally.
for p in d.paragraphs:
    if p.style.name.startswith('Heading'):p.paragraph_format.keep_with_next=True
    for r in p.runs:r.italic=False
for t in d.tables:
    for row in t.rows:
        trpr=row._tr.get_or_add_trPr()
        for el in trpr.findall(qn('w:trHeight')):trpr.remove(el)
    for c in t.rows[0].cells:
        for r in c.paragraphs[0].runs:r.bold=True

b=BytesIO();d.save(b)
with ZipFile(BytesIO(b.getvalue())) as z:docxml=z.read('word/document.xml')
FINAL=OUT/'report/CSET489_M2_SEO-012.docx'
with ZipFile(REF) as zin,ZipFile(FINAL,'w') as zout:
    for info in zin.infolist():zout.writestr(info,docxml if info.filename=='word/document.xml' else zin.read(info.filename))
sha=hashlib.sha256(REF.read_bytes()).hexdigest()
(OUT/'sources/artifact.md').write_text(f'''# Template contract\nReference: {REF}\nSHA256: {sha}\nOne section; US Letter 8.5 x 11 inches; one-inch margins. Existing named heading/body styles, headers, footers, relationships and all package parts other than word/document.xml preserved byte-for-byte.\nEditable slots: source tables 0–16 and non-heading guidance paragraphs. Instructional preamble removed. All numbered headings 1–11 retained exactly. Table body rows cloned for repeated records; rows expand without fixed heights. Explicit page breaks added to selected original headings to target 8–12 main pages.\nRendering: prescribed LibreOffice renderer attempted; soffice.exe absent. Direct Word PDF export is attempted separately. Layout must be visually inspected after export; do not claim DOCX pagination verified from text alone.\nCurrent M2 figures unavailable; no artificial screenshots inserted. Historical M1 evidence retained outside report.\n''',encoding='utf-8')
# Save readable report source for independent inspection.
parts=[]
for child in d.element.body:
    if child.tag==qn('w:p'):
        s=''.join(child.itertext())
        # python-docx paragraph representation avoids duplicated run text.
        from docx.text.paragraph import Paragraph
        s=Paragraph(child,d).text
        if s:parts.append(s)
    elif child.tag==qn('w:tbl'):
        from docx.table import Table
        tt=Table(child,d)
        parts.extend(' | '.join(c.text for c in r.cells) for r in tt.rows)
(OUT/'sources/Report_Content.txt').write_text('\n\n'.join(parts),encoding='utf-8')
(OUT/'README.md').write_text('''# HackForge Milestone II review package

Team SEO-012 / VibeCoders. Leader: Anshika Agrawal. Prepared 27 November 2026.

This is a review package, not a declaration of submission readiness. Contribution shares are user-requested editable 25% placeholders. Sections 1–11 use verified observations and explicitly identify unavailable data and remaining requirements.

- report/: editable DOCX and exported searchable PDF when export succeeds.
- evidence/milestone1_historical/: original project screenshots, preserved as historical evidence.
- evidence/milestone2_records/: transcribed actual test results, live-page audit and outbound-link markup.
- evidence/MISSING_EVIDENCE.md: required captures/data and unresolved submission gates.
- backups/: five refreshed UpdraftPlus archives plus exact sizes and SHA-256 manifest. Do not delete earlier backups.
- sources/: official template, chronological log, report text and template contract.
- qa/: export and layout validation results.

Verified public backup folder: '''+DRIVE+'''

The earlier complete backup set was visible in Chrome incognito while signed out. Public Viewer sharing was authorized and reconfirmed by metadata. All five refreshed archive filenames and byte sizes were verified through Drive readback. A new incognito check of the refreshed files remains pending.

GA4 is installed and realtime/custom event verification passed. No initial GA4 setup remains. After browser access is restored, capture the Measurement ID and realtime guide_view evidence; do not count verification visits as organic traffic. GSC remains in processing; capture exact date range and metrics only once available.

Azure 7 PM IST auto-shutdown is unchanged and conflicts with continuous website availability through 31 December 2026. No DNS, password or archived-installation changes were made.
''',encoding='utf-8')
print(json.dumps({'out':str(OUT),'docx':str(FINAL),'backup_total_bytes':total,'historical_images':len(list((OUT/'evidence/milestone1_historical').rglob('*.png'))),'reflection_words':len(reflection.split()),'interpretation_words':len(interpretation.split())}))
