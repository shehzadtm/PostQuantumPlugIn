import importlib.util, tempfile, unittest
from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
script=Path(__file__).resolve().parents[1]/'plugins/pqc-migrator/scripts/format_report.py'
spec=importlib.util.spec_from_file_location('formatter',script);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
template=script.parents[1]/'assets/rca-reference.docx'
class Reports(unittest.TestCase):
 def test_full_content_and_assets(self):
  root=Path(__file__).resolve().parents[1]/'test-output';root.mkdir(exist_ok=True)
  with tempfile.TemporaryDirectory(dir=root) as d:
   p=Path(d);src=p/'source.md';src.write_text('# Full audit\n\nDo not drop **HIGH** risk, 21 findings or caveats.\n\n| Count | Status |\n|---|---|\n|21|Not validated|\n\n1. Keep every action.\n\n```java\nline one\nline two\n```\n\n[Evidence](https://example.com/evidence)\n',encoding='utf-8')
   m.generate(src,p/'out',template,'TEST','r001','2026-12-05 UTC')
   self.assertEqual(src.read_bytes(),(p/'out/PQC_Audit_Report.md').read_bytes())
   with ZipFile(p/'out/PQC_Audit_Report.docx') as z,ZipFile(template) as ref:
    xml=E.fromstring(z.read('word/document.xml'));self.assertEqual(len(xml.xpath('//w:sectPr',namespaces=m.NS)),2)
    self.assertIn('Not validated',m.text(xml));self.assertIn('line one\nline two',m.text(xml));self.assertIn('https://example.com/evidence',m.text(xml))
    for n in ref.namelist():
     if n.startswith(('word/media/','word/theme/')) or n=='word/styles.xml':self.assertEqual(z.read(n),ref.read(n))
   with self.assertRaises(FileExistsError):m.generate(src,p/'out',template,'TEST','r001','2026-12-05 UTC')
 def test_readable_rating_tables_and_hyperlinks(self):
  table=m.make_table(None,[['Item','Details'],['Severity','Serious'],['Correction','Keep all text and validate before deployment.']])
  self.assertEqual(len(table.xpath('./w:tr/w:trPr/w:tblHeader',namespaces=m.NS)),1)
  self.assertIn('F5C08A',table.xpath('.//w:shd/@w:fill',namespaces=m.NS))
  self.assertEqual(table.xpath('./w:tblGrid/w:gridCol/@w:w',namespaces=m.NS),['2100','7600'])
  p=E.Element(m.q('p'));m.set_text(p,'Evidence https://example.com/source#L12 remains visible')
  self.assertIn('HYPERLINK',p.xpath('./w:fldSimple/@w:instr',namespaces=m.NS)[0]);self.assertIn('https://example.com/source#L12',m.text(p))
 def test_no_silent_html_or_image_loss(self):
  for s in ['<table>text</table>','![diagram](test.png)']:
   with self.assertRaises(ValueError):m.blocks(s)
 def test_bad_tables_rejected(self):
  with self.assertRaises(ValueError):m.blocks('|A|B|\n|---|---|\n|one|')
if __name__=='__main__':unittest.main()
