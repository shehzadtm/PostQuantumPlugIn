# CSS Post-Quantum Cryptography & Application Security Auditor 0.5.0

Adapted from areai51/PQC-Migrator commit c93218fbfd4508892523ea25a5992f56503ed3e3. The original licence and scanner attribution are retained. This repository contains the adapted plugin and synthetic test fixtures.

## Install

1. Keep this complete project folder and open it in Codex.
2. Restart Codex to discover .agents/plugins/marketplace.json.
3. In Plugins select **Local PQC Plugins**, then install **PQC Migrator**.
4. Start a new chat in this project and select the plugin.
5. Ask: **Use PQC Migrator to audit only sample-repo. Keep intentional findings visible; write the assessment and do not fix code.**

Local marketplace availability depends on client and policy. Actual UI installation remains an acceptance check; creating the package is not proof it is installed. If the source does not appear, record the client version and Plugins screen. Do not edit plugin caches manually. A direct fallback test is to ask Codex to read plugins/pqc-migrator/skills/pqc-audit/SKILL.md and audit sample-repo; that is not an installation test.

This package uses the supported .codex-plugin/plugin.json compatibility manifest. Packaging reference: https://developers.openai.com/plugins/build/plugins

## Tests (Node 18+)

Run from the project root:

    node sample-repo/legacy-crypto.mjs
    node plugins/pqc-migrator/skills/pqc-audit/scripts/pqc.mjs scan sample-repo
    node plugins/pqc-migrator/skills/pqc-audit/scripts/pqc.mjs validate sample-repo
    node tests/integration.mjs

Scan creates/overwrites a baseline; thereafter use validate. The deliberate sample should fail validation with open RSA and weak-hash findings. This is expected. No keys are saved and no network requests are made. Do not deploy these samples.

Multilingual source fixtures are in language-samples/. They are static scanner inputs and runnable examples where dependencies are available, not PQ replacements. See docs/BUILD-AND-FEASIBILITY.md and test-output/ for evidence.

## Full six-language execution

Run `node tests/run-all.mjs` in the supplied Codespace. See docs/CODESPACES.md and docs/TEST-RESULTS.md. The runner reports missing runtimes as gaps, not passes.

## Oracle 12c audit profile (0.1.1)

Targets WebCenter/ADF/WebLogic 12.2.1.4 with Java 8 for audit planning. Read docs/ORACLE-AUDIT-STATUS.md before interpreting results. Run `node tests/oracle-audit.mjs` for synthetic static checks. CI also executes Java 8 fixtures; no live Oracle deployment has been tested.

## FMW report appearance in version 0.2.0

Use `pqc-report` to format a complete audit in the supplied FMW RCA visual style. This is appearance only: no findings, counts, evidence, caveats or recommendations may be suppressed. It preserves the complete Markdown report and produces a Word file plus a content-integrity record. See plugins/pqc-migrator/assets/REPORT-FORMAT.md. Word formatting requires Python 3.9+ and lxml; scanning still requires only Node. Render and inspect every page before presenting a Word report as visually verified.

## ADF UI coverage in version 0.2.1

The scanner now includes JSP, JSPX, JSFF, JPR, JWS, CPX, WSDL, HTML and XHTML. Rules version 3 signals this expanded detection surface; existing baselines remain valid for validation, with a newly detectable warning. Algorithm matching and upstream advisory text are otherwise unchanged. Added ADF UI guidance covers module/data provenance, archive boundaries, active endpoints versus XML namespaces, JSF/ADF authorization and dependency/version evidence.

Run `node tests/adf-ui.mjs` for nine extension tests and a baseline-upgrade regression. This is pattern coverage, not semantic ADF analysis or a live Oracle deployment test. Complete Markdown and FMW-styled Word reports remain the default. Earlier test records describing an unchanged scanner refer to releases before 0.2.1.

## Version 0.3.0

Adds the pqc-adf-security skill, 18 additional source extensions, structural evidence collection, pinned source-line finding validation and complete ADF corpus and UI Kit reviews. Python 3.9+ with lxml is required for the new collector; the original scanner uses Node 18+. Install Python dependencies in an isolated environment if missing.

For an existing pqc-local marketplace installation, refresh with `codex plugin add pqc-migrator@pqc-local`, then restart Codex and confirm version 0.3.0. Keep the marketplace source folder available. Do not manually edit the installed cache.

Reports: docs/audits/ADF-CORPUS-030.md and docs/audits/APPS-CLOUD-UI-KIT-030.md. Corrections are proposals; Oracle deployment and PQ handshakes remain untested. The skill extends the original plugin and does not retrain the model.

## Version 0.4.0 ADF evidence update

Extends the existing ADF skill; no unrelated identity-management product skill is included. Adds safe ADF context-parameter evidence, lexical SQL-to-Java call references and Oracle crypto API candidates for demonstrated ADF dependencies. The crypto scanner and rules version 4 remain unchanged from 0.3.0.

The maintained source register is plugins/pqc-migrator/skills/pqc-adf-security/references/source-register.md with a JSON counterpart. It records URLs, pinned commits or document versions, review date, scope, contribution and limits. Guidance covers ADF framing/test automation, deployment-model evidence, audit events and measured performance checks after cryptography and security.

Eight additional tests are in tests/adf-boundaries.test.py. Run with Python 3.9+ and lxml alongside tests/adf-evidence.test.py and the Node suite. No downloaded application or database package is executed by these tests.

Refresh an existing installation with `codex plugin add pqc-migrator@pqc-local`, restart Codex, and verify 0.4.0. Prior reports retain their original assessment versions. See docs/ADF-040-TEST-PLAN.md.

## Report presentation

Version 0.4.0 uses a customer-neutral configuration-review skeleton: document control, executive overview, scope/rating legend, findings with proposed corrections, complete detail tables and supporting context. Ratings are Critical, Serious, Medium and Low. Evidence status and fix status are separate. The private example document is not bundled. The technical install identifier remains pqc-migrator.

Current tabulated demonstrations are docs/audits/ADF-CORPUS-040.md and docs/audits/APPS-CLOUD-UI-KIT-040.md. tabulate_findings.py requires reviewed records with severity and severity_basis, and preserves complete supporting context. format_report.py supplies readable tables, severity fills and clickable source hyperlink fields.


## Version 0.5.0

Adds six separately tested checks: symmetric ECB, RSA PKCS#1 v1.5 encryption padding, RSA below 2048 bits, embedded cryptographic keys, static CBC IV and static GCM nonce. Keeps quantum exposure separate from classical weaknesses. The installed plugin bundles review/correction guidance, an incorporation register in this distribution, source references with offline/online modes, generic CSS Word tables, a local scanner-to-report adapter, and authenticated-encryption correction examples.

New detection remains lexical and limited to tested API patterns. ADF metadata such as PrimaryKey and credentialStoreKey is not a cryptographic key finding. Cross-layer authorization review is agent-guided, not an automatic full call graph. Application deployment, real PQ handshakes, production key migration and all-path record authorization remain outside fixture test claims. OIM is excluded.

The scanner supports the existing multilingual extension inventory. Runtime fixtures cover Java, Python, JavaScript, C, C++, C# and now Rust; this does not imply complete semantic analysis or automatic fixes for each language. Read docs/INCORPORATION-REGISTER.md and docs/RELEASE-050-STAGES.md for the exact incorporation and verification record. Suggestions, corrections, additional fixtures and new framework evidence are welcome.

For an existing local marketplace pointing to this folder, use `codex plugin add pqc-migrator@pqc-local`, restart Codex and verify 0.5.0. New users extract the complete distribution, run `codex plugin marketplace add "<extracted-folder>"` then `codex plugin add pqc-migrator@pqc-local`. Preserve the extracted source folder. Technical ID remains pqc-migrator; no ChatGPT public-gallery listing is claimed.

## Version 0.6.0

Adds Critical P-256 policy detection across supported languages, parsed CA versus leaf certificate classification, verified Chrome/GTS guidance, and target-specific Word/Markdown filenames with timestamps and unique suffixes. See docs/RELEASE-060.md for policy boundaries, tests, installation and migration notes.

## Version 0.6.1 — collaboration and Java ECC coverage

See the [team invitation](docs/TEAM-COLLABORATION.md), [release notes](docs/RELEASE-061.md), and [bundled repository register](plugins/pqc-migrator/skills/pqc-audit/references/tested-repositories.md). The Java matrix adds 63 asserted cases and three documented limitations; sample JCA runtime checks are separate from third-party lexical probes. Please contribute reproducible issues, missing checks and feature suggestions.
