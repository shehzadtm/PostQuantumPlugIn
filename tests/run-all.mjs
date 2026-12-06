import fs from 'node:fs';
import path from 'node:path';
import {spawnSync} from 'node:child_process';
const root=process.cwd(), out=path.resolve('test-output');fs.mkdirSync(out,{recursive:true});fs.mkdirSync(path.join(out,'tmp'),{recursive:true});
const env={...process.env,GIT_CEILING_DIRECTORIES:path.join(out,'tmp'),TEMP:path.join(out,'tmp'),TMP:path.join(out,'tmp'),TMPDIR:path.join(out,'tmp'),DOTNET_CLI_TELEMETRY_OPTOUT:'1',DOTNET_NOLOGO:'1',DOTNET_CLI_HOME:path.join(out,'dotnet-home')};
const results=[];
function check(name,cmd,args){const r=spawnSync(cmd,args,{encoding:'utf8',env,timeout:180000});const status=r.status===0?'PASS':r.error?.code==='ENOENT'?'UNAVAILABLE':'FAIL';const output=(r.stdout||'')+(r.stderr||'')+(r.error?.message||'');fs.writeFileSync(path.join(out,name+'.txt'),output);results.push({name,status,exit:r.status,command:[cmd,...args]});console.log(status+' '+name);return status==='PASS';}
check('upstream-regression',process.execPath,['--test','plugins/pqc-migrator/test/pqc.test.mjs']);
check('crypto-practices',process.execPath,['--test','plugins/pqc-migrator/test/crypto-practices.test.mjs']);
check('elliptic-policy',process.execPath,['--test','plugins/pqc-migrator/test/elliptic-policy.test.mjs']);
check('aead-fix-example',process.execPath,['--test','plugins/pqc-migrator/test/aead-fix.test.mjs']);
check('multilingual-scanner',process.execPath,['tests/integration.mjs']);
check('adf-ui-coverage',process.execPath,['tests/adf-ui.mjs']);
check('adf-metadata',process.execPath,['tests/adf-metadata.mjs']);
check('original-demo',process.execPath,['sample-repo/legacy-crypto.mjs']);
for(const kind of ['legacy','control']){
check('javascript-'+kind,process.execPath,['language-samples/javascript/'+kind+'/crypto.mjs']);
check('python-'+kind,process.platform==='win32'?'python':'python3',['language-samples/python/'+kind+'/crypto_demo.py']);
const cls=kind==='legacy'?'LegacyCrypto':'CleanHash';const build=path.join(out,'java-'+kind);fs.mkdirSync(build,{recursive:true});
if(check('java-build-'+kind,'javac',['-d',build,'language-samples/java/'+kind+'/'+cls+'.java']))check('java-run-'+kind,'java',['-cp',build,cls]);
for(const lang of ['c','cpp']){const binary=path.join(out,lang+'-'+kind+(process.platform==='win32'?'.exe':''));if(check(lang+'-build-'+kind,lang==='c'?'gcc':'g++',['-Wall','-Wextra','-Werror','language-samples/'+lang+'/'+kind+'/digest.'+(lang==='c'?'c':'cpp'),'-lcrypto','-o',binary]))check(lang+'-run-'+kind,binary,[]);}
check('csharp-'+kind,'dotnet',['run','--project','language-samples/csharp/'+kind+'/Demo.csproj']);
}
fs.writeFileSync(path.join(out,'test-summary.json'),JSON.stringify({node:process.version,platform:process.platform,results},null,2));
const gaps=results.filter(r=>r.status!=='PASS');console.log(results.length+' checks; '+gaps.length+' failures/unavailable. See test-output/test-summary.json');process.exitCode=gaps.length?1:0;
