---
name: pqc-adf-security
description: Review cryptography and PQ readiness across Oracle ADF layers, then trace authentication, authorization and data access with line-level evidence and justified correction plans. Use for ADF, JSF, OPSS or WebLogic application audits; runtime enforcement needs deployment evidence.
---

# ADF cryptography and security review

Priority is cryptography/PQC, then security, then other engineering practices. Read references/review-method.md and references/sources.md. Use references/corpus-lessons.md for tested examples and their limits. This skill extends the original PQC Migrator scanner; it does not replace its crypto rules or turn a source review into vendor certification.

Run sibling pqc-audit first, preserving its baseline. Record source commit, full/sparse checkout, missing binaries, archives and skipped files. Use the four verification gates from sibling pqc-audit/references/oracle-12c.md for an Oracle 12c target. Never equate a zero-match scan with PQ readiness.

Collect supplemental structural evidence using Python 3.9+ and lxml:

    python "<this-skill>/scripts/adf_evidence.py" "<source-root>" --output "<outside-source>/adf-evidence.json"

Output must be outside source and new. The collector records namespace-aware XML elements, line numbers, role membership, grants, bindings, BC components and lexical Java call-site candidates. It does not load external DTDs/entities or export credential contents. It does not infer a call graph or prove access control. Review coverage_issues and external_dtd_not_loaded; DTD defaults are not resolved. Counts can include compiled/build copies. Sparse files and packaged binaries remain coverage gaps.

For every sensitive operation trace entry point -> flow/page grant -> binding -> backing bean or AM method -> VO/EO/SQL -> accessible records. Record each missing edge explicitly. For each cryptographic use record purpose, algorithm, provider, key source/lifecycle, data lifetime, peer and protected connection leg. Inventory infrastructure crypto even when absent from source.

Every finding must have: source_repository and full source_revision commit; id; category (cryptography-pqc, security, other-practices); evidence status (confirmed in source, runtime verification needed, insufficient evidence); affected role, resource and operation; entry_point, server_check and data_access; exact evidence file and one-based line or XML locator; impact; proposed correction; reference-based justification; validation and rollback; fix_status (proposed, applied and tested, blocked, not applicable). Missing checks should say unknown/insufficient evidence, not be invented. A confirmed source fact is not a demonstrated exploit. Binary evidence uses artifact hash and no invented line number. Redact secrets, not the existence of a finding.

Save reviewed records as findings-reviewed.json and run:

    python "<this-skill>/scripts/adf_evidence.py" "<source-root>" --validate-findings "<findings-reviewed.json>"

Validation checks the evidence contract and file/line bounds, not correctness of the analyst conclusion. References need HTTPS URL, product/standard version and section or exact requirement ID. Cite the pinned commit in the narrative. Include every finding and its complete correction rationale in the full Markdown and FMW-styled Word report using sibling pqc-report. Report independent scanner and manual counts. Never merge away a finding to fit the presentation.

An audit authorizes correction proposals, not application edits. If remediation is requested, use sibling pqc-fix, establish a baseline, patch only the authorized scope and verify functional, negative, cross-role and cross-record behavior. Do not label proposals as applied. Block provider/algorithm changes when target compatibility or peer support is unknown. Never rewrite Oracle product JARs, OPSS/domain encryption files or production keys. Existing authorization still controls publishing and production actions.
For an ADF application's demonstrated deployment or cryptographic dependencies, read references/deployment-crypto-review.md. This remains an ADF audit; do not expand into unrelated product assessments. The collector also records allowlisted ADF context parameters and SQL Java call-spec candidates. These are evidence aids, not effective deployment or grant verification.

Maintain references/source-register.json and source-register.md as the ADF source provenance record. Record original and resolved URLs, review scope/date, exact repository commit or document version, adopted contribution, limitations and test evidence. Keep prior records and append history events. A registered URL does not mean the complete document or repository was audited. Use the user's scope when admitting sources; do not import unrelated guidance. Never copy sample keys, credential values, third-party JARs or full manuals into the plugin.

## Reusable review knowledge and offline mode

Read ../pqc-audit/references/review-and-corrections.md for interpretation, cross-layer tracing, correction acceptance and offline/online reference handling. This is bundled guidance, not automated whole-program authorization analysis. Honor plugin-only requests without browsing.

## P-256 policy in 0.6.0

For elliptic-curve or certificate findings, read ../pqc-audit/references/elliptic-curve-policy.md. Apply the same rules across all supported languages and configuration files. Rules v6 assigns Critical policy priority to P-256 identifiers and parsed P-256 CA certificates, with explicit purpose, scope and evidence qualifications. The Chrome 2027-03-15 announcement applies to CA keys in chains; do not claim every P-256 match triggers that deadline. Other curve families remain separately classified.
