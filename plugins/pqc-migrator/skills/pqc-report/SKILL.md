---
name: pqc-report
description: Format an existing complete PQC audit or remediation report as a Word document using the FMW RCA visual design, preserving all content and evidence.
---

# PQC report presentation

This is the default final-report workflow for every completed PQC audit and remediation review. Produce both complete Markdown and FMW-styled Word unless the user explicitly requests another format. This visual standard must never reduce report content.

This skill changes appearance only. The complete reviewed Markdown report is authoritative. Never summarize, suppress, merge away or soften findings, counts, evidence, URLs, caveats, limitations or recommendations to fit the template. Do not impose incident RCA conclusions, a root-cause status or mandatory six-section content on a PQC audit. Preserve the source section order and full text. Keep scanner observations, analyst findings and deployment unknowns distinct.

Read ../../assets/REPORT-FORMAT.md. The plugin bundles its own customer-neutral reference and formatter; no FMW plugin installation or creator-specific path is required. Resolve paths relative to this skill, not the working directory. Write report output into a new revision folder in the user's workspace, never into the plugin cache. Keep prior reports unchanged.

Use the host's Documents workflow and bundled Python when available. The formatter requires Python 3.9+ and lxml; the scanner remains Node-only. When a capability is missing, preserve Markdown and disclose the exact Word/rendering limitation rather than silently truncating or renaming text as DOCX.

Run:

    python "<plugin-root>/scripts/format_report.py" "<complete-report.md>" --output "<case>/output/r001" --case-id "<id>" --revision r001 --date "<actual date and timezone>" --subject "<short cover subject>" --detail "<short cover detail>" --environment "<environment label>"

The full original title remains in the body; short cover labels must not replace or remove it. The output contains PQC_Audit_Report.docx, byte-identical PQC_Audit_Report.md and CONTENT_INTEGRITY.json. The formatter rejects unsupported embedded HTML/images rather than dropping them. Extend formatting for such content or use the document workflow to preserve it. Do not delete unsupported source content to make the formatter pass.

Verify source hash, full ordered block/table-cell equivalence and unchanged template artwork/styles/theme. The integrity manifest checks content, not visual quality. Render the final DOCX, inspect every page, fix overflow/spacing without removing content, and record fonts and any field-refresh limitations. Template branding does not imply Oracle authorship, endorsement, approval or certification. Never claim visual QA without actual inspection. Keep machine-readable findings and evidence files intact alongside the report; Word does not replace them.

Render findings in cryptography/PQC, security, then other-practices order. Every finding must include exact source lines or XML elements (binary artifacts use hashes), affected role/resource/operation, evidence status, proposed correction, versioned reference and justification, validation and rollback, and separate fix status. Preserve any prior full report as a clearly labeled historical appendix when extending it.
