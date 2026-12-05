import importlib.util,json,os,shutil,subprocess,tempfile,unittest
from pathlib import Path
BASE=Path(__file__).resolve().parents[1]
script=BASE/'plugins/pqc-migrator/skills/pqc-adf-security/scripts/adf_evidence.py'
spec=importlib.util.spec_from_file_location('evidence',script);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class Boundaries(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name)/'source';shutil.copytree(BASE/'tests/fixtures/adf-boundaries',self.root)
 def tearDown(self):self.tmp.cleanup()
 def test_faces_configuration_exact_lines(self):
  r=[x for x in m.collect(self.root)['records'] if x['kind']=='adf-context-param'];v={x['name']:x for x in r}
  self.assertEqual(v['oracle.adf.view.rich.automation.ENABLED']['value'],'FULL');self.assertEqual(v['oracle.adf.view.rich.security.FRAME_BUSTING']['line'],3)
  self.assertEqual(v['javax.faces.STATE_SAVING_METHOD']['value'],'server')
 def test_secret_and_unrecognized_values_not_exported(self):
  d=m.collect(self.root);self.assertNotIn('DO_NOT_EXPORT',json.dumps(d));self.assertNotIn('database.password',json.dumps(d))
  r=[x for x in d['records'] if x.get('name')=='org.apache.myfaces.trinidad.resource.DEBUG'];self.assertTrue(r[0]['value_redacted'])
 def test_origin_values_not_exported(self):
  r=[x for x in m.collect(self.root)['records'] if x.get('name')=='oracle.adf.view.ALLOWED_ORIGINS'];self.assertTrue(r[0]['value_redacted']);self.assertNotIn('value',r[0])
 def test_sql_java_call_spec_skips_comments_preserves_line(self):
  r=[x for x in m.collect(self.root)['records'] if x['kind']=='sql-java-call-spec'];self.assertEqual(len(r),1);self.assertEqual(r[0]['line'],4);self.assertEqual(r[0]['java_target'],'example.CryptoBridge.sign')
 def test_oracle_crypto_is_candidate_not_verdict(self):
  r=[x for x in m.collect(self.root)['records'] if x['kind']=='oracle-crypto-api'];self.assertEqual(len(r),1);self.assertEqual(r[0]['line'],3);self.assertIn('unverified',r[0]['interpretation'])
 def test_classical_signature_scanner_detection(self):
  scanner=BASE/'plugins/pqc-migrator/skills/pqc-audit/scripts/pqc.mjs';out=Path(self.tmp.name)/'scan'
  run=subprocess.run(['node',str(scanner),'scan',str(self.root),'--out',str(out)],capture_output=True,text=True,env={**os.environ,'GIT_CEILING_DIRECTORIES':self.tmp.name});self.assertEqual(run.returncode,0,run.stderr)
  findings=json.loads((out/'findings.json').read_text())['findings'];self.assertTrue(any(x['file']=='CryptoBridge.java' and x['line']==5 and x['rule']=='weak-hash' for x in findings));self.assertFalse(any(x['file']=='deployment.yaml' for x in findings))
 def test_register_is_pinned_and_adf_scoped(self):
  d=json.loads((script.parents[1]/'references/source-register.json').read_text());ids=[x['id'] for x in d['sources']];self.assertEqual(len(ids),len(set(ids)))
  for x in d['sources']:
   for k in ['url','status','scope','contribution','limitations','review_date']:self.assertTrue(x[k])
   self.assertTrue(x['url'].startswith('https://'))
   if x['kind']=='repository':self.assertRegex(x['revision'],r'^[0-9a-f]{40}$')
  self.assertNotIn('OIMUtilities',json.dumps(d));self.assertIn('ADF',d['scope']);self.assertIn('UPSTREAM-PQC',ids)
 def test_prior_scanner_and_source_preserved(self):
  before={p.relative_to(self.root).as_posix():p.read_bytes() for p in self.root.rglob('*') if p.is_file()};m.collect(self.root)
  self.assertEqual(before,{p.relative_to(self.root).as_posix():p.read_bytes() for p in self.root.rglob('*') if p.is_file()})
if __name__=='__main__':unittest.main()
