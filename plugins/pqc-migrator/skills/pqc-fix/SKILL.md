---
name: pqc-fix
description: Implement requested PQC remediation tasks, run application tests and baseline validation, and record compatibility blockers.
---

# Supervised remediation

Read sibling ../pqc-audit/SKILL.md first. Resolve its scanner relative to this skill. Review target tasks, runtime, application purpose and working tree; preserve unrelated user changes. If no baseline exists, audit first.

For authorized tasks establish application test results before edits. Confirm actual runtime APIs and current official vendor guidance. Upstream fix text is advisory. Distinguish key encapsulation, signatures, transport, storage and non-security checksums; never blindly replace RSA with ML-KEM or invent hybrid constructions.

Make scoped changes preserving required peer compatibility and data formats. Plan deployment, key lifecycle and rollback before production migration. Ask only for material missing decisions or actions beyond existing authorization. Run functional tests including tampering/verification failure where relevant, then node "<audit-skill-dir>/scripts/pqc.mjs" validate "<target>" --task T-001. Syntax checks alone are not functional verification.

Retry failed changes at most three times, record blockers and continue independent tasks. Revert only your own failed changes. Do not rescan to erase the baseline, rename literals to evade detection, or waive accepted risk without authorization and expiry. Production key rotation, history rewriting, publishing and pushes need authorization for those actions.

Finish with full application tests and full scanner validation. Report fixed, waived, open and blocked items separately, failures and external checks outstanding. Validator-updated checkboxes can include waivers; checked does not always mean remediated. Never claim quantum safety solely from passing validation.

For every completed remediation review, use sibling pqc-report to produce the full Markdown report and an FMW-styled Word copy by default, preserving all fixed, waived, open and blocked items and validation limits. Honor an explicit user format override. If Word generation or rendering is unavailable, retain Markdown and disclose the limitation.

For ADF changes, use sibling pqc-adf-security evidence and correction requirements. Link each patch to its finding and versioned reference. Require server-side authorization and cross-record negative tests where relevant; never infer access control from hidden controls. Unknown provider/runtime compatibility blocks automatic cryptographic replacement.

## Reusable review knowledge and offline mode

Read ../pqc-audit/references/review-and-corrections.md for interpretation, cross-layer tracing, correction acceptance and offline/online reference handling. This is bundled guidance, not automated whole-program authorization analysis. Honor plugin-only requests without browsing.

For a concrete AEAD correction shape inspect examples/aead-envelope.mjs. Its bundled test ../../test/aead-fix.test.mjs verifies round trips, altered ciphertext/tag/nonce/AAD, wrong keys and envelope errors. Adapt key retrieval, nonce policy, limits and data migration to the application; this is not an automatic RSA-to-PQ conversion.

## P-256 policy in 0.6.0

For elliptic-curve or certificate findings, read ../pqc-audit/references/elliptic-curve-policy.md. Apply the same rules across all supported languages and configuration files. Rules v6 assigns Critical policy priority to P-256 identifiers and parsed P-256 CA certificates, with explicit purpose, scope and evidence qualifications. The Chrome 2027-03-15 announcement applies to CA keys in chains; do not claim every P-256 match triggers that deadline. Other curve families remain separately classified.
