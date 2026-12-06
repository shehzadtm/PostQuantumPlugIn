# Invitation to try and improve the CSS PQC and Application Security Auditor

**Subject: Invitation to test and help improve our Codex cryptography and ADF review plugin**

Hi Team,

I have been developing the **CSS Post-Quantum Cryptography & Application Security Auditor**, a Codex plugin intended to help us identify cryptographic migration concerns and review application security, including Oracle ADF applications.

I would appreciate your help trying it on suitable examples and sharing what works, what is missing, and what should be improved. It is a starting point for assisted review, and I hope we can make it more useful for the team through practical feedback and contributions.

**Download and getting started**

- [Version 0.6.1 release and installation notes](https://github.com/shehzadtm/PostQuantumPlugIn/releases/tag/v0.6.1)
- [Download the complete plugin and test package](https://github.com/shehzadtm/PostQuantumPlugIn/releases/download/v0.6.1/pqc-migrator-codex-0.6.1.zip)
- [Maintained source and examples](https://github.com/shehzadtm/PostQuantumPlugIn/tree/codex/pqc-plugin-preview)

Extract the full package and add its folder as a local Codex marketplace. Install `pqc-migrator@pqc-local`, restart Codex, and confirm version 0.6.1. If that marketplace already exists, update its existing source rather than registering a conflicting path. The release notes include the commands.

**What it can help with**

- **Cryptography and PQ readiness:** identify supported patterns for RSA, ECC, ECDSA/ECDH, EdDSA, X25519/X448, weak hashes, legacy ciphers, unsafe modes, embedded keys and static IVs/nonces. Coverage spans Java, Python, JavaScript/TypeScript, Rust, C/C++, C#, Go and other supported source/configuration formats. Detection depends on recognizable patterns.
- **P-256 review:** flag supported P-256 aliases as Critical triage priority under our review policy and distinguish parsed CA certificates from leaf keys and code references. The Chrome CA-chain deadline is not attributed to every ECC match.
- **Evidence and reporting:** provide file/line evidence, severity, proposed corrections, rationale, references and validation steps in the CSS Word/Markdown format. Report filenames identify the target and contain unique run information.
- **Supervised remediation:** help prepare reversible corrections when requested, followed by relevant functional, negative and compatibility tests. It does not independently rotate production keys or safely rewrite every cryptographic design.

**ADF-related support**

The plugin includes guided review of ADF Security/OPSS configuration, application roles and grants; pages and task flows; bindings and backing beans; application modules, View Objects and Entity Objects; and SQL/datasource access. The aim is to trace a sensitive operation from its entry point to server-side authorization and data access, rather than treating a hidden UI control as protection. It also considers sessions, secrets and deployment evidence, with specific cautions for WebCenter/ADF/WebLogic 12.2.1.4 and JDK 8. OIM is outside the maintained scope.

**Validation so far and limits**

Public examples used for static scanning or selected source review include [Summit ADF](https://github.com/gitgirish2/SummitADF1221), [Fusion Order Demo](https://github.com/vjaeng/FusionOrderDemo_R1PS6), [Oracle ADF Samples](https://github.com/oracle/adf-samples), [WebCenter](https://github.com/srinathkm/Webcenter), [Apps Cloud UI Kit](https://github.com/oracle/apps-cloud-ui-kit), [ADF Spring Security](https://github.com/florinmarcus/adf-spring-security) and [WebGoat](https://github.com/webgoat/webgoat). The [full repository register](https://github.com/shehzadtm/PostQuantumPlugIn/blob/v0.6.1/plugins/pqc-migrator/skills/pqc-audit/references/tested-repositories.md) is also bundled in the plugin and distinguishes scans, source/document review and upstream provenance.

The Java ECC matrix covers 63 asserted cases plus three documented dynamic/wrapper limitations. JCA examples pass 20 functional/negative checks on the tested JDK 17. Third-party library snippets are lexical probes, not executed library integrations. Public ADF applications have not been deployed for runtime security validation. The plugin does not establish exhaustive library coverage, exploitability, compliance, record-level enforcement or actual PQ/TLS negotiation. A clean scan is not a security certificate.

**How you can contribute**

Please try an audit first on a suitable sample, check the cited lines, and compare findings with your own review. False positives, missed patterns, unclear reports, missing ADF checks and suggestions for new features are all welcome. We would also value help with provider-specific tests, realistic ADF flows and authorized runtime validation.

Please [report an issue or propose an enhancement](https://github.com/shehzadtm/PostQuantumPlugIn/issues/new/choose), including the plugin version, language/framework and runtime, a small sanitized example, steps to reproduce, and expected versus actual results. Please leave customer code, credentials and private data out of public issues. Contributions through a test case or pull request would be especially helpful.

Thank you for taking a look. I would welcome your suggestions and collaboration so that we can build something useful for the team.
