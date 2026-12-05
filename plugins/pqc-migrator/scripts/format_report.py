#!/usr/bin/env python3
"""Apply the bundled FMW visual template without summarizing Markdown content."""
import argparse, copy, hashlib, json, re, shutil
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
    return re.sub(r'\*\*([^*]+)\*\*',r'\1',s).replace('`','')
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
        r=E.SubElement(p,q('r'))
        if rpr is not None:r.append(copy.deepcopy(rpr))
        if n:E.SubElement(r,q('br'))
        t=E.SubElement(r,q('t'));t.set('{http://www.w3.org/XML/1998/namespace}space','preserve');t.text=line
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
    return p

def make_table(template,rows):
    t=copy.deepcopy(template); trs=t.findall(q('tr')); header,body=trs[0],trs[1]
    for tr in trs:t.remove(tr)
    grid=t.find(q('tblGrid'))
    for c in list(grid):grid.remove(c)
    width=9700; count=len(rows[0]); widths=[width//count]*count
    if count==4:widths=[2400,3300,2000,2000]
    for w in widths:E.SubElement(grid,q('gridCol')).set(q('w'),str(w))
    for row_idx,row in enumerate(rows):
        tr=copy.deepcopy(header if row_idx==0 else body)
        cells=tr.findall(q('tc')); prototype=cells[0]
        for c in cells:tr.remove(c)
        trpr=tr.find(q('trPr'))
        if trpr is None:trpr=E.SubElement(tr,q('trPr'))
        for c in list(trpr):
            if c.tag in [q('trHeight'),q('cantSplit')]:trpr.remove(c)
        if row_idx==0 and trpr.find(q('tblHeader')) is None:E.SubElement(trpr,q('tblHeader'))
        for idx,cell in enumerate(row):
            tc=copy.deepcopy(prototype);pr=tc.find(q('tcPr'))
            if pr is not None:
                w=pr.find(q('tcW'))
                if w is not None:w.set(q('w'),str(widths[idx]))
            paras=tc.findall(q('p'));p=paras[0]
            for c in list(tc):
                if c.tag!=q('tcPr'):tc.remove(c)
            tc.append(set_text(p,cell));tr.append(tc)
        t.append(tr)
    return t

def generate(source,output,template,case_id,revision,date,subject="Repository Assessment",detail="Audit Findings",environment="Repository audit"):
    output.mkdir(parents=True,exist_ok=False)
    raw=source.read_bytes();md=raw.decode('utf-8-sig'); parsed=blocks(md)
    with ZipFile(template) as z: parts={n:z.read(n) for n in z.namelist()}
    doc=E.fromstring(parts['word/document.xml']);body=doc.find(q('body'));old=list(body)
    cover=[copy.deepcopy(x) for x in old[:10]];sect=copy.deepcopy(old[-1])
    pbody=old[35]; headings={1:old[34],2:old[34],3:old[36]};table=old[38]
    cover_values=['PQC Audit Report',subject,detail,'PQC Migrator','Technical assessment',date+'   Version '+revision+'   Case '+case_id]
    for p,s in zip(cover,cover_values):set_text(p,s)
    set_text(cover[9],'Draft and unreviewed')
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
        if E.QName(e).localname=='title':e.text='PQC Audit Report'
    parts['docProps/core.xml']=E.tostring(core,xml_declaration=True,encoding='UTF-8',standalone=True)
    target=output/'PQC_Audit_Report.docx'
    with ZipFile(target,'w',ZIP_DEFLATED) as z:
        for n,b in parts.items():z.writestr(n,b)
    shutil.copyfile(source,output/'PQC_Audit_Report.md')
    protected=[n for n in parts if n.startswith(('word/media/','word/theme/')) or n in ['word/styles.xml','word/numbering.xml','word/_rels/document.xml.rels']]
    with ZipFile(template) as z:assert all(z.read(n)==parts[n] for n in protected)
    manifest={'source_sha256':hashlib.sha256(raw).hexdigest(),'template_sha256':hashlib.sha256(template.read_bytes()).hexdigest(),'source_blocks':len(parsed),'semantic_items':len(semantic),'semantic_content_equal':True,'markdown_byte_identical':(output/'PQC_Audit_Report.md').read_bytes()==raw,'preserved_parts':protected,'visual_qa':'PENDING','fields':'Page field retained; update requested on open; no stale TOC retained','limitations':'Template font declarations preserved; actual substitution must be recorded after rendering.'}
    (output/'CONTENT_INTEGRITY.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
    print(json.dumps({'docx':str(target),'semantic_items':len(semantic),'content_preserved':True}))

def main():
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('--output',required=True,type=Path);p.add_argument('--template',type=Path,default=Path(__file__).resolve().parents[1]/'assets/rca-reference.docx');p.add_argument('--case-id',default='PQC-AUDIT');p.add_argument('--revision',default='r001');p.add_argument('--subject',default='Repository Assessment');p.add_argument('--detail',default='Audit Findings');p.add_argument('--environment',default='Repository audit');p.add_argument('--date',required=True,help='Explicit report date/time including timezone');a=p.parse_args()
    generate(a.source.resolve(),a.output.resolve(),a.template.resolve(),a.case_id,a.revision,a.date,a.subject,a.detail,a.environment)
if __name__=='__main__':main()
