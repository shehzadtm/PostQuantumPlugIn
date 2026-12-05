import importlib.util,json,tempfile,unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location('adf_evidence',Path(__file__).resolve().parents[1]/'plugins/pqc-migrator/skills/pqc-adf-security/scripts/adf_evidence.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class EvidenceTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name)
 def tearDown(self):self.tmp.cleanup()
 def write(self,n,s):p=self.root/n;p.write_text(s,encoding='utf8');return p
 def test_dtd_bc_and_bind_line(self):
  self.write('OrderVO.xml','<!DOCTYPE ViewObject SYSTEM "http://127.0.0.1:1/never-fetch.dtd">\n<ViewObject Name="OrderVO">\n<SQLQuery>select * from orders where owner_id=:owner</SQLQuery>\n</ViewObject>')
  d=m.collect(self.root);self.assertEqual(d['coverage_issues'],[])
  sql=next(x for x in d['records'] if x['kind']=='SQLQuery');self.assertEqual(sql['line'],3);self.assertEqual(sql['bind_names'],['owner'])
  self.assertEqual(d['external_dtd_not_loaded'],['OrderVO.xml'])
 def test_namespace_grant_role_and_secret_redaction(self):
  self.write('jazn-data.xml','<j:jazn-data xmlns:j="urn:test">\n<j:credentials>DO_NOT_EXPORT_SECRET</j:credentials>\n<j:app-role><j:name>Employee</j:name><j:members><j:member><j:name>Staff</j:name></j:member></j:members></j:app-role>\n<j:grant><j:grantee><j:principals><j:principal><j:name>Employee</j:name></j:principal></j:principals></j:grantee>\n<j:permissions><j:permission><j:class>TaskFlowPermission</j:class><j:name>/flows/orders.xml#orders</j:name><j:actions>view</j:actions></j:permission></j:permissions></j:grant>\n</j:jazn-data>')
  d=m.collect(self.root);self.assertEqual(d['policy_grants'][0]['line'],5);self.assertEqual(d['policy_grants'][0]['operation'],'view');self.assertEqual(d['application_roles'][0]['members'][0]['name'],'Staff');self.assertNotIn('DO_NOT_EXPORT_SECRET',json.dumps(d))
 def test_entity_never_resolved(self):
  secret=self.write('secret.txt','EXTERNAL_SECRET')
  self.write('bad.xml',f'<!DOCTYPE root [<!ENTITY x SYSTEM "{secret.as_uri()}">]><root><method>&x;</method></root>')
  d=m.collect(self.root);self.assertEqual(len(d['coverage_issues']),1);self.assertEqual(d['records'],[]);self.assertNotIn('EXTERNAL_SECRET',json.dumps(d))
 def test_malformed_not_silent(self):
  self.write('broken.xml','<root><grant></root>');d=m.collect(self.root);self.assertEqual(len(d['coverage_issues']),1);self.assertIn('line',d['coverage_issues'][0])
 def test_comment_not_a_policy(self):
  self.write('comment.xml','<root><!-- <grant><permission/></grant> --></root>');self.assertEqual(m.collect(self.root)['policy_grants'],[])
 def test_boundary_and_line_validation(self):
  self.write('Action.java','class Action {}\n')
  f={k:'review required' for k in ['id','role','resource','operation','entry_point','server_check','data_access','impact','correction','justification','validation','rollback']}
  f.update(severity='Medium',severity_basis='Synthetic test rating',source_repository='https://github.com/example/sample',source_revision='a'*40,category='security',status='insufficient evidence',fix_status='proposed',evidence=[{'file':'Action.java','line':1}],references=[{'url':'https://example.org/spec','version':'1','section':'A'}])
  self.assertEqual(m.validate_findings([f],self.root),[])
  f['evidence'][0]['line']=2;self.assertTrue(m.validate_findings([f],self.root))
  f['evidence'][0]={'file':'../outside.java','line':1};self.assertTrue(m.validate_findings([f],self.root))
 def test_required_correction_reference_status(self):
  self.write('Action.java','class Action {}\n');e=m.validate_findings([{'status':'PASS','category':'pqc'}],self.root)
  self.assertIn('finding 1: missing correction',e);self.assertIn('finding 1: invalid evidence status',e)
 def test_missing_binary_line_is_not_invented(self):
  p=self.root/'test.jks';p.write_bytes(b'opaque artifact')
  f={k:'review required' for k in ['id','role','resource','operation','entry_point','server_check','data_access','impact','correction','justification','validation','rollback']}
  f.update(severity='Medium',severity_basis='Synthetic test rating',source_repository='https://github.com/example/sample',source_revision='a'*40,category='cryptography-pqc',status='insufficient evidence',fix_status='blocked',evidence=[{'file':'test.jks','kind':'binary','sha256':m.hashlib.sha256(p.read_bytes()).hexdigest()}],references=[{'url':'https://example.org/spec','version':'1','section':'A'}])
  self.assertEqual(m.validate_findings([f],self.root),[]);f['evidence'][0]['line']=0;self.assertTrue(m.validate_findings([f],self.root))
if __name__=='__main__':unittest.main()