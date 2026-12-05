# Local validation evidence — 2026-12-05

- Node 24.22.3: upstream suite 10/10 passed, then packaged suite 10/10 passed.
- Six-language scanner integration: 15/15 passed. Includes positive and negative controls for Java, Python, JavaScript, C, C++, C#; baseline preservation after remediation; new finding detection; expired/narrow/malformed waivers; demo execution and package checks.
- Java 17: both source samples compiled and executed. RSA verification and tampering rejection passed; SHA-256 known-answer control passed.
- JavaScript: both samples executed; signature/tampering and known-answer assertions passed.
- Python, C, C++ and C# execution not yet verified locally. Their scanner checks did pass. No C/C++ compiler or .NET SDK was found on PATH; Windows Python entries were aliases, not a verified runtime.
- Actual plugin installation in Codex and full Codespaces execution remain pending. Browser automation crashed before opening Codespaces.

Run node tests/run-all.mjs in the supplied Codespace to check all runtimes. It saves logs and JSON under test-output and returns nonzero for failed or unavailable checks. Source samples are deliberately classical fixtures, not production or PQ-safe examples.

Final upload-copy rerun: 15/15 integration checks passed after isolating temporary fixtures from the parent Git ignore rules using GIT_CEILING_DIRECTORIES. The original scanner remains unchanged.

## Final cloud acceptance

The complete workflow passed on 2026-12-05 for code commit cdff9b0dfc6d500351ed1627473ab76f99280ef5:
https://github.com/shehzadtm/PostQuantumPlugIn/actions/runs/47503031029

All 21 runner checks passed: upstream regression suite (10 tests), multilingual scanner integration (15 checks), original demo, and compilation/execution checks covering Java, Python, JavaScript, C, C++ and C#. Evidence upload also passed. Download pqc-test-results from that run for detailed logs. Earlier local runtime gaps above are now covered by the Linux container run.

This validates the scanner and sample programs, not a live ADF/WebLogic deployment or a complete PQ migration through an installed Codex plugin. Those remain separate acceptance tests.

## ADF UI coverage in version 0.2.1

The scanner now includes JSP, JSPX, JSFF, JPR, JWS, CPX, WSDL, HTML and XHTML. Rules version 3 signals this expanded detection surface; existing baselines remain valid for validation, with a newly detectable warning. Algorithm matching and upstream advisory text are otherwise unchanged. Added ADF UI guidance covers module/data provenance, archive boundaries, active endpoints versus XML namespaces, JSF/ADF authorization and dependency/version evidence.

Run `node tests/adf-ui.mjs` for nine extension tests and a baseline-upgrade regression. This is pattern coverage, not semantic ADF analysis or a live Oracle deployment test. Complete Markdown and FMW-styled Word reports remain the default. Earlier test records describing an unchanged scanner refer to releases before 0.2.1.
