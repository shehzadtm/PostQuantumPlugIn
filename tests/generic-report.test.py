import importlib.util, json, subprocess, tempfile, unittest, os
from pathlib import Path
from zipfile import ZipFile
from lxml import etree
ROOT=Path(__file__).resolve().parents[1]
SCRIPTS=ROOT/'plugins/pqc-migrator/scripts'
def module(name):
    spec=importlib.util.spec_from_file_location(name,SCRIPTS/(name+'.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
import sys
sys.path.insert(0,str(SCRIPTS))
adapter=module('scanner_report');formatter=module('format_report')
class GenericReport(unittest.TestCase):
    def test_local_scanner_report_preserves_tasks_lines_and_redacts_keys(self):
        with tempfile.TemporaryDirectory(dir=ROOT/'test-output') as tmp:
            p=Path(tmp);src=p/'source';src.mkdir();(src/'demo.rs').write_text('const DES_KEY: &[u8; 8] = b"ShortKey";\nlet c = Cipher::des_ecb();\n',encoding='utf8')
            subprocess.run(['node',str(ROOT/'plugins/pqc-migrator/skills/pqc-audit/scripts/pqc.mjs'),'scan',str(src),'--scope','test'],check=True,capture_output=True,env={**os.environ,'GIT_CEILING_DIRECTORIES':str(p)})
            data,findings,context=adapter.convert(src/'pqc-audit',src)
            self.assertEqual(len(findings),len(data['tasks']))
            self.assertTrue(all(f['scanner_scope']=='test' for f in findings))
            md=adapter.build(findings,context,'Java and Rust review','2026-12-06',{'sources':[{'original_url':'Not provided (local-only source)','repository':'local-only','folder':str(src)}]})
            self.assertNotIn('ShortKey',md);self.assertNotIn('local-only/blob/',md)
            self.assertIn('demo.rs line 2',md);self.assertIn('Not provided (local-only source)',md)
            self.assertIn('Complete proposed scanner tasks',md)
            source=p/'full.md';source.write_text(md,encoding='utf8')
            result=formatter.generate(source,p/'word',ROOT/'plugins/pqc-migrator/assets/rca-reference.docx','GENERIC','r001','2026-12-06')
            manifest=json.loads((p/'word/CONTENT_INTEGRITY.json').read_text())
            self.assertEqual(Path(result['markdown']).read_bytes(),source.read_bytes())
            with ZipFile(result['docx']) as z:
                txt=''.join(etree.fromstring(z.read('word/document.xml')).itertext())
                self.assertNotIn('ADF Security Review',txt);self.assertIn('Cryptography & Security Review',txt)
    def test_installed_guidance_and_provenance_present(self):
        plugin=ROOT/'plugins/pqc-migrator'
        for skill in ['pqc-audit','pqc-fix','pqc-report','pqc-adf-security']:
            self.assertIn('review-and-corrections.md',(plugin/'skills'/skill/'SKILL.md').read_text())
        refs=json.loads((plugin/'skills/pqc-audit/references/crypto-sources.json').read_text())
        self.assertTrue({'CHROME-P256-2026','GTS-2026-12'}.issubset({r['id'] for r in refs['sources']}))
        self.assertTrue((ROOT/'docs/INCORPORATION-REGISTER.md').exists())
if __name__=='__main__':unittest.main()
