import {test} from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {spawnSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {inspectPractices} from '../skills/pqc-audit/scripts/crypto-practices.mjs';
const scanner=fileURLToPath(new URL('../skills/pqc-audit/scripts/pqc.mjs',import.meta.url));
const rules=s=>[...inspectPractices(s).hits.values()].flatMap(x=>[...x]);
const cases=[
 ['java ECB','Cipher.getInstance("AES/ECB/PKCS5Padding");','symmetric-ecb'],
 ['rust ECB','let c = Cipher::aes_128_ecb();','symmetric-ecb'],
 ['C ECB','EVP_aes_256_ecb();','symmetric-ecb'],
 ['python ECB','AES.new(key, AES.MODE_ECB)','symmetric-ecb'],
 ['C# ECB','cipher.Mode = CipherMode.ECB;','symmetric-ecb'],
 ['JS ECB',"createCipheriv('aes-256-ecb', key, null);",'symmetric-ecb'],
 ['Java PKCS1','Cipher.getInstance("RSA/ECB/PKCS1Padding");','rsa-pkcs1-encryption'],
 ['Rust PKCS1','let mut enc = openssl::encrypt::Encrypter::new(&pkey)?;\nenc.set_rsa_padding(Padding::PKCS1)?;','rsa-pkcs1-encryption'],
 ['Rust RSA1024','let rsa = Rsa::generate(1024)?;','rsa-small-modulus'],
 ['Java RSA1024','KeyPairGenerator gen = KeyPairGenerator.getInstance("RSA");\ngen.initialize(1024);','rsa-small-modulus'],
 ['Java literal key','byte[] AES_KEY = "demoSecret1234567".getBytes();','hardcoded-crypto-key'],
 ['Rust literal key','const AES_KEY: &[u8; 16] = b"demoSecret1234567";','hardcoded-crypto-key'],
 ['Rust static CBC','const STATIC_ZERO_IV: &[u8; 16] = &[0u8; 16];\nlet c = Cipher::aes_128_cbc();\nctx.encrypt_init(Some(c), Some(key), Some(STATIC_ZERO_IV))?;','static-cbc-iv'],
 ['Java static CBC','byte[] iv = new byte[16];\nCipher c = Cipher.getInstance("AES/CBC/PKCS5Padding");\nc.init(Cipher.ENCRYPT_MODE, key, new IvParameterSpec(iv));','static-cbc-iv'],
 ['GCM nonce','const STATIC_ZERO_IV: &[u8; 16] = &[0u8; 16];\nlet c = Cipher::aes_256_gcm();\nctx.encrypt_init(Some(c), Some(key), Some(STATIC_ZERO_IV));','static-gcm-nonce'],
];
for(const [label,source,rule] of cases)test(label,()=>assert.ok(rules(source).includes(rule)));
const controls=[
 ['RSA ECB is not symmetric ECB','Cipher.getInstance("RSA/ECB/OAEPWithSHA-256AndMGF1Padding");'],
 ['RSA2048','let rsa = Rsa::generate(2048)?;'],
 ['RSA3072','let rsa = Rsa::generate(3072)?;'],
 ['signature PKCS1','let mut sig = Signer::new(MessageDigest::sha256(), &pkey)?;\nsig.set_rsa_padding(Padding::PKCS1)?;'],
 ['random CBC IV','let iv = rand_bytes();\nlet cipher = Cipher::aes_256_cbc();\nctx.encrypt_init(Some(cipher), Some(key), Some(iv));'],
 ['decryption IV','byte[] iv = new byte[16];\nCipher c = Cipher.getInstance("AES/CBC/PKCS5Padding");\nc.init(Cipher.DECRYPT_MODE, key, new IvParameterSpec(iv));'],
 ['randomized Java IV','byte[] iv = new byte[16];\nrandom.nextBytes(iv);\nCipher c = Cipher.getInstance("AES/CBC/PKCS5Padding");\nc.init(Cipher.ENCRYPT_MODE, key, new IvParameterSpec(iv));'],
 ['keystore','const AES_KEY = loadKey("secret-ref");'],
 ['generated key buffer','let mut key = [0u8; 32];\nrand_bytes(&mut key).unwrap();'],
 ['display labels','println!("Generated lengths -> DES/ECB, AES/ECB, RSA(1024/PKCS1)");'],
 ['ADF key metadata','PrimaryKey="true"\ncredentialStoreKey="connectionRef"\nuseBindValuesInFindByKey="true"\n<defaults changeEventPolicy="ppr" useBindValuesInFindByKey="true"/>'],
 ['generic lookup key','const key = "menu-theme";'],
 ['comments','// Cipher::aes_128_ecb();\n/* Rsa::generate(1024);\nCipher::aes_128_ecb(); */\n# AES.new(key, AES.MODE_ECB)'],
 ['standard PQ names','ML-KEM-768\nML-DSA-65\nX25519MLKEM768'],
];
for(const [label,source] of controls)test(label,()=>assert.deepEqual(rules(source),[]));
test('scan output redacts short key under overlapping rules; scope and validation preserved',()=>{
 const dir=fs.mkdtempSync(path.join(os.tmpdir(),'pqc-practices-'));
 fs.writeFileSync(path.join(dir,'demo.rs'),'const DES_KEY: &[u8; 8] = b"Sh0rtKey";\nlet cipher = Cipher::des_ecb();\n');
 const run=(...args)=>spawnSync(process.execPath,[scanner,...args],{encoding:'utf8',env:{...process.env,GIT_CEILING_DIRECTORIES:dir}});
 assert.equal(run('scan',dir,'--scope','test').status,0);
 const out=path.join(dir,'pqc-audit'), result=JSON.parse(fs.readFileSync(path.join(out,'findings.json')));
 for(const name of ['findings.json','report.md','tasks.md'])assert.ok(!fs.readFileSync(path.join(out,name),'utf8').includes('Sh0rtKey'));
 assert.ok(result.findings.every(f=>f.scope==='test'));
 assert.ok(result.findings.some(f=>f.rule==='legacy-cipher'&&f.line===2));
 assert.ok(result.findings.some(f=>f.rule==='hardcoded-crypto-key'&&f.line===1));
 const validation=run('validate',dir);assert.equal(validation.status,1);assert.ok(!validation.stdout.includes('Sh0rtKey'));
 assert.equal(run('scan',dir,'--scope','invalid').status,2);
});
test('inline key constructor is redacted without an assignment',()=>{
 const line='return new SecretKeySpec("short-secret".getBytes(), "AES");';
 const p=inspectPractices(line);assert.ok(p.hits.get(0).has('hardcoded-crypto-key'));
 assert.ok(!p.safe(line,0).includes('short-secret'));
});
test('use before randomization remains a literal-key finding',()=>{
 assert.ok(rules('let mut key = [0u8; 32];\nencrypt(key);\nrand_bytes(&mut key);').includes('hardcoded-crypto-key'));
});
