from pathlib import Path
from xml.sax.saxutils import escape
import json
from docx import Document
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph as DParagraph
from docx.table import Table as DTable
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, PageBreak, Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader

ROOT=Path(__file__).resolve().parents[2]/'CSET489_M2_SEO-012'
DOCX=ROOT/'report/CSET489_M2_SEO-012.docx'
PDF=ROOT/'report/CSET489_M2_SEO-012.pdf'
fonts=Path('C:/Windows/Fonts')
for name,file in [('Calibri','calibri.ttf'),('CalibriBold','calibrib.ttf'),('CalibriItalic','calibrii.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(fonts/file)))
pdfmetrics.registerFontFamily('Calibri',normal='Calibri',bold='CalibriBold',italic='CalibriItalic',boldItalic='CalibriBold')
styles={
 'Normal':ParagraphStyle('Normal',fontName='Calibri',fontSize=11,leading=13.5,spaceAfter=6),
 'Heading 1':ParagraphStyle('H1',fontName='CalibriBold',fontSize=16,leading=19,spaceAfter=10,keepWithNext=True),
 'Heading 2':ParagraphStyle('H2',fontName='CalibriBold',fontSize=13,leading=16,spaceBefore=7,spaceAfter=7,keepWithNext=True),
 'Heading 3':ParagraphStyle('H3',fontName='CalibriBold',fontSize=12,leading=14,spaceBefore=6,spaceAfter=6,keepWithNext=True),
 'Cell':ParagraphStyle('Cell',fontName='Calibri',fontSize=9.5,leading=11.4,spaceAfter=0,splitLongWords=True),
 'HeadCell':ParagraphStyle('HeadCell',fontName='CalibriBold',fontSize=9.5,leading=11.4,spaceAfter=0,splitLongWords=True)}
d=Document(DOCX);section=d.sections[0]
def safe(s):return escape(s).replace('\n','<br/>')
story=[]
for child in d.element.body:
    if child.tag==qn('w:p'):
        p=DParagraph(child,d)
        if p.paragraph_format.page_break_before and story:story.append(PageBreak())
        if p.text.strip():story.append(Paragraph(safe(p.text),styles.get(p.style.name,styles['Normal'])))
    elif child.tag==qn('w:tbl'):
        t=DTable(child,d)
        data=[[Paragraph(safe(c.text),styles['HeadCell' if i==0 else 'Cell']) for c in r.cells] for i,r in enumerate(t.rows)]
        width=(section.page_width-section.left_margin-section.right_margin)/12700
        widths=[width/len(t.columns)]*len(t.columns)
        if len(t.columns)==2:widths=[width*.34,width*.66]
        elif len(t.columns)==4 and 'Element' in t.rows[0].cells[0].text:widths=[width*.27,width*.08,width*.48,width*.17]
        elif len(t.columns)==6 and t.rows[0].cells[0].text=='#':widths=[width*.045,width*.27,width*.12,width*.09,width*.14,width*.335]
        elif len(t.columns)==5 and 'Issue #' in t.rows[0].cells[0].text:widths=[width*.08,width*.29,width*.20,width*.33,width*.10]
        # Normalize widths to the source page's usable area.
        widths=[v*width/sum(widths) for v in widths]
        table=Table(data,colWidths=widths,repeatRows=1,hAlign='LEFT')
        table.setStyle(TableStyle([('GRID',(0,0),(-1,-1),.4,colors.HexColor('#D9D9D9')),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#E7E6E6')),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
        story.extend([table,Spacer(1,8)])
def footer(canvas,doc):
    canvas.setFont('Calibri',8)
    canvas.drawString(72,31,'SEO-012 | VibeCoders | Review copy: evidence gaps and placeholder shares')
    canvas.drawRightString(540,31,str(doc.page))
pdf=SimpleDocTemplate(str(PDF),pagesize=(section.page_width/12700,section.page_height/12700),leftMargin=section.left_margin/12700,rightMargin=section.right_margin/12700,topMargin=section.top_margin/12700,bottomMargin=section.bottom_margin/12700,title='CSET489 Milestone II HackForge SEO-012',author='VibeCoders; AI assistance disclosed')
pdf.build(story,onFirstPage=footer,onLaterPages=footer)
reader=PdfReader(str(PDF)); texts=[p.extract_text() or '' for p in reader.pages]
appendix=next((i+1 for i,t in enumerate(texts) if 'Appendix: Figure List' in t),None)
qa={'pdf_pages':len(texts),'main_pages':appendix-1 if appendix else len(texts),'appendix_starts':appendix,'searchable_characters':sum(map(len,texts)),'export_method':'Local ReportLab rendering of the completed DOCX content; direct Word export blocked by E_ACCESSDENIED; not a Word pagination proof','headings_present':[f'{n}.' for n in range(1,12) if any(f'{n}. ' in t for t in texts)],'warning':'Current M2 screenshots unavailable; DOCX native layout not verified. Review copy only.'}
(ROOT/'qa/PDF_Validation.json').write_text(json.dumps(qa,indent=2),encoding='utf-8')
print(json.dumps(qa))
