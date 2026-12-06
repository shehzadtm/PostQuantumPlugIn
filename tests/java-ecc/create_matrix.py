import json
from pathlib import Path
root=Path(__file__).resolve().parent
cases=[]
def case(group,label,source,expect=None,forbid=None,kind='positive'):
 cases.append(dict(id=f'ECC-{len(cases)+1:03}',group=group,label=label,source=source,expected=expect or [],forbidden=forbid or [],kind=kind))
for name in ['secp256r1','SECP256R1','prime256v1','P-256','P256','nistP256','NIST_P256','1.2.840.10045.3.1.7']:
 case('JCA aliases',name,f'new ECGenParameterSpec("{name}");',['ec-p256-policy'])
for name in ['secp192r1','secp224r1','secp224k1','secp256k1','secp384r1','secp521r1','P-384','P-521','brainpoolP256r1','brainpoolP384r1','brainpoolP512t1']:
 case('Curve names',name,f'ECNamedCurveTable.getParameterSpec("{name}");',['ec-curve'],['ec-p256-policy','ec-p256-ca'])
for label,src,rules in [
 ('JCA generic EC','KeyPairGenerator.getInstance("EC");',['ec-curve']),
 ('JCA ECDSA','Signature.getInstance("SHA256withECDSA");',['ecdsa']),
 ('JCA ECDH','KeyAgreement.getInstance("ECDH");',['ecdh']),
 ('BC named curve','org.bouncycastle.jce.ECNamedCurveTable.getParameterSpec("prime256v1");',['ec-p256-policy']),
 ('BC custom curve','org.bouncycastle.crypto.ec.CustomNamedCurves.getByName("secp256r1");',['ec-p256-policy']),
 ('BC SEC identifier','org.bouncycastle.asn1.sec.SECObjectIdentifiers.secp256r1;',['ec-p256-policy']),
 ('BC X9 identifier','org.bouncycastle.asn1.x9.X9ObjectIdentifiers.prime256v1;',['ec-p256-policy']),
 ('Nimbus P256 JWK','new com.nimbusds.jose.jwk.gen.ECKeyGenerator(com.nimbusds.jose.jwk.Curve.P_256);',['ec-p256-policy']),
 ('Nimbus ES256','com.nimbusds.jose.JWSAlgorithm.ES256;',['ec-p256-policy','jwt-classical']),
 ('JJWT ES256','io.jsonwebtoken.Jwts.SIG.ES256;',['ec-p256-policy','jwt-classical']),
 ('JOSE algorithm literal','String algorithm = "ES256";',['ec-p256-policy','jwt-classical']),
 ('Auth0 helper','com.auth0.jwt.algorithms.Algorithm.ECDSA256(publicKey, privateKey);',['ecdsa']),
 ('Tink provider constant','EllipticCurveType.NIST_P256;',['ec-p256-policy']),
 ('JCA provider selection','KeyPairGenerator.getInstance("EC", "SunEC");',['ec-curve']),
 ('BC provider selection','KeyPairGenerator.getInstance("EC", "BC");',['ec-curve']),
 ('Conscrypt provider selection','KeyPairGenerator.getInstance("EC", "Conscrypt");',['ec-curve']),
 ('PKCS11 EC with curve OID','new ECGenParameterSpec("1.2.840.10045.3.1.7");',['ec-p256-policy']),
 ('Android curve selection','builder.setAlgorithmParameterSpec(new ECGenParameterSpec("secp256r1"));',['ec-p256-policy']),
 ('JCA Ed25519','Signature.getInstance("Ed25519");',['eddsa']),
 ('JCA Ed448','Signature.getInstance("Ed448");',['eddsa']),
 ('JCA X25519','KeyAgreement.getInstance("X25519");',['x25519']),
 ('JCA X448','KeyAgreement.getInstance("X448");',['x25519']),
]:case('API shapes',label,src,rules)
# Deliberately broaden beyond the currently advertised aliases to reveal gaps.
for name in ['secp160r1','prime192v2','prime239v1','sect163k1','sect233r1','sect283k1','sect409r1','sect571r1','c2tnb191v1','sm2p256v1','FRP256v1']:
 case('Extended families',name,f'CustomNamedCurves.getByName("{name}");',['ec-curve'],kind='coverage-probe')
for label,src,expected in [
 ('BC signer class','new org.bouncycastle.crypto.signers.ECDSASigner();',['ecdsa']),
 ('BC agreement class','new org.bouncycastle.crypto.agreement.ECDHBasicAgreement();',['ecdh']),
 ('BC Ed25519 signer','new org.bouncycastle.crypto.signers.Ed25519Signer();',['eddsa']),
 ('Tink string template','KeyTemplates.get("ECDSA_P256");',['ec-p256-policy','ecdsa']),
 ('JCA generic EdEC','KeyFactory.getInstance("EdEC");',['eddsa']),
 ('JCA generic XDH','KeyAgreement.getInstance("XDH");',['x25519']),
]:case('Provider helper shapes',label,src,expected,kind='coverage-probe')
for label,src in [('Comment only','// new ECGenParameterSpec("secp256r1");'),('Hybrid group','String group = "SecP256r1MLKEM768";'),('PQ algorithm','String sig = "ML-DSA-65";'),('Similar name','String label = "P256foo";'),('Numeric size','int bufferSize = 256;')]:
 case('Negative control',label,src,[],['ec-p256-policy','ec-p256-ca','ec-curve'],kind='negative')
for label,src in [('Split alias','String curve = "secp" + "256r1";'),('Environment lookup','String curve = System.getenv("CURVE_NAME");'),('Opaque wrapper','CryptoFacade.createKey("customer-profile");')]:
 case('Documented limitation',label,src,[],[],kind='limitation')
dest=root/'pattern-fixtures';dest.mkdir(parents=True,exist_ok=True)
lines=['// Static API-shape fixtures only. Third-party fragments are NOT compiled or executed.',
       '// Refer to expected-cases.json for per-line assertions. No claim of provider-version compatibility.']
for c in cases:
 lines.append('// '+c['id']+' '+c['label'])
 c['file']='pattern-fixtures/EccLibraryPatterns.java';c['line']=len(lines)+1
 lines.append(c['source'])
(dest/'EccLibraryPatterns.java').write_text('\n'.join(lines)+'\n',encoding='utf8')
(root/'expected-cases.json').write_text(json.dumps(cases,indent=2)+'\n',encoding='utf8')
(root/'README.md').write_text('''# Java ECC verification fixtures

EccRuntimeDemo.java is runnable Java code exercising P-256, P-384, P-521, ECDSA and ECDH with ephemeral keys. It can be compiled with --release 8, but this test executes on the available JDK 17; it does not establish JDK 8 provider compatibility. ModernEccRuntimeDemo.java tests Ed25519, Ed448, X25519 and X448 on JDK 17 and is not a WebLogic JDK 8 example.

pattern-fixtures/EccLibraryPatterns.java contains static source fragments for scanner coverage, not a complete Java compilation unit. Bouncy Castle, Nimbus, JJWT, Auth0, Tink, Conscrypt, PKCS11 and Android API shapes are lexical probes. Their libraries are not downloaded, linked, compiled or runtime-tested. No universal library/version compatibility is claimed. Some curve names are intentionally unsupported or not aliases for P-256. See the expected-case manifest and generated coverage report for misses and negative controls.

No production keys, certificates, files or remote services are accessed. These examples demonstrate classical functionality, not quantum resistance. The installed plugin alone supplies scanner findings; the harness compares exact file/line results with test expectations.
''',encoding='utf8')
print(f'Created {len(cases)} labelled Java scanner cases.')
