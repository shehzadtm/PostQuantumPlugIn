# Review method and reference mapping

## First Cryptography and PQC

Map browser-to-edge TLS, edge-to-WebLogic, service-to-service SOAP/REST/T3, JDBC/LDAP, WebCenter/RIDC, storage, signing and identity/session protection separately. An HTTPS browser connection cannot establish protection on downstream legs. At each leg identify endpoints, provider/JDK/patch, certificate algorithms, trust validation, key exchange, fallback, key management, data sensitivity and required protection lifetime. Mark runtime negotiation unknown without handshake evidence. Sources: WLS-TLS, WLS-HOST, WLS-JSSE, ASVS 5.0.0 V12.1.1, V12.2.1, V12.3.2.

Trace JCA/JCE use through beans, AM implementations and dependencies, including dynamic algorithm/provider lookup. Distinguish key encapsulation from encryption and signatures, password KDFs from general hashes, and demo randomness from security randomness. Review key generation/storage/rotation, nonce/IV uniqueness and authenticated encryption with real tamper tests. Do not infer RSA encryption from any RSA token. Sources: JAVA-JCA, JAVA-PROVIDERS, ASVS V11.1.1, V11.2.1, V11.2.2, V11.4.1, V11.4.2.

NIST ML-KEM establishes shared secrets; ML-DSA and SLH-DSA are signatures. Verify current errata and provider availability, encodings and peers before a design. Do not invent hybrids or paste newer JDK APIs into Java 8. TLS 1.3 is not proof of PQ key exchange. Oracle WebLogic JSSE/provider restrictions and patch requirements must be checked separately from algorithm standards. Sources: NIST-203/204/205, WLS-JSSE, JAVA-PROVIDERS.

OPSS identity, policy, credential and keystore services have different purposes. Review stores, configured access and lifecycle without dumping credentials or changing vendor encryption. A reference to a keystore is not proof that private keys are committed, and a protected field is not proof of adequate runtime key management. Database TDE and listener encryption need actual database/network evidence; their absence from an ADF repo is an unknown, not a confirmed insecure database. Sources: OPSS-STORES, OPSS-PROPERTIES.

## Second Authentication and authorization

Read adf-config.xml, jazn-data.xml, jps-config.xml, web.xml and weblogic.xml together. Trace identity/group -> application role -> resource/action; consider deployed mappings separately. Public login/registration grants can be intentional. Review anonymous-role, authenticated-role and test roles by intended operation, not name alone. Test users and policy-store settings require deployment review. Sources: ADF-12214 sections Creating Application Roles, Defining ADF Security Policies, Preparing the Secure Application for Deployment; OPSS-STORES.

For a bounded flow inspect its TaskFlowPermission. For top-level bound pages inspect page-definition RegionPermission. Direct servlets/services and alternate entry points need their own controls. Follow CPX page mappings, page definitions, iterators/actions and data controls into AM/VO/EO implementations. Hidden/disabled controls and routing decisions are not sufficient server authorization. Sources: ADF-12214 Defining ADF Security Policies; ASVS V8.2.1 and V8.3.1.

For reads, exports, inserts, updates and deletes, identify principal-derived ownership/tenant criteria and verify whether all paths apply them. EO permission grants do not automatically establish per-record tenancy. Bind variables mitigate injection only when actually used; they do not establish authorization. Follow database packages, triggers/VPD policies and datasource privileges when supplied. Missing DB policies mean insufficient evidence. Test same-role other-user records, changed row IDs, direct operations, rollback and AM pooling/passivation isolation. Sources: ADF-12214 How to Enable ADF Security for ADF Entity Objects; ASVS V8.2.2 and V8.3.1.

Review login/logout, session invalidation/rotation, cookies, CSRF and credential storage. Client-side JSF state saving is not by itself a missing integrity check. Custom login, native ADF Security and Spring Security/ADF Essentials need different enforcement traces; Payara examples do not prove WebLogic behavior. Sources: ASVS V7.2.1, V3.3.2, V3.5.1, V11.4.2; ADF-12214 Creating a Login Page.

## Third Other practices

Compare README claims with JPR/JWS/JSF descriptors, dependency manifests, source/build duplicates and actual licensed runtime versions. Check dependencies against current primary maintainer advisories and reachable inputs; version exposure is not automatically an exploit. Use ojaudit only when the matching JDeveloper tool exists; preserve its profile/version/results. It supplements code review and cannot prove authorization, record isolation, PQ negotiation or deployment success. Sources: JDEV-AUDIT-1412 (newer tool reference), ADF-SUMMIT.

## Correction and verification discipline

A correction must explain the unsafe behavior it changes, the cited requirement it satisfies, prerequisite configuration/provider support, residual uncertainty, and how to test or roll back. If secure configuration or credentials are missing, propose placeholders and a deployment procedure; never fabricate endpoints, keys or access policies. Tests should demonstrate legitimate operation plus denied unauthorized/tampered cases. Never recommend disabling hostname verification, relaxing disabledAlgorithms or granting every user a test role to make tests pass.

Priority controls review order; it must not hide an urgent non-PQ security defect. Keep evidence status, risk severity and fix status as independent fields. Report unassessed layers even if the scanner exits zero.