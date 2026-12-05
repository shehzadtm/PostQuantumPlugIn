# Scope

Apply this reference only to an ADF application and its demonstrated dependencies. Do not initiate standalone identity-management, database or general middleware assessments. Database Java, OSDT and WDT examples apply only when the audited ADF application calls or deploys through them. Exclude unrelated products from this release.

# ADF deployment and cryptographic boundary review

## Cryptography before other controls

### Database Java and SQL call specifications

Trace SQL LANGUAGE JAVA NAME declarations into the exact class and method, then resolve crypto constants, purpose, provider, key size and key handling. Verify database JVM version, schema ownership, EXECUTE grants, Java permissions, invoker/definer rights and caller identity in the test database. Source declarations alone do not establish effective grants.

crypto4ora is a classical RSA example, not a recommended PQ implementation. Its RSAUtil uses a bare RSA transformation and SHA1withRSA, and its SQL package exposes Java methods. Record provider-dependent defaults instead of assuming padding from a README. Separate the conventional SHA-1 signature issue from RSA quantum vulnerability. SHA1PRNG is a PRNG identifier, not proof a message is hashed with SHA-1. Do not copy sample keys or treat sample key material as confirmed live production secrets. No blind replacement with ML-KEM: encryption, key encapsulation and signatures have different contracts. Plan versioned formats, peer support, data migration, negative tests and rollback before an authorized change. Sources: CRYPTO4ORA; JAVA-JCA; JAVA-PROVIDERS; NIST-203/204/205.

### Oracle Security Developer Toolkit

Inspect oracle.security.crypto, AlgID and AlgorithmIdentifier usage as well as standard JCA calls. Trace CMS, XML signatures, SAML, certificates and trust validation where actually used. An API catalog contains legacy algorithms; supported API availability is not a modern recommendation or certification for the deployed Oracle runtime. Confirm toolkit JAR/provider version and each peer protocol. OSDT landing-page text mixes a 12.2.1.4 heading with 19c wording; retain that conflict and use exact chapter/runtime evidence. Sources: OSDT-PORTAL; OSDT-CRYPTO. No custom cryptographic implementation is introduced.

## ADF deployment configuration

### WebLogic Deploy Tooling

Review model YAML/JSON, variable sources, archives, filters, merged model precedence and the target WDT/WebLogic versions together. Record which values remain placeholders or external references. The Discover tool normally substitutes password placeholders and omits security-provider data unless explicit discovery options are used; missing data is a coverage limitation, not proof of an empty identity store. Treat generated models, properties and archives as potentially sensitive. Encryption tooling can mutate model files and needs separate authorized scope. validateModel checks model/artifact structure; it does not establish TLS negotiation, trust, role enforcement or PQ readiness. Validate deployed effective SSL/identity/trust settings and negative certificate tests independently. Source: WDT-MODEL, WDT-DISCOVER, WDT-ENCRYPT, WDT-VALIDATE at the pinned WDT commit. Do not apply a current WDT schema to an older target without compatibility evidence.

## ADF Faces configuration

Inspect automation.ENABLED, security.FRAME_BUSTING and ALLOWED_ORIGINS together. The 12.2.1.4 Faces guide documents that FULL test automation changes frame-busting behavior. Verify deployed configuration, legitimate framing requirements and response protections using allowed and disallowed origins. A source setting identifies a review need, not a proven clickjacking exploit. Review client/server state, session expiration and partial requests with the actual runtime. Sources: ADF-FACES-BOOK; ADF-12214. The collector exports only recognized enum values, never arbitrary context-parameter contents.

## Administration audit evidence and performance

Use the administration guide's Appendix C to plan runtime audit evidence across View, Controller, Model and Business Components. Verify audit policy, event generation, storage, retention and access; an event definition alone does not establish that logging is enabled. Source: ADF-ADMIN-PDF.

Treat tuning as the third priority. Chapter 9 of the FMW tuning guide identifies development/debug settings and ADF performance options. Measure representative load and partial-page workflows before and after a change; record baseline latency, memory and database load. Do not disable authorization, integrity controls, TLS or necessary audit evidence to obtain a performance gain. Changes to immediate processing, caching or state handling need functional and cross-user isolation tests, not an automatic best-practice rewrite. Source: FMW-TUNING-PDF.
