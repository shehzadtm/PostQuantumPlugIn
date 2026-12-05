# Versioned reference register

Reviewed 5 December 2026. This is a curated applicable set, not every Oracle security publication. Recheck target version and current errata/advisories before an implementation. Public sample code is evidence of a pattern, not an authoritative security rule.

## ADF-12214
[ADF Security](https://docs.oracle.com/en/middleware/developer-tools/adf/12.2.1.4/develop/enabling-adf-security-fusion-web-application.html) — version 12.2.1.4. Primary target: roles, flow/page/EO policies, login and deployment.

## ADF-1213
[ADF Security historical guide](https://docs.oracle.com/middleware/1213/adf/develop/adf-web-securing.htm) — version 12.1.3. Historical samples only; compare with target-version behavior.

## JDEV-SEC-1412
[Developing Secure Applications](https://docs.oracle.com/en/middleware/developer-tools/jdeveloper/14.1.2/user-guide/developing-secure-applications.html) — version 14.1.2. Newer conceptual/security guide; not a 12c certification claim.

## JDEV-AUDIT-1412
[Auditing and Monitoring Java Projects](https://docs.oracle.com/en/middleware/developer-tools/jdeveloper/14.1.2/user-guide/auditing-and-monitoring-java-projects.html) — version 14.1.2. ojaudit scope and profile evidence; use installed tool version.

## ADF-SUMMIT
[Summit sample application](https://docs.oracle.com/en/middleware/developer-tools/adf/12.2.1.4/develop/introduction-adf-sample-application.html) — version 12.2.1.4. Architecture and sample setup; mirror is independently commit-pinned.

## FOD-11119
[Fusion Order Demo tour](https://docs.oracle.com/middleware/11119/adf/develop/intro_tour.htm) — version 11.1.1.9. Historical worked example; not exact target runtime.

## OPSS-STORES
[Identities policies credentials keys and certificates](https://docs.oracle.com/en/middleware/fusion-middleware/platform-security/12.2.1.4/jisec/stores.html) — version 12.2.1.4. Store responsibilities and lifecycle review.

## OPSS-PROPERTIES
[OPSS system and configuration properties](https://docs.oracle.com/en/middleware/fusion-middleware/platform-security/12.2.1.4/jisec/jpsprops.html) — version 12.2.1.4. JPS store/keystore configuration and references.

## WLS-TLS
[SSL TLS protocol version](https://docs.oracle.com/en/middleware/fusion-middleware/weblogic-server/12.2.1.4/secmg/ssl_version.html) — version 12.2.1.4. Verify JDK update and configured protocols; TLS is not PQ proof.

## WLS-HOST
[Host name verification](https://docs.oracle.com/en/middleware/fusion-middleware/weblogic-server/12.2.1.4/secmg/hostname_verifier.html) — version 12.2.1.4. Peer identity validation.

## WLS-JSSE
[SSL authentication in Java clients](https://docs.oracle.com/en/middleware/fusion-middleware/weblogic-server/12.2.1.4/scprg/ssl_client.html) — version 12.2.1.4. Server JSSE/provider constraints; no blind provider replacement.

## JAVA-JCA
[JCA reference](https://docs.oracle.com/javase/8/docs/technotes/guides/security/crypto/CryptoSpec.html) — version Java 8. Cryptographic purpose, APIs, providers and key lifecycle.

## JAVA-PROVIDERS
[Oracle provider algorithms](https://docs.oracle.com/javase/8/docs/technotes/guides/security/SunProviders.html) — version Java 8. Check actual provider capabilities; newer APIs not assumed.

## NIST-203
[ML-KEM](https://csrc.nist.gov/pubs/fips/203/final) — version FIPS 203 final. Key encapsulation; consult current errata and implementation support.

## NIST-204
[ML-DSA](https://csrc.nist.gov/pubs/fips/204/final) — version FIPS 204 final. Digital signatures; consult current errata and implementation support.

## NIST-205
[SLH-DSA](https://csrc.nist.gov/pubs/fips/205/final) — version FIPS 205 final. Hash-based signatures; assess actual protocol support.

## ASVS
[OWASP Application Security Verification Standard](https://github.com/OWASP/ASVS/tree/v5.0.0_release) — version 5.0.0. Pinned standard: do not reuse 4.x numbering.

## Verified ASVS requirement mapping

Use the v5.0.0_release English requirement source; include the version in every finding.

- [V11.1.1](https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/docs_en/OWASP_Application_Security_Verification_Standard_5.0.0_en.json): review key lifecycle policy.
- [V11.2.1](https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/docs_en/OWASP_Application_Security_Verification_Standard_5.0.0_en.json): review validated crypto implementation.
- [V11.2.2](https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/docs_en/OWASP_Application_Security_Verification_Standard_5.0.0_en.json): review crypto agility and migration.
- [V11.4.1](https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/docs_en/OWASP_Application_Security_Verification_Standard_5.0.0_en.json): review approved cryptographic hashes.
- [V11.4.2](https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/docs_en/OWASP_Application_Security_Verification_Standard_5.0.0_en.json): review password KDF storage.
- [V12.1.1](https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/docs_en/OWASP_Application_Security_Verification_Standard_5.0.0_en.json): review TLS protocol configuration.
- [V12.2.1](https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/docs_en/OWASP_Application_Security_Verification_Standard_5.0.0_en.json): review external HTTP TLS without plaintext fallback.
- [V12.3.2](https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/docs_en/OWASP_Application_Security_Verification_Standard_5.0.0_en.json): review TLS client certificate validation.
- [V8.2.1](https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/docs_en/OWASP_Application_Security_Verification_Standard_5.0.0_en.json): review function-level permission.
- [V8.2.2](https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/docs_en/OWASP_Application_Security_Verification_Standard_5.0.0_en.json): review data-item permission.
- [V8.3.1](https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/docs_en/OWASP_Application_Security_Verification_Standard_5.0.0_en.json): review trusted-service authorization.
- [V7.2.1](https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/docs_en/OWASP_Application_Security_Verification_Standard_5.0.0_en.json): review backend session verification.
- [V3.3.2](https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/docs_en/OWASP_Application_Security_Verification_Standard_5.0.0_en.json): review SameSite by cookie purpose.
- [V3.5.1](https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/docs_en/OWASP_Application_Security_Verification_Standard_5.0.0_en.json): review anti-forgery protection.
