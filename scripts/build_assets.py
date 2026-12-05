#!/usr/bin/env python3
"""Build the original SVG overview; optionally import complete author figure PDFs.

python3 scripts/build_assets.py --figure-source /path/to/figs-t
PDF preview generation requires PyMuPDF (pip install pymupdf).
"""
import argparse
import hashlib
import json
import shutil
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIGURES = [
    (1, 'survey-1.pdf', 'fig01-spectrum', 'Deep research autonomy spectrum'),
    (2, 'survey-2-1.pdf', 'fig02-planning', 'Planning and task control'),
    (3, 'survey-3-3.pdf', 'fig03-acquisition', 'Information acquisition and grounding'),
    (4, 'survey-4-2.pdf', 'fig04-memory', 'Memory and context management'),
    (5, 'survey-5-2.pdf', 'fig05-synthesis', 'Synthesis, reasoning, and generation'),
]


def overview():
    cards = [
        ('L0', ['Static RAG'], ['Snippet'], ['Single step /', 'fixed schedule'], ['Fixed retrieval', 'control'], '#eaf0fa', '#35577d'),
        ('L1', ['Workflow search'], ['Aggregated', 'answer'], ['Short, designed', 'retrieval loop'], ['Human-authored', 'workflow'], '#e7f3f4', '#286570'),
        ('L2', ['Agentic', 'DeepSearch'], ['Evidence-grounded', 'answer'], ['Multi-step', 'information seeking'], ['Learned retrieval', 'decision policy'], '#edf4e7', '#4d713c'),
        ('L3', ['DeepResearch'], ['Research', 'report'], ['Long-horizon', 'investigation'], ['Authored workflow', 'or learned policy'], '#fcf4dd', '#886719'),
        ('L4', ['Autonomous', 'scientist'], ['New knowledge', 'claims'], ['Cross-experiment', 'research loop'], ['Record the actual', 'control mechanism'], '#faebe4', '#9d533a'),
    ]
    s = ['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="690" viewBox="0 0 1200 690" role="img" aria-labelledby="title desc">',
         '<title id="title">From retrieval to discovery: the L0–L4 spectrum</title>',
         '<desc id="desc">Five aligned columns compare output, planning horizon, and decision authority. L0 delivers snippets; L1 aggregated answers; L2 evidence-grounded answers; L3 reports; L4 new knowledge claims requiring verification. Decision authority is reported separately.</desc>',
         '<rect width="1200" height="690" rx="20" fill="#f8fafc"/>',
         '<g font-family="Arial, Helvetica, sans-serif" fill="#182c42">']
    def text(x,y,value,size=20,weight=400,color='#182c42',extra=''):
        s.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}" {extra}>{escape(value)}</text>')
    text(40,41,'DEEP RESEARCH SPECTRUM',13,700,'#526780','letter-spacing="2"')
    text(40,83,'From retrieval to discovery',34,700)
    text(40,116,'Compare the output, the planning horizon, and who controls the research decisions.',19,400,'#526278')
    for i,(level,title,output,horizon,control,bg,ink) in enumerate(cards):
        x=40+i*228
        s.append(f'<rect x="{x}" y="148" width="208" height="410" rx="14" fill="{bg}" stroke="{ink}" stroke-opacity=".18"/>')
        text(x+18,191,level,32,700,ink)
        for j,line in enumerate(title):text(x+18,225+j*24,line,20,700)
        s.append(f'<path d="M{x+18} 270 H{x+190}" stroke="{ink}" stroke-opacity=".20"/>')
        for label,y,values,fs in [('OUTPUT',297,output,20),('PLANNING HORIZON',382,horizon,18),('DECISION AUTHORITY',467,control,18)]:
            text(x+18,y,label,11,700,ink,'letter-spacing="1.1"')
            for j,line in enumerate(values):text(x+18,y+29+j*24,line,fs,600 if label=='OUTPUT' else 400)
        if i<4:
            s.append(f'<path d="M{x+212} 339 h12 m-4 -4 4 4 -4 4" fill="none" stroke="#8190a0" stroke-width="1.5"/>')
    s.append('<rect x="40" y="584" width="1120" height="78" rx="12" fill="#ffffff" stroke="#d9e1e9"/>')
    text(60,614,'A higher output level does not, by itself, establish learned decision authority.',20,700)
    text(60,642,'L3 and L4 may use authored workflows. Claims of new knowledge need experimental or investigative validation.',17,400,'#526278')
    s+=['</g>','</svg>']
    (ROOT/'assets/spectrum.svg').write_text('\n'.join(s)+'\n')


def import_figures(source):
    import fitz
    dest=ROOT/'assets/paper'; dest.mkdir(parents=True,exist_ok=True)
    manifest=[]
    for number,name,stem,title in FIGURES:
        origin=source/name; pdf=dest/(stem+'.pdf'); png=dest/(stem+'.png')
        shutil.copyfile(origin,pdf)
        with fitz.open(pdf) as doc:
            if len(doc)!=1:raise ValueError(f'Expected one complete figure page: {name}')
            page=doc[0]
            scale=2200/page.rect.width
            pix=page.get_pixmap(matrix=fitz.Matrix(scale,scale),alpha=False)
            pix.save(png)
        manifest.append(dict(figure=number,title=title,source_filename=name,pdf=pdf.name,preview=png.name,
                             sha256=hashlib.sha256(pdf.read_bytes()).hexdigest(),
                             preview_width=pix.width,preview_height=pix.height))
    (dest/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print('Copied 5 complete author PDFs unchanged and rendered full-page previews.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--figure-source',type=Path)
    args=parser.parse_args()
    overview()
    if args.figure_source:import_figures(args.figure_source)
    print('Updated assets/spectrum.svg.')
