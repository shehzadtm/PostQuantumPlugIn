---
name: pqc-report
description: Format an existing complete PQC audit or remediation report as a Word document using the generic CSS table-based review layout, preserving all content and evidence.
---

# PQC report presentation

This is the default final-report workflow for every completed PQC audit and remediation review. Produce both complete Markdown and table-based Word unless the user explicitly requests another format. This visual standard must never reduce report content.

This skill changes appearance only. The complete reviewed Markdown report is authoritative. Never summarize, suppress, merge away or soften findings, counts, evidence, URLs, caveats, limitations or recommendations to fit the template. Do not impose incident RCA conclusions, a root-cause status or mandatory six-section content on a PQC audit. Preserve full source text and evidence. Organize current findings into tables, and retain prior full assessments as clearly labelled supporting context. Keep scanner observations, analyst findings and deployment unknowns distinct.

Read ../../assets/REPORT-FORMAT.md. The plugin bundles its own customer-neutral reference and formatter; no FMW plugin installation or creator-specific path is required. Resolve paths relative to this skill, not the working directory. Write report output into a new revision folder in the user's workspace, never into the plugin cache. Keep prior reports unchanged.

Use the host's Documents workflow and bundled Python when available. The formatter requires Python 3.9+ and lxml; the scanner remains Node-only. When a capability is missing, preserve Markdown and disclose the exact Word/rendering limitation rather than silently truncating or renaming text as DOCX.

Run:

    python "<plugin-root>/scripts/format_report.py" "<complete-report.md>" --output "<case>/output/r001" --case-id "<id>" --revision r001 --date "<actual date and timezone>" --subject "<short cover subject>" --detail "<short cover detail>" --environment "<environment label>" --target-name "<repository or application name>"

The full original title remains in the body; short cover labels must not replace or remove it. The output contains target-specific DOCX and byte-identical Markdown files plus CONTENT_INTEGRITY.json. Names include the target, UTC generation timestamp, revision and a random suffix, for example WebGoat_Cryptography-Security-Review_<timestamp>_r001_<id>.docx. Use --target-name for the actual audited repository/application, irrespective of language. The manifest and CLI JSON return exact paths; downstream consumers must use those paths, never assume a fixed filename. The formatter refuses an existing output directory and never overwrites an earlier report. Keep earlier reports unchanged. The formatter rejects unsupported embedded HTML/images rather than dropping them. Extend formatting for such content or use the document workflow to preserve it. Do not delete unsupported source content to make the formatter pass.

Verify source hash, full ordered block/table-cell equivalence and unchanged template artwork/styles/theme. The integrity manifest checks content, not visual quality. Render the final DOCX, inspect every page, fix overflow/spacing without removing content, and record fonts and any field-refresh limitations. Template branding does not imply Oracle authorship, endorsement, approval or certification. Never claim visual QA without actual inspection. Keep machine-readable findings and evidence files intact alongside the report; Word does not replace them.

Render findings in cryptography/PQC, security, then other-practices order. Every finding must include exact source lines or XML elements (binary artifacts use hashes), affected role/resource/operation, evidence status, proposed correction, versioned reference and justification, validation and rollback, and separate fix status. Preserve any prior full report as a clearly labeled historical appendix when extending it.

## Default review skeleton from version 0.4.0

Use document control, executive overview, scope and rating legend, findings and proposed corrections, detailed finding tables, then the complete supporting assessment context. This skeleton adapts a user-supplied configuration review; no customer data, contacts, topology, screenshots or private document are bundled.

Use Critical, Serious, Medium and Low as severity ratings. Severity is separate from cryptography/security/other-practices category, evidence status and correction status. Require severity_basis for each record; state exposure assumptions. Map original scanner High to Serious only in presentation and preserve raw scanner labels and counts. Do not invent severity or promote a verification gap to a confirmed vulnerability.

Generate the complete tabular Markdown from validated findings JSON and full context:

    python "<plugin-root>/scripts/tabulate_findings.py" "<findings-reviewed.json>" --context "<complete-context.md>" --output "<new-tabulated-report.md>" --title "<specific assessment title>" --date "<date and timezone>"

Then format that Markdown with format_report.py above. Use the summary table for category, severity and full proposed corrections; detailed two-column tables carry every role/resource/operation, evidence line, server/data path, rationale, reference, validation and rollback. Do not compress the full record into a crowded wide table. Color supports the severity text; never use color alone. Render and inspect every page, including repeated table headers and split rows. Source URLs are retained and emitted as clickable Word hyperlink fields.

## Source and test provenance

Start every report body, immediately after its specific title and before the executive overview, with a Source and test provenance table. Identify each assessed repository URL or local-only source, exact reviewed commit, analyzed folder or subdirectory, review date, analysis/test environment, checks actually performed and their evidence paths or run URLs. Distinguish the application's runtime testing from plugin regression tests. State unperformed deployment, authorization or PQ handshake checks explicitly. Never infer a pass from fixtures or fill unknown values with guesses. Include repositories with zero findings. For shared reports use a workspace-relative folder if the absolute path exposes private machine details, and label it accordingly.

Pass --provenance <provenance.json> to tabulate_findings.py. The object has sources (an array of repository, revision and folder objects), review_date, environment, checks, test_evidence and runtime_status text fields. Omitted values render as Not recorded, not as successful testing. Existing source evidence remains in each finding as well.

The distribution includes tests/ and language-samples/ for reproducible synthetic checks. These repository-level fixtures are distinct from the installed plugin's test/ suite and from external application runtime verification.

For a Git URL audit, preserve the original user-supplied URL (including /tree/<branch> and any requested subdirectory) as sources[].original_url in report provenance. Display it first as Original Git URL (primary source), followed by the verified commit and Local scan folder (secondary). Keep sources[].repository as the canonical repository root for commit-pinned file/line links. Never substitute the clone path for the original URL or invent a branch. If only local files were supplied, explicitly mark the Git URL as not provided. Redact authentication tokens if present in a supplied URL.

## Reusable review knowledge and offline mode

Read ../pqc-audit/references/review-and-corrections.md for interpretation, cross-layer tracing, correction acceptance and offline/online reference handling. This is bundled guidance, not automated whole-program authorization analysis. Honor plugin-only requests without browsing.

For a local-only lexical scan, scripts/scanner_report.py at plugin root converts findings.json, report.md and tasks.md into complete generic CSS tables without claiming manual or runtime validation. Run python <plugin-root>/scripts/scanner_report.py <scan-output> --source <input-root> --output <new-report-dir> --title <title>, then format Audit.md with format_report.py. Git repository reviews continue to use tabulate_findings.py with original URL and pinned revision. Both routes use the same neutral template.

## P-256 policy in 0.6.0

For elliptic-curve or certificate findings, read ../pqc-audit/references/elliptic-curve-policy.md. Apply the same rules across all supported languages and configuration files. Rules v6 assigns Critical policy priority to P-256 identifiers and parsed P-256 CA certificates, with explicit purpose, scope and evidence qualifications. The Chrome 2027-03-15 announcement applies to CA keys in chains; do not claim every P-256 match triggers that deadline. Other curve families remain separately classified.
