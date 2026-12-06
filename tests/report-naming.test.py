import importlib.util,json,tempfile,unittest,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
script=ROOT/'plugins/pqc-migrator/scripts/format_report.py'
spec=importlib.util.spec_from_file_location('fmt',script);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class Names(unittest.TestCase):
 def test_targets_repeated_runs_and_existing_output(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d);src=p/'source.md';src.write_text('# Full source review\n\nAll findings retained.\n',encoding='utf8')
   paths=[]
   for i,target in enumerate(['WebGoat','Apps Cloud UI Kit','WebGoat','Java and Rust']):
    result=m.generate(src,p/str(i),script.parents[1]/'assets/rca-reference.docx','TEST','r001','6 December 2026 Asia/Dubai',target_name=target)
    doc=Path(result['docx']);md=Path(result['markdown']);paths.append(doc.name)
    self.assertTrue(doc.name.startswith(target.replace(' ','-')+'_'))
    self.assertEqual(doc.stem,md.stem);self.assertEqual(md.read_bytes(),src.read_bytes())
    self.assertEqual(json.loads(Path(result['manifest']).read_text())['docx'],doc.name)
   self.assertEqual(len(set(paths)),4)
   before=(p/'0'/paths[0]).read_bytes()
   with self.assertRaises(FileExistsError):m.generate(src,p/'0',script.parents[1]/'assets/rca-reference.docx','TEST','r001','6 December 2026',target_name='WebGoat')
   self.assertEqual(before,(p/'0'/paths[0]).read_bytes())
 def test_filename_sanitization(self):
  for name in ['../../escape','CON','A:B?C*D','日本語','x'*300,'https://github.com/org/repo/tree/main']:
   stem=m.report_stem(name,'../../r:1')
   self.assertNotRegex(stem,r'[<>:"/\\|?*]');self.assertLess(len(stem),160)
   self.assertRegex(stem,r'_[0-9]{8}T[0-9]{12}Z_[A-Za-z0-9-]+_[a-f0-9]{8}$');self.assertNotEqual(stem,m.report_stem(name,'../../r:1'))
if __name__=='__main__':unittest.main()
