"""Generate Cover Letter for Indian Journal of Medical Research"""

from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent

def create_cover_letter():
    doc = Document()
    
    style = doc.styles['Normal']
    style.font.name = 'Times New Roman'
    style.font.size = Pt(12)
    
    p = doc.add_paragraph()
    p.add_run('December 31, 2024')
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    
    doc.add_paragraph()
    doc.add_paragraph('To,')
    doc.add_paragraph('The Editor-in-Chief')
    doc.add_paragraph('Indian Journal of Medical Research')
    doc.add_paragraph('Publication of the Indian Council of Medical Research')
    
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('Subject: ').bold = True
    p.add_run('Submission of Original Research Manuscript')
    
    doc.add_paragraph()
    doc.add_paragraph('Dear Editor,')
    
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('We are pleased to submit our manuscript entitled ')
    run = p.add_run('Host-Directed Therapy Targets in Severe Dengue: An Integrated Multi-omics Pipeline Identifies VEGF, Complement, and Inflammasome Pathways as Priority Candidates')
    run.italic = True
    p.add_run(' for consideration for publication in the Indian Journal of Medical Research.')
    
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('SUMMARY').bold = True
    
    doc.add_paragraph('Dengue affects 390 million people annually with no approved antivirals. Severe dengue (DHF/DSS) causes 500,000 hospitalizations and 25,000 deaths yearly. India bears a significant burden with 100,000+ reported cases annually. Current management is entirely supportive.')
    
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('KEY INNOVATIONS').bold = True
    
    doc.add_paragraph('1. Severity-Stratified Targeting: Our pipeline stratifies targets by clinical severity (DF/DHF/DSS), enabling precision intervention during the critical phase.')
    doc.add_paragraph('2. Multiple FDA-Approved Candidates: We identify Bevacizumab, Tocilizumab, Eculizumab, and Colchicine with existing safety profiles.')
    doc.add_paragraph('3. Indian Relevance: Addresses a major public health burden in India with cost-effective repurposing strategy.')
    
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('DECLARATIONS').bold = True
    
    doc.add_paragraph('- Manuscript not published or under consideration elsewhere')
    doc.add_paragraph('- All data from publicly available databases')
    doc.add_paragraph('- No conflicts of interest')
    doc.add_paragraph('- Computational study - no ethics approval required')
    
    doc.add_paragraph()
    doc.add_paragraph('We believe this work addresses a critical gap in dengue therapeutics and is well-suited to IJMR.')
    
    doc.add_paragraph()
    doc.add_paragraph('Respectfully submitted,')
    doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.add_run('Dr. Siddalingaiah H S').bold = True
    doc.add_paragraph('Professor, Department of Community Medicine')
    doc.add_paragraph('SIMS Tumkur, Karnataka, India')
    doc.add_paragraph('Email: hssling@yahoo.com')
    doc.add_paragraph('ORCID: 0000-0002-4771-8285')
    
    doc.save(str(BASE_DIR / 'manuscripts' / 'CoverLetter_IJMR.docx'))
    print('Created: CoverLetter_IJMR.docx')

if __name__ == '__main__':
    create_cover_letter()
