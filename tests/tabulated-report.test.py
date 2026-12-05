import copy,importlib.util,unittest
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'plugins/pqc-migrator/scripts/tabulate_findings.py'
s=importlib.util.spec_from_file_location('tabulator',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Tables(unittest.TestCase):
 def fixture(self):
  f={k:'Full text '+k for k in m.LABELS};f.update(id='ADF-01',severity='Serious',source_repository='https://github.com/example/adf',source_revision='a'*40,evidence=[{'file':'View/Action.java','line':12}],references=[{'url':'https://example.com/guide','version':'12.2.1.4','section':'Access rules'}]);return f
 def test_full_fields_context_and_source_lines(self):
  f=self.fixture();f['extra_note']='Retain additional explanation';context='Original full context with 99 findings and every caveat.';out=m.build([f],context,'ADF assessment','5 December 2026')
  for k in m.LABELS:self.assertIn(f[k],out)
  self.assertIn('#L12',out);self.assertIn('Retain additional explanation',out);self.assertTrue(out.endswith(context));self.assertIn('| 0 | 1 | 0 | 0 |',out)
 def test_rejects_missing_and_invalid_severity(self):
  f=self.fixture();f['severity']='High'
  with self.assertRaises(ValueError):m.build([f],'','T','D')
  del f['correction']
  with self.assertRaises(ValueError):m.build([f],'','T','D')
 def test_duplicate_ids_rejected(self):
  f=self.fixture()
  with self.assertRaises(ValueError):m.build([f,copy.deepcopy(f)],'','T','D')
 def test_cells_escape_pipes_without_loss(self):
  self.assertEqual(m.cell('a|b'),'a\\|b')
 def test_provenance_precedes_findings_and_preserves_zero_finding_sources(self):
  provenance={'sources':[{'repository':'https://example.com/clean','revision':'b'*40,'folder':'audit-targets/clean'}],'environment':'Windows source review','checks':'Static only','runtime_status':'Not tested'}
  out=m.build([],'full context','Review','D',provenance)
  self.assertLess(out.index('Source and test provenance'),out.index('Executive overview'))
  for value in ['https://example.com/clean','b'*40,'audit-targets/clean','Windows source review','Not tested']:self.assertIn(value,out)
 def test_missing_provenance_is_not_a_test_pass(self):
  out=m.build([self.fixture()],'','Review','D')
  self.assertIn('| Application runtime verification | Not recorded |',out)
  self.assertIn('https://github.com/example/adf',out.split('## 1 Document control')[0])
 def test_original_branch_url_is_primary_and_file_links_remain_pinned(self):
  url='https://github.com/example/adf/tree/feature/security/subdir'
  provenance={'sources':[{'original_url':url,'repository':'https://github.com/example/adf','revision':'a'*40,'folder':'local/adf'}]}
  out=m.build([self.fixture()],'','Review','D',provenance)
  self.assertIn('| Original Git URL (primary source) | '+url+' |',out)
  self.assertLess(out.index(url),out.index('local/adf'))
  self.assertIn('/blob/'+('a'*40)+'/View/Action.java#L12',out)
  self.assertNotIn('/tree/feature/security/subdir/blob/',out)
 def test_local_only_source_does_not_invent_git_url(self):
  out=m.build([],'','Review','D',{'sources':[{'folder':'local/project'}]})
  self.assertIn('Not provided (local-only source)',out)
  self.assertIn('| Local scan folder (secondary) | local/project |',out)
if __name__=='__main__':unittest.main()
