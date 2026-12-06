#!/usr/bin/env python3
"""Build an unabridged tabular review from validated finding records and context."""
import argparse,json
from pathlib import Path
from urllib.parse import quote
RATINGS=('Critical','Serious','Medium','Low')
LABELS={'category':'Category','severity':'Severity','severity_basis':'Severity justification','status':'Evidence status','fix_status':'Correction status','role':'Affected role','resource':'Resource','operation':'Operation','entry_point':'Entry point','server_check':'Server-side check','data_access':'Data access','impact':'Impact and limitations','correction':'Proposed correction','justification':'Best-practice justification','validation':'Validation and acceptance','rollback':'Rollback'}
def cell(v):return str(v).replace('|',r'\|').replace('\r',' ').replace('\n',' ')
def table(rows):return '\n'.join(['| '+' | '.join(cell(v) for v in rows[0])+' |','| '+' | '.join('---' for _ in rows[0])+' |']+['| '+' | '.join(cell(v) for v in row)+' |' for row in rows[1:]])+'\n'
def build(findings,context,title,date,provenance=None):
 if not isinstance(findings,list):raise ValueError('Findings must be an array')
 ids=set()
 for f in findings:
  required=set(LABELS)|{'id','source_repository','source_revision','evidence','references'}
  if not isinstance(f,dict) or not required.issubset(f):raise ValueError('Finding lacks required evidence or correction fields')
  if f['id'] in ids:raise ValueError('Duplicate finding ID')
  ids.add(f['id'])
  if f['severity'] not in RATINGS:raise ValueError('Severity must be Critical, Serious, Medium or Low')
  if any(not f[k] for k in required):raise ValueError('Empty required finding field')
 provenance = provenance or {}
 if not isinstance(provenance,dict):raise ValueError('Provenance must be an object')
 sources = provenance.get('sources') or [{'repository':repo,'revision':rev,'folder':'Not recorded'} for repo,rev in sorted({(f['source_repository'],f['source_revision']) for f in findings})]
 provenance_rows=[['Item','Details']]
 for source in sources:
  provenance_rows += [['Original Git URL (primary source)',source.get('original_url') or source.get('repository') or 'Not provided (local-only source)'],['Reviewed revision',source.get('revision','Not recorded')],['Local scan folder (secondary)',source.get('folder','Not recorded')]]
 if not sources:provenance_rows.append(['Source scope','Not recorded; supply provenance even when there are no findings'])
 for key,label in [('review_date','Review date'),('environment','Analysis and test environment'),('checks','Checks performed'),('test_evidence','Test evidence'),('runtime_status','Application runtime verification')]:
  provenance_rows.append([label,provenance.get(key,'Not recorded')])
 lines=['# '+title,'','## Source and test provenance','',table(provenance_rows),'## 1 Document control','',table([['Item','Details'],['Report date',date],['Plugin','CSS Post-Quantum Cryptography & Application Security Auditor 0.6.0'],['Assessment','Source review; runtime validation is separate'],['Review status','Prepared for stakeholder review; not vendor certification']]),'## 2 Executive overview','',f'This review records {len(findings)} findings or verification gaps. Cryptography and post-quantum readiness come first, followed by security and other practices. Severity describes assessed impact; evidence status describes what has been established. Proposed corrections have not been applied unless explicitly marked otherwise.','',table([list(RATINGS),[sum(f['severity']==r for f in findings) for r in RATINGS]]),'## 3 Scope and rating legend','','The detailed source scope, pinned revisions, coverage exclusions and prior assessment context are preserved in section 6. A zero-match scan is not proof of quantum safety or security.','',table([['Rating','Meaning'],['Critical','Immediate severe impact supported by evidence, or explicitly labelled Critical policy priority; state which basis applies.'],['Serious','Substantial impact or a major release gate; state any deployment/exposure conditions.'],['Medium','Material weakness or verification gap with bounded or unconfirmed exposure.'],['Low','Limited-impact improvement or defense-in-depth issue.']]),'Original scanner High maps to Serious and Moderate/Medium maps to Medium for presentation only. Preserve original scanner labels in raw evidence. Manual ratings require a written justification; do not derive severity from missing evidence alone.','','## 4 Findings and proposed corrections','',table([['Finding','Category','Rating','Proposed correction']]+[[f['id']+' '+f['resource'],{'cryptography-pqc':'Cryptography / PQC','security':'Security','other-practices':'Other practices'}.get(f['category'],f['category']),f['severity'],f['correction']] for f in findings]),'## 5 Detailed finding records','']
 for f in findings:
  lines += ['### '+f['id']+' '+f['resource'],'']
  rows=[['Item','Details']]+[[label,f[k]] for k,label in LABELS.items()]
  rows += [['Repository',f['source_repository']],['Source revision',f['source_revision']]]
  for i,e in enumerate(f['evidence'],1):
   if e.get('kind')=='binary':detail=e['file']+' SHA256 '+e['sha256']
   else:
    if f['source_repository'].startswith('https://github.com/'):
     url=f['source_repository'].rstrip('/')+'/blob/'+f['source_revision']+'/'+quote(e['file'],safe='/')+'#L'+str(e['line']);detail='['+e['file']+' line '+str(e['line'])+']('+url+')'
    else:detail=e['file']+' line '+str(e['line'])+' (local source; see provenance and file hash)'
   if e.get('element'):detail+=' XML element '+e['element']
   rows.append(['Evidence '+str(i),detail])
  for i,r in enumerate(f['references'],1):rows.append(['Reference '+str(i),'['+r['version']+' '+r['section']+']('+r['url']+')'])
  for k in f:
   if k not in set(LABELS)|{'id','source_repository','source_revision','evidence','references'}:rows.append([k,json.dumps(f[k],ensure_ascii=False) if not isinstance(f[k],str) else f[k]])
  lines += [table(rows),'']
 lines += ['## 6 Complete supporting assessment context','','The following context is retained in full. Historical versions and findings are labelled in the source assessment and are not additional findings in the current count.','',context]
 return '\n'.join(lines)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('findings',type=Path);ap.add_argument('--context',required=True,type=Path);ap.add_argument('--output',required=True,type=Path);ap.add_argument('--title',required=True);ap.add_argument('--date',required=True);ap.add_argument('--provenance',type=Path);a=ap.parse_args()
 result=build(json.loads(a.findings.read_text(encoding='utf-8-sig')),a.context.read_text(encoding='utf-8-sig'),a.title,a.date,json.loads(a.provenance.read_text(encoding='utf-8-sig')) if a.provenance else None)
 a.output.parent.mkdir(parents=True,exist_ok=True)
 with a.output.open('x',encoding='utf8') as f:f.write(result)
 print('Tabulated all findings and retained complete context: '+str(a.output))
if __name__=='__main__':main()
