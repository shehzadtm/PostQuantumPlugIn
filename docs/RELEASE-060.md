# Version 0.6.0

CSS Post-Quantum Cryptography & Application Security Auditor adds cross-language P-256 policy checks and unique report filenames. Scanner rules version is now 6. Technical installation identifier remains `pqc-migrator@pqc-local`.

## P-256 and certificate policy

- Recognizes P-256 aliases, OID, ES256 and provider/API forms across the supported languages and configuration extensions. Critical priority is the requested review policy, not a claim that every match is exploitable.
- Parses PEM X.509 public keys and distinguishes a P-256 CA from an end-entity certificate or standalone public key. Requires deployment/chain verification before asserting Chrome impact.
- Bundles the Chrome Security Team announcement dated 3 December 2026 and GTS issuing-CA guidance, checked on 6 December 2026. Chrome's planned 15 March 2027 cutoff concerns CA keys in chains. Other curves are not assigned that deadline.
- Keeps other curve families separately classified. P-384/P-521 are classical, not PQ. A hybrid TLS group does not resolve a CA-signature issue. No automated key/certificate rotation is added.

## Unique report output

Final Word and Markdown names include the assessed repository/application, UTC generation timestamp, revision and unique suffix. Example pattern: `WebGoat_Cryptography-Security-Review_<timestamp>_r001_<id>.docx`. Use `--target-name WebGoat` (or the actual target name). Exact filenames are returned in CLI JSON and `CONTENT_INTEGRITY.json`. Existing output directories are refused, so previous reports are retained. Consumers that assumed `PQC_Audit_Report.docx` must switch to returned paths. The same CSS template, severity tables, evidence, references and lossless content checks apply to all languages.

## Tests and limits

New tests cover 32 language/configuration examples, P-256 aliases, negative controls, hybrid fallback distinctions, five synthetic public certificates, mixed PEM bundles and malformed PEM. Report tests cover different targets, repeated scans, unsafe filename characters, full-content preservation and refusal to overwrite prior output. All private fixture keys exist only in memory during optional fixture generation; no private key is included in the new certificate fixtures.

These are scanner and reporting regression tests. They do not prove production certificate deployment, full dataflow, runtime authorization, Chrome enforcement or successful PQ negotiation. Source/API patterns are finite; dynamic configuration, binary keystores and remote chains require explicit review. Historical reports retain their original rule versions and ratings. Re-scan into a new output folder for rules v6; do not erase an older baseline.

## Install

Download and extract the full marketplace ZIP. For an existing `pqc-local` marketplace, update the existing source folder, then run `codex plugin add pqc-migrator@pqc-local` and restart Codex. Confirm version 0.6.0. For a new installation, add the extracted marketplace folder first. Do not manually edit the installed cache.

References: https://blog.google/security/keeping-https-connections-safe-in-chrome/ and https://developers.google.com/public-key-infrastructure/updates/december2026-issuing-ca-defaults
