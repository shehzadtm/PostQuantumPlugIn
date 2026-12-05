// Deliberately classical crypto for LOCAL scanner testing; not production guidance.
// No private keys are persisted and no network requests are made.
import { generateKeyPairSync, sign, verify, createHash } from 'node:crypto';
import assert from 'node:assert/strict';

const { privateKey, publicKey } = generateKeyPairSync('rsa', { modulusLength: 2048 });
const message = Buffer.from('PQC migration demonstration');
const signature = sign('sha256', message, privateKey);
assert.equal(verify('sha256', message, publicKey, signature), true);
assert.equal(verify('sha256', Buffer.from('tampered'), publicKey, signature), false);
// Intentional obsolete digest to exercise the weak-hash rule.
const legacyDigest = createHash('md5').update(message).digest('hex');
assert.equal(legacyDigest.length, 32);
console.log('Demo passed: signature verifies, tampering rejected; no keys written.');
