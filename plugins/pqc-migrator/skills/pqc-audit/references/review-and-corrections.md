# Reusable review and correction method

Use this reference after the deterministic scan. These instructions are reusable review knowledge, not model training or proof of exhaustive automatic detection. The scanner reports lexical patterns, with limited same-file context. Aliases, wrappers, multiline constructions and dynamic configuration require review.

## Offline and online modes

If the user requests plugin-only/offline work, use the bundled rules, references and supplied source. Do not browse or refresh dependencies. Identify recommendations as based on bundled references; do not claim their currency or vendor certification. Online verification is separate: consult the authoritative target-version document, record the section and access date, and distinguish it from the snapshot. Never silently add internet findings to a plugin-only audit.

The source register for prior Oracle, Spring and repository work is in ../../pqc-adf-security/references/source-register.json. Consult ../../pqc-adf-security/references/corpus-lessons.md for architectures and review boundaries. Supplementary cryptographic sources are in crypto-sources.json. Previous saved reports are evidence of those scoped reviews, not a claim that every line in every repository became a detection rule.

## Interpret and trace

For each task, cite exact source lines and identify: operation (encrypt, decrypt, sign, verify, key exchange, hash or password storage); attacker-controlled entry; server-side check; record/data access; affected role; data lifetime; deployment assumptions. Use confirmed in source, runtime verification needed or insufficient evidence. A confirmed API or configuration pattern does not establish exploitation or reachability. Preserve raw observation counts separately from grouped remediation tasks and analyst findings.

Cryptography comes first, security second, other practices third. Assess authentication and authorization in every relevant layer, not just UI. Trace a sensitive operation from its page/endpoint through controller, binding and service into SQL/records. A hidden button or allowed task flow does not establish authorization on a directly invoked method. If no evidence exists, say so; do not invent an exploitable defect.

## Corrections and acceptance examples

| Evidence | Proposed change | Acceptance / limitation |
|---|---|---|
| Literal key | Managed secret/keystore lookup, rotation and versioned key IDs | Test missing/denied key access without logging secrets; verify old-data migration. Moving a literal to another committed file is not a fix. |
| ECB or unauthenticated CBC | Supported AEAD construction and versioned envelope | Round-trip empty and binary inputs; reject altered tag, ciphertext and associated data; test wrong key, nonce uniqueness policy and restart behavior. No cipher-name-only substitution. |
| RSA1024 | Supported interim key size and separately planned PQ migration | Reissue keys/certificates, test peers and old ciphertext migration. RSA2048/3072 remains quantum exposed. |
| RSA v1.5 encryption | OAEP with explicit compatible digest/MGF1 parameters as interim step | Test both peers and error handling; do not claim a padding oracle from a padding constant alone. Signature padding is a different operation. |
| Spring custom login writes SecurityContext | Integrate target-version authentication provider, context persistence and session strategy | Test failed credentials, session fixation, logout invalidation and direct unauthorized requests. Do not transplant a modern filter example into old ADF/Payara unchanged. |
| ADF binding reaches update/export | Server-side permission and record scope at reachable business operation | Negative tests for anonymous, wrong role, other owner/tenant and direct service calls, plus permitted operation. Missing SQL schema means record enforcement remains unverified. |

Apply fixes only within the user's requested scope. Preserve a baseline and reversible patch. Explain prerequisites and compatibility, run relevant functional and negative tests, and separate proposed, applied, tested and deployed states. pqc-fix is supervised editing; it is not an unattended universal rewrite engine. A scan becoming clean does not prove the application still works.

Oracle WebLogic/ADF 12.2.1.4 on JDK8 requires target-version provider and certification checks. New JDK features or PQ algorithms cannot simply be inserted into this runtime. A proxy's supported handshake must be observed; TLS1.3 alone proves no PQ negotiation. OIM is excluded from the maintained framework scope.
