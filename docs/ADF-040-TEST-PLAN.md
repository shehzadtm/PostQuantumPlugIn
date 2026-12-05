# ADF 0.4.0 test plan and source review

Scope is ADF applications and demonstrated dependencies. No unrelated product skill is included. The original scanner and audit/fix/report skills are preserved. This update extends pqc-adf-security.

## New automated cases

1. Extract FULL automation and frame-policy settings with exact source lines without asserting an exploit.
2. Exclude arbitrary password parameters and redact unsupported values in allowed parameters.
3. Record allowed-origin policy presence without exporting its contents.
4. Identify SQL LANGUAGE JAVA NAME targets with exact lines and skip ordinary comments.
5. Record proprietary Oracle crypto identifiers as unverified call-site candidates.
6. Detect the deliberately weak SHA1withRSA fixture; do not infer security from zero crypto matches in the deployment fixture.
7. Validate source-register IDs, HTTPS references, provenance fields, commit pins and ADF scope.
8. Confirm evidence collection leaves source unchanged.

Run tests/adf-boundaries.test.py and the original eight tests in tests/adf-evidence.test.py. Retain the 23-check six-language runner, Oracle-target/Java 8 job and report-integrity suite. Fixtures establish tool behavior, not deployed application security.

## Representative ADF source runs

The upgraded collector was run against pinned Summit ADF and Apps Cloud UI Kit checkouts. Summit produced 1131 structural records, 37 permissions and 3 roles; UI Kit produced 284 records, no declared policy grants or application roles. Both reported zero structural parse issues in the checked-out files. These are coverage observations, not unique business operations or vulnerability counts. They do not establish deployed policy. Prior outputs remain preserved outside source.

## Source register and limits

Fifty provenance entries retain relevant links, source commits and contributions. The Faces directory and full PDF were inaccessible directly; indexed relevant sections were reviewed and the limitation is recorded. Toolkit landing-page release wording conflicts with its heading; it cannot certify target compatibility. Legacy examples do not establish modern recommended algorithms.

Database and general middleware audits are outside scope. Supporting tools and API examples remain reference material unless an ADF dependency is demonstrated. Runtime tests must establish effective configuration, provider/JDK versions, transport and trust, cross-role/record access, frame-origin behavior and audit-event generation. SQL extraction is lexical, not a compiler or effective database grant evaluator.

## Release gate

Keep 0.3.0 unchanged for rollback. Package 0.4.0 after required checks pass. Refresh via the existing marketplace, restart and verify the installed cache version. Installed-agent acceptance is separate from script and package tests.
