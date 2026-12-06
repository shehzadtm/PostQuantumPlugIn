"""Verify scanner coverage against explicit source-line expectations, without external scanners."""
import argparse,json,subprocess,shutil,os,hashlib
from pathlib import Path
ap=argparse.ArgumentParser();ap.add_argument('--plugin',required=True,type=Path);ap.add_argument('--output',required=True,type=Path);ap.add_argument('--runtime',action='store_true');a=ap.parse_args()
here=Path(__file__).resolve().parent;out=a.output.resolve();out.mkdir(parents=True,exist_ok=False)
target=out/'source';target.mkdir()
for name in ['runtime','pattern-fixtures']:shutil.copytree(here/name,target/name)
scanner=a.plugin.resolve()/'skills/pqc-audit/scripts/pqc.mjs'
env={**os.environ,'GIT_CEILING_DIRECTORIES':str(out)}
scan=subprocess.run(['node',str(scanner),'scan',str(target),'--out',str(out/'scan'),'--scope','test'],capture_output=True,text=True,env=env)
(out/'scan-command.txt').write_text(scan.stdout+scan.stderr,encoding='utf8');assert scan.returncode==0
data=json.loads((out/'scan/findings.json').read_text(encoding='utf8'));rules={r['id']:r for r in data['rules']}
cases=json.loads((here/'expected-cases.json').read_text(encoding='utf8'));results=[]
for case in cases:
 found=sorted({f['rule'] for f in data['findings'] if f['file']==case['file'] and f['line']==case['line']})
 missing=sorted(set(case['expected'])-set(found));unexpected=sorted(set(case['forbidden'])&set(found))
 state='LIMITATION' if case['kind']=='limitation' else 'FAIL' if missing or unexpected else 'PASS'
 if 'ec-p256-policy' in found:assert rules['ec-p256-policy']['severity']=='critical'
 results.append({**case,'actual':found,'missing':missing,'forbidden_matches':unexpected,'result':state})
validation=subprocess.run(['node',str(scanner),'validate',str(target),'--out',str(out/'scan')],capture_output=True,text=True,env=env)
(out/'validation-command.txt').write_text(validation.stdout+validation.stderr,encoding='utf8');assert validation.returncode==1
runtime=[]
if a.runtime:
 classes=out/'classes';classes.mkdir()
 for cls,release in [('EccRuntimeDemo','8'),('ModernEccRuntimeDemo','17')]:
  for cmd in [['javac','--release',release,'-d',str(classes),str(target/'runtime'/(cls+'.java'))],['java','-cp',str(classes),cls]]:
   proc=subprocess.run(cmd,capture_output=True,text=True);runtime.append(dict(command=cmd,exit_code=proc.returncode,stdout=proc.stdout,stderr=proc.stderr));assert proc.returncode==0,proc.stderr
 (out/'runtime-evidence.json').write_text(json.dumps(runtime,indent=2),encoding='utf8')
result=dict(plugin_version=json.loads((a.plugin/'.codex-plugin/plugin.json').read_text(encoding='utf8'))['version'],rules_version=data['rulesVersion'],scanner_sha256=hashlib.sha256(scanner.read_bytes()).hexdigest(),source_files=3,observations=len(data['findings']),scanner_tasks=len(data['tasks']),cases=len(results),passed=sum(r['result']=='PASS' for r in results),failed=sum(r['result']=='FAIL' for r in results),limitations=sum(r['result']=='LIMITATION' for r in results),runtime_executed=bool(runtime),results=results)
(out/'coverage-results.json').write_text(json.dumps(result,indent=2),encoding='utf8')
print(json.dumps({k:v for k,v in result.items() if k!='results'}))
for r in results:
 if r['result']=='FAIL':print(r['id'],r['label'],'missing',','.join(r['missing']),'forbidden',','.join(r['forbidden_matches']))
raise SystemExit(1 if result['failed'] else 0)
