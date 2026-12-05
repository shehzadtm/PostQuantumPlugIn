# Local validation evidence — 2026-12-05

- Node 24.22.3: upstream suite 10/10 passed, then packaged suite 10/10 passed.
- Six-language scanner integration: 15/15 passed. Includes positive and negative controls for Java, Python, JavaScript, C, C++, C#; baseline preservation after remediation; new finding detection; expired/narrow/malformed waivers; demo execution and package checks.
- Java 17: both source samples compiled and executed. RSA verification and tampering rejection passed; SHA-256 known-answer control passed.
- JavaScript: both samples executed; signature/tampering and known-answer assertions passed.
- Python, C, C++ and C# execution not yet verified locally. Their scanner checks did pass. No C/C++ compiler or .NET SDK was found on PATH; Windows Python entries were aliases, not a verified runtime.
- Actual plugin installation in Codex and full Codespaces execution remain pending. Browser automation crashed before opening Codespaces.

Run node tests/run-all.mjs in the supplied Codespace to check all runtimes. It saves logs and JSON under test-output and returns nonzero for failed or unavailable checks. Source samples are deliberately classical fixtures, not production or PQ-safe examples.

Final upload-copy rerun: 15/15 integration checks passed after isolating temporary fixtures from the parent Git ignore rules using GIT_CEILING_DIRECTORIES. The original scanner remains unchanged.
