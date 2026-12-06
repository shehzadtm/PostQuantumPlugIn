# Release 0.5.0 verification record

Previous release: 0.4.3. Work started 6 December 2026. No application deployment or production fixes are implied by these checks.

| Phase | Success measure | Evidence / status |
|---|---|---|
| 1 Inventory | Saved reviews mapped to shipped resources or explicit gaps; original release preserved | INCORPORATION-REGISTER.md; previous release ZIP retained |
| 2 Reusable review guidance | Cross-layer tracing and correction examples callable from installed skills | PASS: all four skill entrypoints route to review-and-corrections.md; Spring/Payara follow-up incorporated; generic-report guidance contract tested |
| 3 Detection | Dedicated crypto weaknesses detected with negative controls, exact lines and secret redaction | PASS: 46 Node tests across original, new practices and AEAD suites; corpus covers every rule; ADF key metadata and display-label false positives corrected |
| 4 References | Bundled source register, version qualifications and offline/online modes | PASS: existing 50-entry source register retained; crypto-sources.json adds four curated sources; installed guidance distinguishes offline/online and unverified upstream advice |
| 5 Reporting | Generic CSS tables, original source provenance, content equivalence and visual QA | PASS: 30 Python tests across evidence, boundaries, tabulation, format and generic adapter; neutral template hash unchanged; local Java/Rust report 38 pages inspected and 1166 semantic items retained |
| 6 Corrections | Representative authenticated encryption round-trip and tamper rejection tests; limitations explicit | PASS: four JavaScript AEAD tests and one Rust/OpenSSL runtime test; ciphertext/tag/nonce/AAD/wrong-key negatives. No ADF production fix or PQ protocol migration claimed |
| 7 Regression | Original and new scanner, ADF, reporting and language tests run; sample audits regenerated | PASS: 25-check multilingual CI runner, Java8 job, Rust job, ADF suites; 12 existing repository checkouts scanned. See verification-050 summaries and CI links below |
| 8 Release | Version consistency, ZIP verification, installation and release links | Delivery record: release assets and external RELEASE-050-DELIVERY.json record archive verification and installed-cache smoke checks; release must exist before distribution is announced |

All application-runtime claims remain separate from scanner/fixture tests. Local user samples were not committed or uploaded. Their original bytes remain unchanged. Raw scanner observations are not counts of exploitable vulnerabilities.

Verified implementation CI at commit 27f90483229fecf0609b56ea0265fcc626c7890c:

- Multilingual runner and Java8: https://github.com/shehzadtm/PostQuantumPlugIn/actions/runs/47602894663
- Generic reporting and Rust: https://github.com/shehzadtm/PostQuantumPlugIn/actions/runs/47602894641
- ADF evidence/report regression: https://github.com/shehzadtm/PostQuantumPlugIn/actions/runs/47602894671
- Report format integrity: https://github.com/shehzadtm/PostQuantumPlugIn/actions/runs/47602894674

Subsequent release records include the final adapter reference correction and packaging checks. Repo regression counts are evidence of scanner behavior only: FOD retains two DES enumeration candidates requiring adjudication; zero matches in other sources do not clear the previously reviewed authentication or authorization findings.
