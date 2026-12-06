# Elliptic curve and browser trust review

Applies to every supported source language and configuration format, not only Java or ADF. Reference check: 6 December 2026. Rules v6, plugin 0.6.0.

## Verified policy and boundaries

Google's Chrome Security Team announced on 3 December 2026 that Chrome intends to distrust P-256 CA keys in website certificate chains from 15 March 2027. Review every intermediate and root in the actual served/validated chain. A server's P-256 leaf key, application signature, ECDH operation or source-code identifier alone does not establish this CA-chain condition. The announcement separately recommends moving server keys away from P-256 and adopting hybrid key agreement. Do not claim an observed mathematical break, deployed browser failure or applicability to all elliptic curves from this policy.

Official source: https://blog.google/security/keeping-https-connections-safe-in-chrome/

GTS also announced changes to its issuing CA defaults. Follow the current CA/provider transition instructions and validate renewals; replacing a root while leaving a P-256 intermediate is insufficient. Source: https://developers.google.com/public-key-infrastructure/updates/december2026-issuing-ca-defaults

## Prioritization and identifiers

The requested plugin policy assigns Critical triage priority to P-256 matches (`ec-p256-policy`) and parsed P-256 CA certificates (`ec-p256-ca`). Clearly label this policy basis. A Critical pattern is not an independently confirmed vulnerability. Preserve scope, source line, confidence and evidence status; fixtures and documentation require adjudication, not automatic deletion or silent waivers.

Recognize P-256/P256, secp256r1, prime256v1, nistP256/nistp256, NIST_P256, OID 1.2.840.10045.3.1.7, ES256 (P-256 JWS), Go CurveP256, Swift P256, Rust p256 and provider constants such as ECC_NIST_P256, EC_SIGN_P256_SHA256 and ECDSA_P256_SHA256. These represent names/API forms, not different curves. ES256K and secp256k1 are different; P-384, P-521, Brainpool and the Curve25519/Ed25519 families also remain separate inventory rules. Do not apply the P-256 CA cutoff to them. A literal 256 or generic EC/ECDSA API alone is insufficient to infer P-256.

The scanner retains a separate P-256 fallback on a hybrid configuration line, but does not misclassify the combined standardized group SecP256r1MLKEM768 itself as classical-only. Actual negotiation must be measured. General language support is lexical coverage, not full compiler or dataflow understanding. Computed aliases, dependency internals, binary DER/PKCS12/JKS contents, remote chains and platform keystores need explicit additional evidence. PEM X.509 parsing distinguishes CA:true from end-entity keys using the public key curve, not the certificate's issuer signature algorithm. A CA:true file does not prove public trust or live deployment.

## Finding and correction contract

Record the normalized curve, operation (CA signing, application signing, key agreement or unknown), artifact role, source line/hash, environment, chain position and trust/deployment evidence. Use confirmed in source for parsed/source facts and runtime verification needed for network claims. Cite the date and exact official policy. Preserve the distinction between user-defined Critical priority and evidence-based exploitability.

For an affected deployed CA chain, coordinate certificate reissuance/chain replacement with the CA or hosting provider before the deadline. Verify every served intermediate, alternate client chains, browser trust, hostname validity, automated renewal and any pins. Do not edit signed certificates, disable validation or remove a trust anchor without impact review. A leaf-only replacement or hybrid TLS group does not repair the CA-chain issue.

For code, classify the operation first. Supported P-384/P-521 configurations may be interim classical transitions where the protocol/provider supports them; they are not PQ protection and must not be a blind string replacement. Signature migration and key-establishment migration require different standardized algorithms and compatibility testing. Retain functional, tamper-rejection, wrong-key, rotation, peer and downgrade tests plus a reversible migration plan. Audit-only requests do not authorize key rotation, production changes or automatic fixes.

## Java matrix update in 0.6.1

Rules v7 adds the explicitly tested SEC/X9.62 binary/older curves, SM2/FRP names and generic EdEC API identified by the Java matrix. These retain ordinary EC/signature priority; they do not inherit the P-256 CA cutoff. This is finite lexical coverage, not recognition of all curves or provider implementations. The published tests/java-ecc fixtures distinguish 63 asserted positive/negative cases from three unresolved dynamic/wrapper limitations. Third-party library snippets are source-shape probes only; only JCA runtime examples execute.
