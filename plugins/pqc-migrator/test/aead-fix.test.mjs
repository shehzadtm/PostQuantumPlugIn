import {test} from 'node:test';
import assert from 'node:assert/strict';
import {randomBytes} from 'node:crypto';
import {encrypt,decrypt} from '../skills/pqc-fix/examples/aead-envelope.mjs';
test('authenticated envelope round-trip for empty, binary and text payloads',()=>{
 const key=randomBytes(32),aad=Buffer.from('tenant:test');
 for(const payload of [Buffer.alloc(0),randomBytes(4096),Buffer.from('A multilingual correction example')])assert.deepEqual(decrypt(key,encrypt(key,payload,aad),aad),payload);
});
test('reject altered ciphertext, tag, nonce, associated data and wrong key',()=>{
 const key=randomBytes(32),aad=Buffer.from('tenant:a'),out=encrypt(key,Buffer.from('sensitive'),aad);
 for(const field of ['ciphertext','tag','nonce']){const bad={...out};const bytes=Buffer.from(bad[field],'base64');bytes[0]^=1;bad[field]=bytes.toString('base64');assert.throws(()=>decrypt(key,bad,aad));}
 assert.throws(()=>decrypt(key,out,Buffer.from('tenant:b')));
 assert.throws(()=>decrypt(randomBytes(32),out,aad));
});
test('reject wrong key sizes, unknown envelope version and truncated tags',()=>{
 assert.throws(()=>encrypt(randomBytes(16),Buffer.from('x')));
 const key=randomBytes(32),e=encrypt(key,Buffer.from('x'));
 assert.throws(()=>decrypt(key,{...e,version:2}));assert.throws(()=>decrypt(key,{...e,tag:''}));
});
test('fresh nonce and ciphertext for repeated encryption',()=>{
 const key=randomBytes(32),payload=Buffer.from('same');const records=Array.from({length:100},()=>encrypt(key,payload));
 assert.equal(new Set(records.map(r=>r.nonce)).size,100);assert.equal(new Set(records.map(r=>r.ciphertext)).size,100);
 // Sampling is a regression check, not proof of global uniqueness or nonce-policy bounds.
});
