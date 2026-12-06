#!/usr/bin/env python3
"""Offline scanner-to-CSS report adapter; preserves inventory and proposed tasks.

Records are explicitly pattern assessments. This adapter does not invent a manual
authorization trace or runtime validation. Use tabulate_findings for analyst records.
"""
import argparse, hashlib, json, re
from pathlib import Path
from tabulate_findings import build

def convert(scan_dir, source_root):
    data=json.loads((scan_dir/'findings.json').read_text(encoding='utf8'))
    rules={r['id']:r for r in data['rules']}
    refs=json.loads((Path(__file__).parents[1]/'skills/pqc-audit/references/crypto-sources.json').read_text(encoding='utf8'))['sources']
    output=[]
    for t in data['tasks']:
        rule=rules[t['rule']]
        unknown='Not established by lexical scan; trace the relevant entry, server check and data access before an exposure conclusion.'
        f=dict(id=t['id'],category='cryptography-pqc',severity={'critical':'Critical','high':'Serious','medium':'Medium','low':'Low'}[t['severity']],severity_basis=rule.get('severityBasis','')+' Scanner severity '+t['severity']+' for '+rule['title']+'. Pattern-based triage priority; deployment impact and reachability require review.',status='confirmed in source (pattern only); runtime verification needed',fix_status='Proposed only; source unchanged',role='Not established by scanner',resource=t['file']+' — '+rule['title'],operation='Cryptographic use requires purpose classification',entry_point=unknown,server_check=unknown,data_access=unknown,impact='The cited pattern is present. Test/example scope does not demonstrate production exposure. RSA use alone does not establish encryption or harvest-now-decrypt-later risk.',correction=rule.get('fix','See bundled task record and review method.'),justification='Bundled cryptographic guidance supports algorithm, mode, key-management and migration review; applicability must be checked against the operation and runtime.',validation='Review cited lines and callers; implement only when authorized; run functional, compatibility and negative tests plus scanner validation. No application runtime test performed by this adapter.',rollback='Keep original source and baseline; use a reversible patch and versioned ciphertext/key migration plan. No change applied.',source_repository='local-only',source_revision='File SHA256 values below',evidence=[{'file':t['file'],'line':l['line']} for l in t['locations']],references=[{k:r[k] for k in ('url','version','section')} for r in refs if r['id'] in (('CHROME-P256-2026','GTS-2026-12') if t['rule'] in ('ec-p256-policy','ec-p256-ca') else ('NIST-203',) if t['rule'] == 'rsa' else ('OWASP-CRYPTO',))],scanner_rule=t['rule'],scanner_scope=t['scope'],scanner_occurrences=len(t['locations']),redacted_contexts=[l['context'] for l in t['locations']])
        p=source_root/t['file']
        if p.is_file():f['source_sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
        output.append(f)
    context='## Raw scanner report (all observations)\n\n'+(scan_dir/'report.md').read_text(encoding='utf8')+'\n\n## Complete proposed scanner tasks\n\n'+(scan_dir/'tasks.md').read_text(encoding='utf8')
    context=re.sub(r'<!--([\s\S]*?)-->',lambda m:'Scanner annotation: '+m[1].strip(),context)
    return data,output,context

def main():
    ap=argparse.ArgumentParser();ap.add_argument('scan',type=Path);ap.add_argument('--source',required=True,type=Path);ap.add_argument('--output',required=True,type=Path);ap.add_argument('--title',default='Cryptography and Security Source Review');a=ap.parse_args()
    data,findings,context=convert(a.scan,a.source)
    provenance={'sources':[{'original_url':'Not provided (local-only source)','repository':'local-only','revision':'File SHA256 values in finding records','folder':str(a.source.resolve())}],'review_date':data['date'],'environment':'Offline bundled plugin; Node scanner and Python CSS report adapter','checks':f"Rules v{data['rulesVersion']}; {data['filesScanned']} files; {len(data['findings'])} observations; {len(findings)} remediation tasks. Scope selection: {data.get('requestedScope','auto')}",'test_evidence':str(a.scan.resolve()),'runtime_status':'Not performed. Static findings are not runtime exploit verification.'}
    a.output.mkdir(parents=True,exist_ok=False)
    (a.output/'findings-pattern-assessed.json').write_text(json.dumps(findings,indent=2),encoding='utf8')
    (a.output/'provenance.json').write_text(json.dumps(provenance,indent=2),encoding='utf8')
    (a.output/'Audit.md').write_text(build(findings,context,a.title,data['date'],provenance),encoding='utf8')
    print(f'Created complete CSS report: {a.output}/Audit.md')
if __name__=='__main__':main()
