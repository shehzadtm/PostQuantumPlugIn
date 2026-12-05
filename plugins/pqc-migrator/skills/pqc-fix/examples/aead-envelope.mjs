// Synthetic correction example. Keys come from the caller, not from source.
// Versioned envelope; not a PQ key-establishment implementation or migration tool.
import {createCipheriv,createDecipheriv,randomBytes} from 'node:crypto';
function keyCheck(key){if(!Buffer.isBuffer(key)||key.length!==32)throw new Error('A 32-byte managed key is required');}
export function encrypt(key,plaintext,aad=Buffer.alloc(0)) {
 keyCheck(key);
 const nonce=randomBytes(12), cipher=createCipheriv('aes-256-gcm',key,nonce);
 cipher.setAAD(aad);
 const ciphertext=Buffer.concat([cipher.update(plaintext),cipher.final()]);
 return {version:1,nonce:nonce.toString('base64'),tag:cipher.getAuthTag().toString('base64'),ciphertext:ciphertext.toString('base64')};
}
export function decrypt(key,envelope,aad=Buffer.alloc(0)) {
 keyCheck(key);
 if(envelope.version!==1)throw new Error('Unsupported envelope version');
 const nonce=Buffer.from(envelope.nonce,'base64'),tag=Buffer.from(envelope.tag,'base64');
 if(nonce.length!==12||tag.length!==16)throw new Error('Invalid envelope');
 const cipher=createDecipheriv('aes-256-gcm',key,nonce);
 cipher.setAAD(aad);cipher.setAuthTag(tag);
 return Buffer.concat([cipher.update(Buffer.from(envelope.ciphertext,'base64')),cipher.final()]);
}
