// Conservative source patterns, not a language parser or whole-program data flow.
export const practiceRules = [
  {id:'symmetric-ecb', severity:'high', category:'symmetric', title:'Symmetric encryption in ECB mode', fix:'Use an authenticated encryption construction supported by the runtime, such as AES-256-GCM, with a fresh unique nonce per key. Define a versioned ciphertext envelope and migrate existing data; changing the cipher name alone is insufficient.'},
  {id:'rsa-pkcs1-encryption', severity:'high', category:'asymmetric', title:'RSA PKCS#1 v1.5 encryption padding', fix:'For an interim classical design use RSA-OAEP with explicit SHA-256 and MGF1 parameters supported by both peers. Plan a standardized PQ/hybrid key-establishment migration separately. This pattern does not prove a padding oracle and does not apply to RSA signature padding.'},
  {id:'rsa-small-modulus', severity:'high', category:'asymmetric', title:'RSA modulus below 2048 bits', fix:'Replace sub-2048-bit RSA keys and reissue dependent certificates or ciphertext as required. At least 2048 bits is an interim classical baseline, not PQ protection. Determine encryption versus signing and plan the appropriate ML-KEM or ML-DSA transition with supported providers.'},
  {id:'hardcoded-crypto-key', severity:'high', category:'secret', title:'Literal cryptographic key material in source', fix:'Generate keys with an approved CSPRNG and obtain them from a managed secret store or keystore. Rotate deployed exposed keys and plan re-encryption. Retain intentional test vectors as labelled test scope; do not print literal keys in the report.'},
  {id:'static-cbc-iv', severity:'high', category:'symmetric', title:'Static or zero IV used with CBC encryption', fix:'CBC requires a fresh unpredictable IV for each encryption and separate integrity protection. Prefer an authenticated encryption design with its own nonce requirements; a GCM nonce must be unique per key. Version the envelope and test decryption and tamper rejection before migrating.'},
  {id:'static-gcm-nonce', severity:'high', category:'symmetric', title:'Static or zero nonce used with GCM encryption', fix:'Ensure nonce uniqueness for every encryption under a key, including across restarts and writers. Use a supported nonce strategy and retain the nonce and authentication tag in the ciphertext envelope. A static nonce pattern is not proof that nonce reuse occurred in production.'},
].map(r=>({...r, test:()=>false}));

// Remove comments while preserving source line numbers. Quoted URL strings remain intact.
export function codeLines(content) {
  let block=false;
  return content.split(/\r?\n/).map(line=>{
    let out='', quote='', escape=false;
    for(let i=0;i<line.length;i++) {
      const c=line[i], next=line[i+1];
      if(block){if(c==='*'&&next==='/'){block=false;i++;}continue;}
      if(quote){out+=c;if(escape)escape=false;else if(c==='\\')escape=true;else if(c===quote)quote='';continue;}
      if(c==='"'||c==="'"){quote=c;out+=c;continue;}
      if(c==='/'&&next==='*'){block=true;i++;continue;}
      if(c==='/'&&next==='/')break;
      if(c==='#'&&!/^\s*#\s*(include|define|if|endif|pragma)\b/.test(line))break;
      out+=c;
    }
    return out;
  });
}

export function inspectPractices(content) {
  const lines=codeLines(content), hits=new Map(), sensitive=new Set();
  const hasCrypto=/\b(?:Cipher|AES|DES|SecretKeySpec|HMAC|encrypt|decrypt|encrypt_init|createCipheriv)\b|Cipher::|aes_\d|RSA|Rsa::/.test(lines.join('\n'));
  const add=(i,id)=>{if(!hits.has(i))hits.set(i,new Set());hits.get(i).add(id);};
  const ivs=new Map(), rsaVars=new Set(), encrypters=new Set();
  lines.forEach((s,i)=>{
    if(s.length>2000)return;
    // Restrict to cryptographic variable names assigned literal data, not getenv/load calls.
    const key=/\b([A-Za-z_]\w*(?:KEY|Key|key)|key)\b\s*(?:\[[^\]]*\])?\s*(?::[^=]+)?=\s*(?:b?["'][^"']+["']|(?:new\s+byte\s*\[\s*\]\s*)?\{\s*(?:0x[\da-f]+|\d+)|&?\[\s*\d+(?:u8)?\s*[;,])/i.exec(s);
    const keyName=key&&(/^(?:key|(?:\w+_)?(?:AES|DES|ENCRYPTION|SYMMETRIC|SECRET|CRYPTO)_?KEY)$/i.test(key[1])||/^(?:aes|des|encryption|symmetric|secret|crypto)Key$/.test(key[1]));
    const codeDeclaration=!/^\s*</.test(s)&&!/^\s*(?:PrimaryKey|ForeignKey|credentialStoreKey|useBindValuesInFindByKey)\s*=/i.test(s);
    const cryptoContext=key&&!/^key$/i.test(key[1])||hasCrypto;
    if(key&&keyName&&codeDeclaration&&cryptoContext){
      const later=lines.slice(i+1,i+5), fill=l=>new RegExp('(?:nextBytes|rand_bytes)\\(\\s*(?:&mut\\s+)?'+key[1]+'\\b').test(l);
      const firstUse=later.findIndex(l=>new RegExp('\\b'+key[1]+'\\b').test(l));
      const filledAfter=firstUse>=0&&fill(later[firstUse]);
      if(!filledAfter){add(i,'hardcoded-crypto-key');sensitive.add(i);}
    }
    if(/new\s+SecretKeySpec\s*\(\s*(?:["'][^"']+["']|new\s+byte\s*\[\s*\]\s*\{)/.test(s)){add(i,'hardcoded-crypto-key');sensitive.add(i);}
    if(/getInstance\(\s*["'](?:AES|DES(?:ede)?|RC2|Blowfish)\/ECB\b|\b(?:EVP_)?(?:aes_\d+|des(?:_ede3?)?)_ecb\s*\(|\bMODE_ECB\b|\bCipherMode\.ECB\b|createCipheriv\(\s*["'](?:aes-\d+|des)-ecb\b/i.test(s))add(i,'symmetric-ecb');
    const enc=/\b(\w+)\s*=\s*(?:openssl::encrypt::)?Encrypter::new/.exec(s);if(enc)encrypters.add(enc[1]);
    if(/Cipher\.getInstance\(\s*["']RSA\/[^"']*\/PKCS1Padding["']/.test(s)||/\bRSA_PKCS1_PADDING\b/.test(s)&&/RSA_(?:public_encrypt|private_decrypt)/.test(s)||[...encrypters].some(v=>s.includes(v+'.set_rsa_padding(Padding::PKCS1)')))add(i,'rsa-pkcs1-encryption');
    const j=/\b(\w+)\s*=\s*KeyPairGenerator\.getInstance\(\s*["']RSA["']/.exec(s);if(j)rsaVars.add(j[1]);
    const sizes=[...s.matchAll(/Rsa::generate\(\s*(\d+)|RSA_generate_key(?:_ex)?\(\s*(?:\w+\s*,\s*)?(\d+)|rsa\.generate_private_key\([^\n]*key_size\s*=\s*(\d+)|modulusLength\s*:\s*(\d+)/g)].flatMap(m=>m.slice(1).filter(Boolean).map(Number));
    for(const v of rsaVars){const m=new RegExp('\\b'+v+'\\.initialize\\(\\s*(\\d+)').exec(s);if(m)sizes.push(+m[1]);}
    if(sizes.some(n=>n>0&&n<2048))add(i,'rsa-small-modulus');
    const iv=/\b(\w*(?:IV|Iv|iv)\w*)\s*(?::[^=]+)?=\s*(?:&?\[\s*0(?:u8)?\s*;|new\s+byte\s*\[\s*\d+\s*\]|b?["'][^"']*["'])/.exec(s);if(iv)ivs.set(iv[1],i);
    for(const [v] of ivs)if(new RegExp('(?:nextBytes|rand_bytes)\\(\\s*(?:&mut\\s+)?'+v+'\\b').test(s))ivs.delete(v);
    const mode=lines.slice(Math.max(0,i-7),i+1).reverse().find(l=>/CBC|GCM|aes_\d+_(?:cbc|gcm)/.test(l))||'';
    if(mode&&/encrypt_init|\.init\(\s*Cipher\.ENCRYPT_MODE|createCipheriv/.test(s)) {
      if([...ivs].some(([v,d])=>d<i&&new RegExp('\\b'+v+'\\b').test(s))||/(?:IvParameterSpec|GCMParameterSpec)\(\s*(?:128\s*,\s*)?new byte\[\d+\]/.test(s))add(i,/GCM|_gcm/.test(mode)?'static-gcm-nonce':'static-cbc-iv');
    }
  });
  // Redact every literal in a sensitive assignment. Other matching rules on this line
  // must use the same context, so overlapping inventory rules cannot leak short keys.
  const safe=(text,i)=>sensitive.has(i)?(text.includes('=')?text.replace(/=.*/, '= <redacted cryptographic key material>'):text.replace(/new\s+SecretKeySpec[\s\S]*/, 'new SecretKeySpec(<redacted cryptographic key material>)')) : text;
  return {hits,safe};
}
