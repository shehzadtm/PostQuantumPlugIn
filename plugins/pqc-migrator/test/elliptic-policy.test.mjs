import {test} from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {spawnSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {X509Certificate} from 'node:crypto';
const here=path.dirname(fileURLToPath(import.meta.url));
const scanner=path.resolve(here,'../skills/pqc-audit/scripts/pqc.mjs');
function scan(files,scope='auto') {
 const root=fs.mkdtempSync(path.join(os.tmpdir(),'pqc-curves-'));
 for(const [name,text] of Object.entries(files))fs.writeFileSync(path.join(root,name),text);
 const result=spawnSync(process.execPath,[scanner,'scan',root,'--scope',scope],{encoding:'utf8',env:{...process.env,GIT_CEILING_DIRECTORIES:root}});
 assert.equal(result.status,0,result.stderr);
 return {root,data:JSON.parse(fs.readFileSync(path.join(root,'pqc-audit/findings.json'),'utf8'))};
}
test('P-256 aliases and Critical priority across all supported source-language families',()=>{
 const cases={
  'Demo.java':'new ECGenParameterSpec("secp256r1");',
  'demo.py':'key = ec.generate_private_key(ec.SECP256R1())',
  'demo.js':'crypto.generateKeyPairSync("ec", {namedCurve:"prime256v1"});',
  'demo.ts':'const jwk = {kty:"EC", crv:"P-256"};',
  'demo.c':'EC_KEY_new_by_curve_name(NID_X9_62_prime256v1);',
  'demo.cpp':'auto curve = "secp256r1";',
  'Demo.cs':'ECDsa.Create(ECCurve.NamedCurves.nistP256);',
  'demo.fs':'let curve = ECCurve.NamedCurves.nistP256',
  'demo.rs':'use p256::ecdsa::SigningKey;',
  'demo.go':'ecdsa.GenerateKey(elliptic.P256(), rand.Reader)',
  'demo.kt':'val spec = ECGenParameterSpec("secp256r1")',
  'demo.scala':'val curve = "P-256"',
  'demo.groovy':'curve = "prime256v1"',
  'demo.rb':'key = OpenSSL::PKey::EC.generate("prime256v1")',
  'demo.php':'$key = openssl_pkey_new(["curve_name" => "prime256v1"]);',
  'demo.swift':'let key = P256.Signing.PrivateKey()',
  'demo.m':'NSString *curve = @"P-256";',
  'demo.mm':'NSString *curve = @"prime256v1";',
  'demo.dart':'final algorithm = Ecdsa.p256(Sha256());',
  'demo.ex':':crypto.generate_key(:ecdh, :secp256r1)',
  'demo.erl':'crypto:generate_key(ecdh, secp256r1).',
  'demo.lua':'curve = "prime256v1"',
  'demo.pl':'my $curve = "prime256v1";',
  'demo.zig':'const c = crypto.ecc.P256;',
  'demo.sh':'openssl ecparam -name prime256v1',
  'demo.ps1':'$curve = "nistP256"',
  'demo.sql':"select 'P-256' from dual;",
  'demo.xml':'<curve>1.2.840.10045.3.1.7</curve>',
  'demo.json':'{"alg":"ES256"}',
  'demo.tf':'customer_master_key_spec = "ECC_NIST_P256"',
  'demo.yaml':'algorithm: EC_SIGN_P256_SHA256',
  'demo.toml':'p256 = "0.13"',
 };
 const {data}=scan(cases);
 assert.equal(data.filesScanned,Object.keys(cases).length);
 for(const file of Object.keys(cases)){
  assert.ok(data.findings.some(f=>f.file===file&&f.line===1&&f.rule==='ec-p256-policy'),file);
  assert.equal(data.tasks.find(t=>t.file===file&&t.rule==='ec-p256-policy').severity,'critical');
 }
 assert.match(data.rules.find(r=>r.id==='ec-p256-policy').severityBasis,/policy/);
 assert.equal(data.rulesVersion,7);
});
test('aliases, OID and API constants normalize without claiming CA deployment',()=>{
 const aliases=['P-256','p256','P_256','secp256r1','SECP256R1','prime256v1','nistP256','NIST_P256','1.2.840.10045.3.1.7','ES256','ECDSA_P256_SHA256_ASN1_SIGNING','NID_X9_62_prime256v1'];
 const {data}=scan({'alias.txt.js':aliases.map(s=>`const algorithm = "${s}";`).join('\n')});
 assert.deepEqual(data.findings.filter(f=>f.rule==='ec-p256-policy').map(f=>f.line),aliases.map((_,i)=>i+1));
 assert.ok(!data.findings.some(f=>f.rule==='ec-p256-ca'));
});
test('other curves, hybrid names, prose comments and similar identifiers do not inherit P-256 Critical',()=>{
 const {data}=scan({'negative.js':['const c = "secp256k1 ES256K P-384 secp384r1 P-521 brainpoolP256r1 X25519 Ed25519";','const c2 = "P256foo fooP256 P2560 ES256K 1.2.840.10045.3.1.70";','const pq = "SecP256r1MLKEM768 P256MLKEM768";','// P-256 secp256r1','const generic = "EC ECDSA 256";'].join('\n')});
 assert.ok(!data.findings.some(f=>f.rule.startsWith('ec-p256')));
 assert.ok(data.findings.some(f=>f.rule==='eddsa')); // Existing per-line suppression keeps the signature-specific rule.
});
test('hybrid group alone is distinct from an enabled P-256 fallback; fixtures stay visible',()=>{
 const {data}=scan({'groups.conf':'groups = SecP256r1MLKEM768\ngroups = X25519MLKEM768:P-256\n'},'test');
 const hits=data.findings.filter(f=>f.rule==='ec-p256-policy');
 assert.equal(hits.length,1);assert.equal(hits[0].line,2);assert.equal(hits[0].scope,'test');
});
test('parse PEM CA and leaf public-key curves, including mixed certificate bundles',()=>{
 const fixtures=path.join(here,'fixtures/ec-certificates');
 const files=Object.fromEntries(fs.readdirSync(fixtures).filter(n=>n.endsWith('.pem')).map(n=>[n,fs.readFileSync(path.join(fixtures,n),'utf8')]));
 files['chain.pem']=files['p384-ca.pem']+files['p256-ca.pem']+files['p256-leaf.pem'];
 files['public-key.pem']=new X509Certificate(files['p256-leaf.pem']).publicKey.export({format:'pem',type:'spki'}).toString();
 files['invalid.pem']='-----BEGIN CERTIFICATE-----\ninvalid\n-----END CERTIFICATE-----\n';
 const {data}=scan(files);
 const exact=(file)=>data.findings.filter(f=>f.file===file&&f.rule.startsWith('ec-p256'));
 assert.equal(exact('p256-ca.pem')[0].rule,'ec-p256-ca');assert.equal(exact('p256-ca.pem')[0].certificateRole,'ca');
 assert.equal(exact('p256-leaf.pem')[0].rule,'ec-p256-policy');assert.equal(exact('p256-leaf.pem')[0].certificateRole,'end-entity');
 assert.equal(exact('public-key.pem')[0].rule,'ec-p256-policy');assert.equal(exact('public-key.pem')[0].certificateRole,'public-key');
 for(const file of ['p384-ca.pem','k256-ca.pem','p384-leaf-signed-by-p256.pem','invalid.pem'])assert.equal(exact(file).length,0,file);
 assert.equal(exact('chain.pem').length,2);
 const caLine=files['p384-ca.pem'].split('\n').length;
 assert.equal(exact('chain.pem').find(f=>f.rule==='ec-p256-ca').line,caLine);
});
