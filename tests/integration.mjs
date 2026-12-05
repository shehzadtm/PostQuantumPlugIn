import fs from 'node:fs';
import crypto from 'node:crypto';
import path from 'node:path';
import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
const root=process.cwd(), script=path.resolve('plugins/pqc-migrator/skills/pqc-audit/scripts/pqc.mjs');
fs.mkdirSync(path.resolve('test-output'),{recursive:true});
const dir=fs.mkdtempSync(path.resolve('test-output/run-')), results=[];
const run=(args)=>spawnSync(process.execPath,args,{encoding:'utf8',timeout:60000,env:{...process.env,GIT_CEILING_DIRECTORIES:dir}});
const load=p=>JSON.parse(fs.readFileSync(path.join(p,'pqc-audit/findings.json'),'utf8'));
function check(name,fn){try{fn();results.push({name,status:'PASS'});}catch(e){results.push({name,status:'FAIL',error:e.message});} console.log(JSON.stringify(results.at(-1)));}
for(const lang of ['java','python','javascript','c','cpp','csharp'])for(const kind of ['legacy','control'])check(`${lang}/${kind}`,()=>{
 const target=path.join(dir,lang,kind);fs.cpSync(`language-samples/${lang}/${kind}`,target,{recursive:true});
 const s=run([script,'scan',target]);assert.equal(s.status,0,s.stderr);
 const actual=[...new Set(load(target).findings.map(f=>f.rule))].sort();
 const expected=kind==='control'?[]:['java','javascript','csharp'].includes(lang)?['rsa','weak-hash']:['weak-hash'];assert.deepEqual(actual,expected);
 assert.equal(run([script,'validate',target]).status,kind==='control'?0:1);
});
check('remediation preserves baseline; regression fails',()=>{
 const target=path.join(dir,'python/legacy'), baseline=fs.readFileSync(path.join(target,'pqc-audit/findings.json'),'utf8');
 fs.copyFileSync('language-samples/python/control/crypto_demo.py',path.join(target,'crypto_demo.py'));
 assert.equal(run([script,'validate',target]).status,0);
 assert.equal(fs.readFileSync(path.join(target,'pqc-audit/findings.json'),'utf8'),baseline);
 fs.writeFileSync(path.join(target,'new.py'),"import hashlib\nx = hashlib.md5(b'x')\n");
 assert.equal(run([script,'validate',target]).status,1);
});
check('expired, narrow and malformed waivers',()=>{
 const target=path.join(dir,'c/legacy'), p=path.join(target,'.pqc-waivers.json');
 const waiver={rule:'weak-hash',path:'digest.c',match:'EVP_md5()',reason:'Test fixture',expires:'2000-01-01'};
 fs.writeFileSync(p,JSON.stringify([waiver]));assert.equal(run([script,'validate',target]).status,1);
 waiver.expires='2099-01-01';fs.writeFileSync(p,JSON.stringify([waiver]));assert.equal(run([script,'validate',target]).status,0);
 fs.writeFileSync(p,'{');assert.equal(run([script,'validate',target]).status,2);
});
check('demo executes and upstream scanner preserved outside documented ADF coverage',()=>{
 assert.equal(run(['sample-repo/legacy-crypto.mjs']).status,0);
 assert.equal(crypto.createHash('sha256').update(fs.readFileSync(script,'utf8').replace(/\r\n/g,'\n').replace('const RULES_VERSION = 4;', 'const RULES_VERSION = 2;').replace("  '.jsp', '.jspx', '.jsff', '.jpr', '.jws', '.cpx', '.wsdl', '.html', '.xhtml',\n", '').replace("  '.xcfg', '.jpx', '.xsd', '.xsl', '.bpel', '.mplan', '.jca', '.componenttype', '.policy', '.config', '.os_xml', '.jsf', '.bcs', '.table', '.trigger', '.package', '.package_body', '.sequence',\n", '')).digest('hex'),'613149ac2196b86cb2b36b6fbeaa4fbe28580caf29ff83410d1947783b3671a1');
 const marketplace=JSON.parse(fs.readFileSync('.agents/plugins/marketplace.json','utf8'));
 const plugin=path.resolve(marketplace.plugins[0].source.path);
 const manifest=JSON.parse(fs.readFileSync(path.join(plugin,'.codex-plugin/plugin.json'),'utf8'));
 assert.equal(manifest.name,marketplace.plugins[0].name);
 for(const name of ['pqc-audit','pqc-fix','pqc-report','pqc-adf-security'])assert.match(fs.readFileSync(path.join(plugin,'skills',name,'SKILL.md'),'utf8'),/^---\r?\nname: .+\r?\ndescription: .+\r?\n---/);
});
fs.writeFileSync('test-output/integration-results.json',JSON.stringify({directory:dir,node:process.version,results},null,2));
console.log(`${results.filter(r=>r.status==='PASS').length}/${results.length} passed`);
process.exitCode=results.some(r=>r.status==='FAIL')?1:0;
