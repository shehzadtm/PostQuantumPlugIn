# Java ECC verification fixtures

EccRuntimeDemo.java is runnable Java code exercising P-256, P-384, P-521, ECDSA and ECDH with ephemeral keys. It can be compiled with --release 8, but this test executes on the available JDK 17; it does not establish JDK 8 provider compatibility. ModernEccRuntimeDemo.java tests Ed25519, Ed448, X25519 and X448 on JDK 17 and is not a WebLogic JDK 8 example.

pattern-fixtures/EccLibraryPatterns.java contains static source fragments for scanner coverage, not a complete Java compilation unit. Bouncy Castle, Nimbus, JJWT, Auth0, Tink, Conscrypt, PKCS11 and Android API shapes are lexical probes. Their libraries are not downloaded, linked, compiled or runtime-tested. No universal library/version compatibility is claimed. Some curve names are intentionally unsupported or not aliases for P-256. See the expected-case manifest and generated coverage report for misses and negative controls.

No production keys, certificates, files or remote services are accessed. These examples demonstrate classical functionality, not quantum resistance. The installed plugin alone supplies scanner findings; the harness compares exact file/line results with test expectations.
