# Webcenter PQC Readiness Audit

## Assessment result

PQC Migrator 0.2.0 was run against srinathkm/Webcenter on 5 December 2026, Asia/Dubai. Both source and expanded-component validation returned exit code 0 with zero fixed, waived, open or new scanner findings. Three manual findings remain open. The result is a completed static review with limited coverage, not a declaration of quantum safety or permission to deploy.

The repository is a collection of WebCenter Content RIDC, IDOC and WSDL examples. It is not a complete WebCenter Portal or ADF application. Application code was not modified or executed. No WebCenter server was contacted, and no content services were invoked.

## Source and reproducibility

Repository: https://github.com/srinathkm/Webcenter

Pinned commit: c3dd18ca67abe1433a1ec318ce5b3fb0aa3ca4e5. Remote HEAD was checked during this run and matched the existing checkout. Tracked source had no diff against HEAD. Previous baselines were preserved and the installed plugin's validate command was used instead of replacing them with a new scan.

Run evidence was captured at 2026-12-05T10:25:00Z, equivalent to 14:25 Asia/Dubai. The installed scanner SHA256 is DFAA1758E9A06B59AB60C02FFD812647E82FEB019244AEAF49C97C23108C4776. Scanner rules version is 2. Validation logs, original findings JSON, scanner reports, task files and archive inventory accompany this assessment in the local evidence folder.

Commands, with paths resolved to the installed plugin and local inputs:

```
node <installed-plugin>/skills/pqc-audit/scripts/pqc.mjs validate <Webcenter-checkout>
node <installed-plugin>/skills/pqc-audit/scripts/pqc.mjs validate <expanded-components>
```

## Coverage and counts

| Input | Baseline supported text files | Fixed | Waived | Open | New |
|---|---:|---:|---:|---:|---:|
| Repository root | 7 | 0 | 0 | 0 | 0 |
| Expanded top-level components | 18 | 0 | 0 | 0 | 0 |

These are scanner-supported file counts from the preserved baselines, not a count of all repository files or a claim of 25 unique logical components. Expanded Java examples can duplicate root examples. The current validate commands reported no changes in finding status; they do not emit a fresh files-scanned total.

Twelve top-level ZIP files were previously extracted with path and size checks. AddAnnotate, AddFSP and AddToBasket required Base64 decoding before ZIP extraction. The inventory covers those three plus Annotation, DeleteContentTracker, HideFullUpdateForm, HideStatus, JavaScript, MetaSuggest, OracleTextSearchTuner, ScanTitle and WsdlUtility. Existing extracted evidence was reused for this repeat validation. Nested ZIPs within MetaSuggest were not recursively audited. Binary classes, bundled dependencies and vendor/minified JavaScript do not have complete semantic coverage.

A historical superseded extraction scan included generated reports and produced 21 report-content matches. Those were not source findings; the contaminated results were retained separately. The source-only baseline used here has zero matches. No waivers were added to obtain the passing validation.

The scanner does not semantically interpret RIDC configuration, IDOC authorization, ADF descriptors, WebLogic topology or runtime cryptographic providers. Cryptography inside Oracle libraries, storage systems, KMS/HSM, certificates, load balancers and external services remains unassessed. Generic upstream scanner reference text is retained in raw evidence but is not treated as verified vendor guidance or a conclusion of this assessment.

## Manual findings

### WCC 01 Plaintext sample connections

Status: OPEN. Priority: high if adopted for sensitive content. Confidence: high for the source configuration, unknown for actual deployment exposure. This is a conventional transport concern rather than a detected PQ algorithm occurrence.

Reservation.java line 35, PhysicalUpdate.java line 34 and FolderItemsMove.java line 35 select idc://. CheckOut.wsdl line 88 supplies a placeholder HTTP service endpoint. Expanded AddAnnotate/config.file, AddFSP/config.file, AddToBasket/config.file and Annotation/config.file select IDC_PROTOCOL=idc at line 1. XML namespace URLs and commented alternative endpoints were not counted as active transport findings.

These are example defaults and placeholders; no deployed endpoint was verified. Review the actual connection path and configure supported authenticated encrypted transport where required, including trust and peer-identity validation. Changing a scheme string alone is not a complete fix. Oracle documents idcs and HTTPS RIDC options with additional certificate configuration. Encrypted classical transport alone does not establish PQ protection.

Validation required: read-only test connectivity, expected server identity, rejection of untrusted certificates, actual negotiated protocol/cipher evidence, and rejection of unintended plaintext fallback. Review every proxy and server connection leg. Retain the original configuration for controlled rollback in the test domain; do not restore plaintext in production as an automatic fallback.

Evidence: https://github.com/srinathkm/Webcenter/blob/c3dd18ca67abe1433a1ec318ce5b3fb0aa3ca4e5/Reservation.java#L35

Evidence: https://github.com/srinathkm/Webcenter/blob/c3dd18ca67abe1433a1ec318ce5b3fb0aa3ca4e5/CheckOut.wsdl#L88

### WCC 02 Sample credentials and Intradoc trust boundary

Status: OPEN. Priority: high before deployment. Confidence: high for literal sample identities/passwords; actual credential validity and network exposure are unknown.

Reservation.java line 39 and FolderItemsMove.java line 39 construct IdcContext with literal example credentials. PhysicalUpdate.java line 36 has the same pattern. Credential values are not reproduced. Their presence is not evidence that they are active accounts. No authentication attempt was performed.

Oracle documents Intradoc as trusted-client communication that does not validate a supplied password; client applications are responsible for required authentication. A password argument therefore does not prove authentication enforcement. Review trusted-client restrictions, permitted identities and service authorization. Externalize deployment credentials through the approved mechanism for the actual environment, and rotate only if a real exposed credential is confirmed with authorization.

Validation required: legitimate least-privilege access, denied unauthorized identity/service requests, enforcement of network restrictions and assurance that sample defaults cannot be used in deployment. Use disposable content and a non-production service account. Configuration rollback must preserve access restrictions; do not restore literal credentials as an automated rollback.

Evidence: https://github.com/srinathkm/Webcenter/blob/c3dd18ca67abe1433a1ec318ce5b3fb0aa3ca4e5/FolderItemsMove.java#L39

### WCC 03 Request and response metadata in logs

Status: OPEN. Priority: medium, dependent on data sensitivity and log access. Confidence: high for logging call sites; sensitive-data exposure has not been demonstrated.

AddAnnotation.java lines 83 and 89 serialize request and response binders to System.out. Additional active serialization exists in FolderItemsMove.java lines 65 and 100, PhysicalUpdate.java line 85 and Reservation.java lines 59 and 92. The commented response serializer at FolderItemsMove.java line 75 is not treated as an active call. This corrects the earlier cross-repository report's response-log locator of line 91 to line 89.

Review binder fields before enabling these examples with real content. Limit logging to necessary non-sensitive metadata, restrict log access and retention, and preserve useful failure diagnostics. No claim is made that a password or document body was actually logged.

Validation required: exercise successful and failed read-only requests using synthetic identifiers, inspect captured logs for prohibited fields, verify restricted access, and confirm diagnostics remain usable. Rollback should retain redaction and access controls.

Evidence: https://github.com/srinathkm/Webcenter/blob/c3dd18ca67abe1433a1ec318ce5b3fb0aa3ca4e5/AddAnnotation.java#L83

## PQ migration decision

No directly detected cryptographic call site in the covered source can currently justify an RSA or ECC replacement patch. First establish the deployed cryptographic inventory and data protection lifetime: transport peers, certificates and trust, signing/verification, encrypted storage, credential handling, dependencies and key management. Data sensitivity, retention and required confidentiality lifetime were not supplied, so harvest-now-decrypt-later exposure cannot be quantified here.

The requested target is WebCenter and ADF 12.2.1.4.0 with WebLogic 12.2.1.4 and Oracle JDK 8. That target is a user requirement, not a verified runtime in this repository. Record the exact JDK update/vendor, product identity, PSU, RIDC/ADF library versions and topology before selecting supported changes. Oracle's JDK 8 provider documentation does not list built-in ML-KEM or ML-DSA support. A third-party provider or newer JDK is not a drop-in compatibility or Oracle certification guarantee. Do not replace Oracle framework JARs or domain encryption artifacts based on this report.

Separate conventional hardening tasks WCC 01 through WCC 03 from PQ migration design. Any future PQ implementation needs verified vendor/provider support, peer interoperability, certificate/key lifecycle planning, negative cryptographic tests and rollback. No production migration or automatic code fix was performed.

## Verification gates

| Gate | Result | Evidence or limitation |
|---|---|---|
| Static audit | COMPLETE with stated scope | Two validations passed; three manual findings remain open |
| Java 8 build and runtime | NOT ASSESSED | Matching licensed Oracle libraries and a reproducible build were not supplied |
| WebCenter or WebLogic deployment | NOT ASSESSED | No matching test domain or server access supplied |
| ADF application execution | NOT ASSESSED | This repository does not establish a complete ADF application |
| Integration and PQ interoperability | NOT ASSESSED | No endpoint, certificate metadata or negotiation evidence supplied |

No tests against a live Oracle system ran. Syntax or scanner success must not be presented as an application, deployment or cryptographic pass. The examples can move, update or check in content and must not be executed blindly to prove connectivity.

## Next actions and ownership

1. Application owner: review WCC 01 through WCC 03 and identify which examples will actually be adopted. All three remain open; none is fixed or waived.
2. Platform owner: provide non-secret version/patch inventory, connection topology and certificate public metadata for the intended test environment. Do not provide private keys or exported credential stores.
3. Application and platform owners: establish a matching licensed test build and read-only RIDC test, followed by explicitly approved disposable-content tests.
4. Security owner: classify content and protection lifetime, then assess supported cryptographic migration options and acceptance criteria.
5. Plugin operator: rerun baseline validation after reviewed changes and retain full findings, failures, evidence and report revisions.

## References and presentation integrity

Oracle RIDC protocol and trust-boundary documentation, consulted 5 December 2026: https://docs.oracle.com/middleware/1221/wcc/webcenter-content-develop/ridc.htm . This reference explains protocol behavior; it does not establish exact 12.2.1.4 deployment certification.

Oracle JDK 8 provider documentation, consulted 5 December 2026: https://docs.oracle.com/javase/8/docs/technotes/guides/security/SunProviders.html

The Word copy uses the requested FMW visual design. The complete Markdown source is retained byte-for-byte and the formatter checks ordered text/table-cell equivalence. Artwork and branding do not imply Oracle authorship, endorsement or certification. Visual inspection and font substitution details are recorded separately in the report QA evidence. Original scanner evidence is retained alongside this report, not replaced by the Word copy.