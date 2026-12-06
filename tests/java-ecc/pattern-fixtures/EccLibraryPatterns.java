// Static API-shape fixtures only. Third-party fragments are NOT compiled or executed.
// Refer to expected-cases.json for per-line assertions. No claim of provider-version compatibility.
// ECC-001 secp256r1
new ECGenParameterSpec("secp256r1");
// ECC-002 SECP256R1
new ECGenParameterSpec("SECP256R1");
// ECC-003 prime256v1
new ECGenParameterSpec("prime256v1");
// ECC-004 P-256
new ECGenParameterSpec("P-256");
// ECC-005 P256
new ECGenParameterSpec("P256");
// ECC-006 nistP256
new ECGenParameterSpec("nistP256");
// ECC-007 NIST_P256
new ECGenParameterSpec("NIST_P256");
// ECC-008 1.2.840.10045.3.1.7
new ECGenParameterSpec("1.2.840.10045.3.1.7");
// ECC-009 secp192r1
ECNamedCurveTable.getParameterSpec("secp192r1");
// ECC-010 secp224r1
ECNamedCurveTable.getParameterSpec("secp224r1");
// ECC-011 secp224k1
ECNamedCurveTable.getParameterSpec("secp224k1");
// ECC-012 secp256k1
ECNamedCurveTable.getParameterSpec("secp256k1");
// ECC-013 secp384r1
ECNamedCurveTable.getParameterSpec("secp384r1");
// ECC-014 secp521r1
ECNamedCurveTable.getParameterSpec("secp521r1");
// ECC-015 P-384
ECNamedCurveTable.getParameterSpec("P-384");
// ECC-016 P-521
ECNamedCurveTable.getParameterSpec("P-521");
// ECC-017 brainpoolP256r1
ECNamedCurveTable.getParameterSpec("brainpoolP256r1");
// ECC-018 brainpoolP384r1
ECNamedCurveTable.getParameterSpec("brainpoolP384r1");
// ECC-019 brainpoolP512t1
ECNamedCurveTable.getParameterSpec("brainpoolP512t1");
// ECC-020 JCA generic EC
KeyPairGenerator.getInstance("EC");
// ECC-021 JCA ECDSA
Signature.getInstance("SHA256withECDSA");
// ECC-022 JCA ECDH
KeyAgreement.getInstance("ECDH");
// ECC-023 BC named curve
org.bouncycastle.jce.ECNamedCurveTable.getParameterSpec("prime256v1");
// ECC-024 BC custom curve
org.bouncycastle.crypto.ec.CustomNamedCurves.getByName("secp256r1");
// ECC-025 BC SEC identifier
org.bouncycastle.asn1.sec.SECObjectIdentifiers.secp256r1;
// ECC-026 BC X9 identifier
org.bouncycastle.asn1.x9.X9ObjectIdentifiers.prime256v1;
// ECC-027 Nimbus P256 JWK
new com.nimbusds.jose.jwk.gen.ECKeyGenerator(com.nimbusds.jose.jwk.Curve.P_256);
// ECC-028 Nimbus ES256
com.nimbusds.jose.JWSAlgorithm.ES256;
// ECC-029 JJWT ES256
io.jsonwebtoken.Jwts.SIG.ES256;
// ECC-030 JOSE algorithm literal
String algorithm = "ES256";
// ECC-031 Auth0 helper
com.auth0.jwt.algorithms.Algorithm.ECDSA256(publicKey, privateKey);
// ECC-032 Tink provider constant
EllipticCurveType.NIST_P256;
// ECC-033 JCA provider selection
KeyPairGenerator.getInstance("EC", "SunEC");
// ECC-034 BC provider selection
KeyPairGenerator.getInstance("EC", "BC");
// ECC-035 Conscrypt provider selection
KeyPairGenerator.getInstance("EC", "Conscrypt");
// ECC-036 PKCS11 EC with curve OID
new ECGenParameterSpec("1.2.840.10045.3.1.7");
// ECC-037 Android curve selection
builder.setAlgorithmParameterSpec(new ECGenParameterSpec("secp256r1"));
// ECC-038 JCA Ed25519
Signature.getInstance("Ed25519");
// ECC-039 JCA Ed448
Signature.getInstance("Ed448");
// ECC-040 JCA X25519
KeyAgreement.getInstance("X25519");
// ECC-041 JCA X448
KeyAgreement.getInstance("X448");
// ECC-042 secp160r1
CustomNamedCurves.getByName("secp160r1");
// ECC-043 prime192v2
CustomNamedCurves.getByName("prime192v2");
// ECC-044 prime239v1
CustomNamedCurves.getByName("prime239v1");
// ECC-045 sect163k1
CustomNamedCurves.getByName("sect163k1");
// ECC-046 sect233r1
CustomNamedCurves.getByName("sect233r1");
// ECC-047 sect283k1
CustomNamedCurves.getByName("sect283k1");
// ECC-048 sect409r1
CustomNamedCurves.getByName("sect409r1");
// ECC-049 sect571r1
CustomNamedCurves.getByName("sect571r1");
// ECC-050 c2tnb191v1
CustomNamedCurves.getByName("c2tnb191v1");
// ECC-051 sm2p256v1
CustomNamedCurves.getByName("sm2p256v1");
// ECC-052 FRP256v1
CustomNamedCurves.getByName("FRP256v1");
// ECC-053 BC signer class
new org.bouncycastle.crypto.signers.ECDSASigner();
// ECC-054 BC agreement class
new org.bouncycastle.crypto.agreement.ECDHBasicAgreement();
// ECC-055 BC Ed25519 signer
new org.bouncycastle.crypto.signers.Ed25519Signer();
// ECC-056 Tink string template
KeyTemplates.get("ECDSA_P256");
// ECC-057 JCA generic EdEC
KeyFactory.getInstance("EdEC");
// ECC-058 JCA generic XDH
KeyAgreement.getInstance("XDH");
// ECC-059 Comment only
// new ECGenParameterSpec("secp256r1");
// ECC-060 Hybrid group
String group = "SecP256r1MLKEM768";
// ECC-061 PQ algorithm
String sig = "ML-DSA-65";
// ECC-062 Similar name
String label = "P256foo";
// ECC-063 Numeric size
int bufferSize = 256;
// ECC-064 Split alias
String curve = "secp" + "256r1";
// ECC-065 Environment lookup
String curve = System.getenv("CURVE_NAME");
// ECC-066 Opaque wrapper
CryptoFacade.createKey("customer-profile");
