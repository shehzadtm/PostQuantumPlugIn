// Deliberately classical test; no keys persisted.
import { generateKeyPairSync, sign, verify, createHash } from 'node:crypto';
import assert from 'node:assert/strict';
const pair = generateKeyPairSync('rsa', { modulusLength: 2048 });
const msg = Buffer.from('demo');
const sig = sign('sha256', msg, pair.privateKey);
assert(verify('sha256', msg, pair.publicKey, sig));
assert(!verify('sha256', Buffer.from('changed'), pair.publicKey, sig));
assert.equal(createHash('md5').update(msg).digest('hex').length,32);
console.log('JavaScript legacy demo passed');
