#!/usr/bin/env python3
"""Apply the bundled FMW visual template without summarizing Markdown content."""
import argparse, copy, hashlib, json, re, shutil, uuid, unicodedata
from datetime import datetime, timezone
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from lxml import etree as E
W='http://schemas.openxmlformats.org/wordprocessingml/2006/main'
NS={'w':W}
def q(n): return '{'+W+'}'+n
def text(x): return ''.join((n.text or '') if n.tag==q('t') else '\n' for n in x.iter() if n.tag in (q('t'),q('br')))
def inline(s):
    s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'\1 (\2)',s)
    return re.sub(r'\*\*([^*]+)\*\*',r'\1',s).replace('`','').replace(r'\|','|')
def blocks(md):
    out=[]; lines=md.splitlines(); i=0
    while i<len(lines):
        line=lines[i]
        if not line.strip(): i+=1; continue
        if line.startswith('```'):
            code=[]; i+=1
            while i<len(lines) and not lines[i].startswith('```'): code.append(lines[i]); i+=1
            if i==len(lines): raise ValueError('Unclosed code fence')
            out.append(('code','\n'.join(code))); i+=1; continue
        if re.match(r'^\s*(?:<|!\[)',line): raise ValueError('HTML/images require explicit authoring; refusing silent omission')
        h=re.match(r'^(#{1,6})\s+(.*)$',line)
        if h: out.append(('h'+str(len(h[1])),inline(h[2])));i+=1;continue
        if line.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].startswith('|'):
                row=[inline(c.strip()) for c in re.split(r'(?<!\\)\|',lines[i].strip().strip('|'))]
                if not all(re.fullmatch(r':?-{3,}:?',c) for c in row): rows.append(row)
                i+=1
            if not rows or any(len(r)!=len(rows[0]) for r in rows): raise ValueError('Inconsistent table cells')
            out.append(('table',rows));continue
        paragraph=[line];i+=1
        # Preserve source list items as separate blocks with their markers.
        if not re.match(r'^\s*(?:[-*+] |\d+\. )',line):
            while i<len(lines) and lines[i].strip() and not re.match(r'^(?:#|\||```|\s*[-*+] |\s*\d+\. )',lines[i]): paragraph.append(lines[i]);i+=1
        out.append(('p',inline(' '.join(paragraph))))
    return out

def set_text(p,s):
    rpr=next(iter(p.xpath('./w:r/w:rPr',namespaces=NS)),None)
    for c in list(p):
        if c.tag!=q('pPr'): p.remove(c)
    for n,line in enumerate(s.split('\n')):
        if n:E.SubElement(E.SubElement(p,q('r')),q('br'))
        chunks=re.split(r'(https://[^\s)]+)',line)
        for chunk in chunks:
            if not chunk:continue
            holder=p
            if chunk.startswith('https://'):
                holder=E.SubElement(p,q('fldSimple'));holder.set(q('instr'),' HYPERLINK "'+chunk.replace('"','%22')+'" ')
            r=E.SubElement(holder,q('r'))
            if rpr is not None:r.append(copy.deepcopy(rpr))
            node=E.SubElement(r,q('t'));node.set('{http://www.w3.org/XML/1998/namespace}space','preserve');node.text=chunk
    return p

def paragraph(template,s,heading=False):
    p=set_text(copy.deepcopy(template),s)
    props=p.find(q('pPr'))
    if props is None:props=E.SubElement(p,q('pPr'))
    # Long source paths must not stretch words across justified lines.
    for c in list(props):
        if c.tag==q('jc'):props.remove(c)
    E.SubElement(props,q('jc')).set(q('val'),'left')
    if heading:
        props=p.find(q('pPr'))
        if props is None:props=E.SubElement(p,q('pPr'))
        for c in list(props):
            if c.tag in [q('numPr'),q('pageBreakBefore')]: props.remove(c)
        num=E.SubElement(props,q('numPr'));E.SubElement(num,q('numId')).set(q('val'),'0')
        E.SubElement(props,q('keepNext'))
    for r in p.findall('.//'+q('r')):
        rp=r.find(q('rPr'))
        if rp is None:rp=E.SubElement(r,q('rPr'))
        for c in list(rp):
            if c.tag in {q('rFonts'),q('sz'),q('szCs')}:rp.remove(c)
        fonts=E.SubElement(rp,q('rFonts'));fonts.set(q('ascii'),'Oracle Sans');fonts.set(q('hAnsi'),'Oracle Sans')
        E.SubElement(rp,q('sz')).set(q('val'),'28' if heading else '22')
        if heading:E.SubElement(rp,q('b'))
    return p

def make_table(template,rows):
    # Recreate neutral table components; no customer sample content is imported.
    t=E.Element(q('tbl'));pr=E.SubElement(t,q('tblPr'))
    E.SubElement(pr,q('tblW'),{q('w'):'9700',q('type'):'dxa'})
    E.SubElement(pr,q('tblLayout'),{q('type'):'fixed'})
    margins=E.SubElement(pr,q('tblCellMar'))
    for side in ['top','left','bottom','right']:E.SubElement(margins,q(side),{q('w'):'110',q('type'):'dxa'})
    borders=E.SubElement(pr,q('tblBorders'))
    for side in ['top','left','bottom','right','insideH','insideV']:E.SubElement(borders,q(side),{q('val'):'single',q('sz'):'4',q('color'):'D9D9D9'})
    count=len(rows[0]);widths=[9700//count]*count
    if count==2:widths=[2100,7600]
    if count==4 and rows[0][0]=='Finding':widths=[2300,1800,1400,4200]
    grid=E.SubElement(t,q('tblGrid'))
    for width in widths:E.SubElement(grid,q('gridCol'),{q('w'):str(width)})
    ratings={'Critical':('9C2424','FFFFFF'),'Serious':('F5C08A','542800'),'Medium':('FFF0B3','594500'),'Low':('D9E9EF','214C5A')}
    for index,row in enumerate(rows):
        tr=E.SubElement(t,q('tr'));trpr=E.SubElement(tr,q('trPr'))
        if index==0:E.SubElement(trpr,q('tblHeader'))
        if max(map(len,row))<1200:E.SubElement(trpr,q('cantSplit'))
        for col,cell in enumerate(row):
            tc=E.SubElement(tr,q('tc'));cp=E.SubElement(tc,q('tcPr'))
            E.SubElement(cp,q('tcW'),{q('w'):str(widths[col]),q('type'):'dxa'})
            E.SubElement(cp,q('vAlign'),{q('val'):'top'})
            fill='2C5967' if index==0 else ('F1F4F5' if index%2 else 'FFFFFF');color='FFFFFF' if index==0 else '242424'
            if index and cell in ratings:fill,color=ratings[cell]
            E.SubElement(cp,q('shd'),{q('fill'):fill,q('val'):'clear'})
            para=E.SubElement(tc,q('p'));pp=E.SubElement(para,q('pPr'))
            E.SubElement(pp,q('spacing'),{q('before'):'0',q('after'):'50',q('line'):'240',q('lineRule'):'auto'})
            E.SubElement(pp,q('jc'),{q('val'):'left'})
            r=E.SubElement(para,q('r'));rp=E.SubElement(r,q('rPr'))
            E.SubElement(rp,q('rFonts'),{q('ascii'):'Oracle Sans',q('hAnsi'):'Oracle Sans'})
            E.SubElement(rp,q('sz'),{q('val'):'21'})
            E.SubElement(rp,q('color'),{q('val'):color})
            if index==0 or (count==2 and col==0) or cell in ratings:E.SubElement(rp,q('b'))
            E.SubElement(r,q('t')).text=cell
            set_text(para,cell)
    return t

def report_stem(target,revision):
    """Portable, target-specific names; timestamp and nonce prevent download collisions."""
    def slug(value,fallback):
        value=unicodedata.normalize('NFKD',str(value)).encode('ascii','ignore').decode()
        value=re.sub(r'[^A-Za-z0-9_-]+','-',value).strip('-_')[:72]
        return value or fallback
    target_slug=slug(target,'Target-'+hashlib.sha256(str(target).encode('utf8')).hexdigest()[:10])
    stamp=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    return f'{target_slug}_Cryptography-Security-Review_{stamp}_{slug(revision,"revision")}_{uuid.uuid4().hex[:8]}'

def generate(source,output,template,case_id,revision,date,subject="Repository Assessment",detail="Audit Findings",environment="Repository audit",target_name=None):
    output.mkdir(parents=True,exist_ok=False)
    raw=source.read_bytes();md=raw.decode('utf-8-sig'); parsed=blocks(md)
    target_name=target_name or (subject if subject!='Repository Assessment' else next((value for kind,value in parsed if kind=='h1'),source.stem))
    stem=report_stem(target_name,revision)
    with ZipFile(template) as z: parts={n:z.read(n) for n in z.namelist()}
    doc=E.fromstring(parts['word/document.xml']);body=doc.find(q('body'));old=list(body)
    cover=[copy.deepcopy(x) for x in old[:10]];sect=copy.deepcopy(old[-1])
    pbody=old[35]; headings={1:old[34],2:old[34],3:old[36]};table=old[38]
    cover_values=['Cryptography & Security Review',subject,detail,'CSS Post-Quantum Cryptography and Security Auditor','Technical assessment',date+'   Version '+revision+'   Case '+case_id]
    for p,s in zip(cover,cover_values):set_text(p,s)
    # Leave enough room for a generic title and multi-language subject without
    # spilling the cover status onto a second, otherwise empty page.
    for index,p in enumerate(cover[:3]):
        props=p.find(q('pPr'))
        spacing=props.find(q('spacing'))
        if spacing is None:spacing=E.SubElement(props,q('spacing'))
        spacing.set(q('before'),'3500' if index==0 else '0')
        spacing.set(q('after'),'120')
        for run in p.findall('.//'+q('r')):
            rp=run.find(q('rPr'))
            if rp is None:rp=E.SubElement(run,q('rPr'))
            for child in list(rp):
                if child.tag in {q('sz'),q('szCs')}:rp.remove(child)
            E.SubElement(rp,q('sz')).set(q('val'),'56' if index<2 else '48')
    set_text(cover[9],'Prepared for stakeholder review')
    for x in list(body):body.remove(x)
    for x in cover:body.append(x)
    semantic=[];nodes=[]
    for kind,value in parsed:
        if kind=='table':
            el=make_table(table,value);semantic.extend(c for row in value for c in row)
        else:
            el=paragraph(headings.get(int(kind[1:]),old[36]) if kind.startswith('h') else pbody,value,kind.startswith('h'))
            semantic.append(value)
        body.append(el);nodes.append(el)
    body.append(sect)
    actual=[]
    for el in nodes:
        if el.tag==q('tbl'):actual.extend(text(c) for c in el.xpath('./w:tr/w:tc',namespaces=NS))
        else:actual.append(text(el))
    normalize=lambda s:' '.join(s.split())
    if list(map(normalize,actual))!=list(map(normalize,semantic)):raise ValueError('Content integrity check failed')
    parts['word/document.xml']=E.tostring(doc,xml_declaration=True,encoding='UTF-8',standalone=True)
    replacements={'[Case ID]':case_id,'[Environment]':environment,'[Revision]':revision}
    for name in parts:
        if re.match(r'word/(header|footer)\d+\.xml$',name):
            root=E.fromstring(parts[name]);changed=False
            for t in root.xpath('//w:t',namespaces=NS):
                s=t.text or ''
                for a,b in replacements.items():s=s.replace(a,b)
                if s!=t.text:t.text=s;changed=True
            if changed:parts[name]=E.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True)
    settings=E.fromstring(parts['word/settings.xml']);u=settings.find(q('updateFields'))
    if u is None:u=E.SubElement(settings,q('updateFields'))
    u.set(q('val'),'true');parts['word/settings.xml']=E.tostring(settings,xml_declaration=True,encoding='UTF-8',standalone=True)
    core=E.fromstring(parts['docProps/core.xml'])
    for e in core:
        if E.QName(e).localname in ['creator','lastModifiedBy']:e.text='PQC Migrator'
        if E.QName(e).localname=='title':e.text=target_name+' Cryptography and Security Review'
    parts['docProps/core.xml']=E.tostring(core,xml_declaration=True,encoding='UTF-8',standalone=True)
    target=output/(stem+'.docx')
    markdown=output/(stem+'.md')
    with ZipFile(target,'x',ZIP_DEFLATED) as z:
        for n,b in parts.items():z.writestr(n,b)
    with markdown.open('xb') as f:f.write(raw)
    protected=[n for n in parts if n.startswith(('word/media/','word/theme/')) or n in ['word/styles.xml','word/numbering.xml','word/_rels/document.xml.rels']]
    with ZipFile(template) as z:assert all(z.read(n)==parts[n] for n in protected)
    manifest={'target_name':target_name,'docx':target.name,'markdown':markdown.name,'source_sha256':hashlib.sha256(raw).hexdigest(),'template_sha256':hashlib.sha256(template.read_bytes()).hexdigest(),'source_blocks':len(parsed),'semantic_items':len(semantic),'semantic_content_equal':True,'markdown_byte_identical':markdown.read_bytes()==raw,'preserved_parts':protected,'visual_qa':'PENDING','fields':'Page field retained; update requested on open; no stale TOC retained','limitations':'Template font declarations preserved; actual substitution must be recorded after rendering.'}
    (output/'CONTENT_INTEGRITY.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
    result={'docx':str(target),'markdown':str(markdown),'manifest':str(output/'CONTENT_INTEGRITY.json'),'semantic_items':len(semantic),'content_preserved':True}
    print(json.dumps(result))
    return result

def main():
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('--output',required=True,type=Path);p.add_argument('--template',type=Path,default=Path(__file__).resolve().parents[1]/'assets/rca-reference.docx');p.add_argument('--case-id',default='PQC-AUDIT');p.add_argument('--revision',default='r001');p.add_argument('--subject',default='Repository Assessment');p.add_argument('--detail',default='Audit Findings');p.add_argument('--environment',default='Repository audit');p.add_argument('--target-name',help='Repository or assessed application name for unique filenames');p.add_argument('--date',required=True,help='Explicit report date/time including timezone');a=p.parse_args()
    generate(a.source.resolve(),a.output.resolve(),a.template.resolve(),a.case_id,a.revision,a.date,a.subject,a.detail,a.environment,a.target_name)
if __name__=='__main__':main()
