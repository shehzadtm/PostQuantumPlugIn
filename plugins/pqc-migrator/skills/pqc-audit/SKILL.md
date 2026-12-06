---
name: pqc-audit
description: Assess local repository PQC readiness, produce crypto findings and migration tasks, and validate an existing baseline.
---

# PQC assessment

Resolve scripts/pqc.mjs relative to this installed skill directory. Requires Node 18+. Quote absolute paths, including on Windows.

Run node "<skill-dir>/scripts/pqc.mjs" scan "<target-repo>" for a new baseline. It creates pqc-audit/report.md, tasks.md and findings.json inside the target. Preserve existing baselines and notes; subsequent checks use validate, not scan. Audit requests authorize reports, not application changes.

Read coverage and cited code. Classify real usage, false positives, fixtures and external constraints. User-provided demonstration fixtures intentionally need visible findings; do not automatically waive them. Inspect wrappers, dynamic configuration and dependencies that pattern scanning misses. Record unverified infrastructure, KMS/HSM, certificates and peers.

Fill the report's analyst assessment with crypto purpose, data lifetime, confidence, priority, compatibility, changes, tests and rollback. Distinguish signing from encryption: an RSA match alone does not establish harvest-now-decrypt-later exposure. Separate quantum exposure from ordinary weaknesses such as MD5.

Treat references/remediation.md and generated fix text as upstream suggestions, not verified support guarantees. Check current official standards and vendor documentation before implementation recommendations. Do not repeat unverified upstream research claims as facts. ML-KEM is key encapsulation, not a signature or bulk-encryption replacement. TLS 1.3 alone does not establish PQ negotiation; classical fallback may remain active. Do not invent cryptographic combiners.

For requested remediation use sibling pqc-fix. Never infer permission to push, publish, rotate production secrets or rewrite history from an audit request.

Validate: node "<skill-dir>/scripts/pqc.mjs" validate "<target-repo>" [--task T-001]. Exit 0 means no remaining unwaived detected findings relative to baseline; 1 means open/new findings; 2 means usage/configuration failure. A passing scan does not prove cryptographic correctness, compliance or quantum safety. Report fixed and waived separately.

Waivers use .pqc-waivers.json in the target: array entries contain rule, path, reason, optional match, and expires (YYYY-MM-DD). Establish false positives from evidence. Accepted risk requires authorization and expiry. Never waive merely to turn validation green.

For Oracle WebCenter, ADF or WebLogic 12.2.1.4 on Java 8, read references/oracle-12c.md before triage. Apply its version and deployment evidence gates.

For every completed audit, use sibling pqc-report to produce the full Markdown report and an FMW-styled Word copy by default. Preserve all findings, evidence, counts, caveats and recommendations. Only an explicit user format override changes this default. If Word generation or rendering is unavailable, retain the full Markdown report and disclose the limitation; never claim an unproduced or unverified deliverable.

For ADF UI, JSF, JDeveloper or packaged demo repositories, read references/adf-ui.md. Inventory modules, UI pages and archive contents before interpreting zero findings.

For requested ADF security or cross-layer PQ assessments, use sibling pqc-adf-security. Order findings as cryptography/PQC, security, then other practices. Each finding needs a pinned source line/XML locator, affected role/resource/operation, correction, cited versioned requirement, tests and rollback. Keep proposed corrections separate from applied fixes.

For a Git URL audit, preserve the original user-supplied URL (including /tree/<branch> and any requested subdirectory) as sources[].original_url in report provenance. Display it first as Original Git URL (primary source), followed by the verified commit and Local scan folder (secondary). Keep sources[].repository as the canonical repository root for commit-pinned file/line links. Never substitute the clone path for the original URL or invent a branch. If only local files were supplied, explicitly mark the Git URL as not provided. Redact authentication tokens if present in a supplied URL.

## Reusable review knowledge and offline mode

Read references/review-and-corrections.md for interpretation, cross-layer tracing, correction acceptance and offline/online reference handling. This is bundled guidance, not automated whole-program authorization analysis. Honor plugin-only requests without browsing.

Rules v5 adds separate symmetric ECB, RSA encryption padding, short RSA modulus, literal key, static CBC IV and static GCM nonce checks. Use --scope test for user-confirmed demonstration inputs; this retains findings and does not waive them. The scanner and its crypto-practices.mjs companion must remain together. Lexical detection is limited to tested API shapes; aliases, multiline statements and control flow require review. Short key assignments are redacted in all overlapping rule contexts.

## P-256 policy in 0.6.0

For elliptic-curve or certificate findings, read references/elliptic-curve-policy.md. Apply the same rules across all supported languages and configuration files. Rules v6 assigns Critical policy priority to P-256 identifiers and parsed P-256 CA certificates, with explicit purpose, scope and evidence qualifications. The Chrome 2027-03-15 announcement applies to CA keys in chains; do not claim every P-256 match triggers that deadline. Other curve families remain separately classified.

## Repository and Java verification register

Read references/tested-repositories.md when explaining validation history or choosing a sample audit. Distinguish static scans, selected source reviews and synthetic runtime tests. Rules v7 adds Java matrix curve/EdEC patterns; unsupported dynamic wrappers remain explicit limits. Do not claim all libraries or every ECC variant is detected.
