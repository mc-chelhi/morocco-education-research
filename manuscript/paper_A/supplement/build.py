# Needs Alyamama.ttf (Google Fonts, OFL) in this folder. Run: python3 build.py && latexmk -xelatex supplement.tex
import csv,re,collections
r=list(csv.DictReader(open('../../../policy/document_inventory.csv')))
cls={x['source_id']:x['classification'] for x in csv.DictReader(open('../figures/t01_document_classification.csv'))}
assert len(r)==63 and set(cls)=={x['source_id'] for x in r}
def esc(s):
    s=re.sub(r'([&%$#_{}])',r'\\\1',s).replace('~',r'\textasciitilde{}')
    return re.sub(r'([\u0600-\u06FF][\u0600-\u06FF\s0-9.\-–،:()«»]*[\u0600-\u06FF0-9.»])',r'\\ar{\1}',s)
rows=[]
for x in r:
    u=x['url'].strip()
    link=r'\href{%s}{link}'%u.replace('%',r'\%').replace('#',r'\#') if u.startswith('http') else '---'
    rows.append(' & '.join([x['source_id'][3:],esc(x['title']),esc(x['issuing_body']),esc(x['date']),esc(x['language']),link])+r' \\')
open('inventory_rows.tex','w').write('\n'.join(rows))
c=collections.Counter(cls.values())
order=['Legal and bilateral instruments','Policy and administrative records','Finance and project records','Evaluations and research','Historical accounts and archival records']
open('summary_rows.tex','w').write('\n'.join(f'{k} & {c[k]} \\\\' for k in order))
def fig(path,start,end):
    s=open(path).read(); return s[s.index(start):s.index(end,s.index(start))+len(end)]
f=fig('../sections/02_literature_framework.tex',r'\begin{figure}',r'\end{figure}')
assert 'commitment--capacity gap' in f
f=f.replace('(-4.6,2.4)','(-4.9,2.4)').replace('(4.6,2.4)','(4.9,2.4)')
open('framework.tex','w').write(f.replace('commitment--capacity gap','commitment--implementation gap').replace('[htbp]','[H]'))
open('timeline.tex','w').write(open('../figures/F02_milestones.tex').read().replace('[htbp]','[H]'))
