# Apps Cloud UI Kit Cryptography and Security Review

## Source and test provenance

| Item | Details |
| --- | --- |
| Original Git URL (primary source) | https://github.com/oracle/apps-cloud-ui-kit/tree/master |
| Reviewed revision | 1df776531d0e75a87371358db8e6ffa9c63aa77d |
| Local scan folder (secondary) | audit-targets/apps-cloud-ui-kit (relative to C:/customer data/PostQuantumPlugin) |
| Review date | 5 December 2026 20:15 Asia/Dubai (fresh scan) |
| Analysis and test environment | Local Windows source review; Linux GitHub Actions validates plugin fixtures and report generation. |
| Checks performed | Fresh rules-v4 scan: 179 files, zero crypto-pattern matches, two overlength lines skipped. ADF collector: 284 records, zero parse issues. Four manual finding evidence records revalidated; no fixes applied. |
| Test evidence | reports/ui-kit-audit-041-r002/scanner/findings.json and adf-evidence.json (workspace-relative). Remote master verified at the reviewed commit. Plugin regression tests are separate from application testing. |
| Application runtime verification | Not deployed or runtime-tested on ADF/WebLogic. Authentication/authorization enforcement, database access and PQ TLS negotiation remain unverified. |

## 1 Document control

| Item | Details |
| --- | --- |
| Report date | 5 December 2026 Asia/Dubai |
| Plugin | Oracle ADF Post-Quantum Cryptography & Security Auditor 0.4.2 |
| Assessment | Source review; runtime validation is separate |
| Review status | Prepared for stakeholder review; not vendor certification |

## 2 Executive overview

This review records 4 findings or verification gaps. Cryptography and post-quantum readiness come first, followed by security and other practices. Severity describes assessed impact; evidence status describes what has been established. Proposed corrections have not been applied unless explicitly marked otherwise.

| Critical | Serious | Medium | Low |
| --- | --- | --- | --- |
| 0 | 1 | 3 | 0 |

## 3 Scope and rating legend

The detailed source scope, pinned revisions, coverage exclusions and prior assessment context are preserved in section 6. A zero-match scan is not proof of quantum safety or security.

| Rating | Meaning |
| --- | --- |
| Critical | Immediate severe impact supported by evidence; urgent containment or correction. |
| Serious | Substantial impact or a major release gate; state any deployment/exposure conditions. |
| Medium | Material weakness or verification gap with bounded or unconfirmed exposure. |
| Low | Limited-impact improvement or defense-in-depth issue. |

Original scanner High maps to Serious and Moderate/Medium maps to Medium for presentation only. Preserve original scanner labels in raw evidence. Manual ratings require a written justification; do not derive severity from missing evidence alone.

## 4 Findings and proposed corrections

| Finding | Category | Rating | Proposed correction |
| --- | --- | --- | --- |
| UI-01 HTTP PaaS iframe | Cryptography / PQC | Medium | Use an explicitly configured, allowlisted HTTPS origin for the exchange-rate application (or a same-origin relative path only if topology permits). Supply the URL through a reviewed configuration bean and configure the actual server certificate/trust. Do not derive an arbitrary destination from an untrusted Host header. |
| UI-02 Loaded jQuery 3.1.1 and DOM sinks | Security | Medium | Replace the library with a currently supported compatible release after ADF/browser regression testing, and use safe DOM construction or context-appropriate encoding for external menu values. Do not select a version solely because it was the first historical fix. |
| UI-04 ADF resource authorization | Security | Serious | Define the intended role-resource-operation matrix, configure target-version ADF/OPSS or verified external enforcement, and bind privileged operations to trusted server checks. Map record ownership/tenant scope when real data is introduced. Do not grant a broad test role just to enable navigation. |
| UI-03 JSF and ADF library alignment | Other practices | Medium | Migrate in an isolated matching JDeveloper environment, reconcile the exact JSF reference using target documentation, rebuild ADF libraries in dependency order and record the tested EAR and dependency hashes. Do not blindly change only the JSF version. |

## 5 Detailed finding records

### UI-01 HTTP PaaS iframe

| Item | Details |
| --- | --- |
| Category | cryptography-pqc |
| Severity | Medium |
| Severity justification | The current sample supplies static rates; active HTTP scheme is confirmed. Escalate to Serious if real sessions or sensitive data traverse this path. |
| Evidence status | confirmed in source |
| Correction status | proposed |
| Affected role | browser user |
| Resource | HTTP PaaS iframe |
| Operation | load exchange-rate application |
| Entry point | PaaSApplication.jsff constructs an HTTP iframe from request-derived host and port. |
| Server-side check | TLS enforcement for this destination is not established in source. |
| Data access | The separate sample currently returns static rates; future real service data changes the risk. |
| Impact and limitations | The explicit scheme is confirmed. Actual plaintext exposure or mixed-content behavior requires deployment tests. This is conventional transport hardening, not proof of PQ negotiation. |
| Proposed correction | Use an explicitly configured, allowlisted HTTPS origin for the exchange-rate application (or a same-origin relative path only if topology permits). Supply the URL through a reviewed configuration bean and configure the actual server certificate/trust. Do not derive an arbitrary destination from an untrusted Host header. |
| Best-practice justification | External HTTP services need TLS without insecure fallback; destination identity and proxy topology must be verified. |
| Validation and acceptance | Exercise the frame through the real HTTPS entry point; test proxy routing, untrusted/wrong-host certificates, no HTTP fallback and intended origin restrictions. PQ handshake validation is separate. |
| Rollback | Keep versioned test configuration; do not restore insecure fallback for production data. |
| Repository | https://github.com/oracle/apps-cloud-ui-kit |
| Source revision | 1df776531d0e75a87371358db8e6ffa9c63aa77d |
| Evidence 1 | [DemoMaster/public_html/oracle/apps/uikit/page/PaaSApplication.jsff line 15](https://github.com/oracle/apps-cloud-ui-kit/blob/1df776531d0e75a87371358db8e6ffa9c63aa77d/DemoMaster/public_html/oracle/apps/uikit/page/PaaSApplication.jsff#L15) |
| Evidence 2 | [DemoData/src/oracle/apps/uikit/memoryCache/SessionState.java line 125](https://github.com/oracle/apps-cloud-ui-kit/blob/1df776531d0e75a87371358db8e6ffa9c63aa77d/DemoData/src/oracle/apps/uikit/memoryCache/SessionState.java#L125) |
| Reference 1 | [ASVS 5.0.0 V12.2.1](https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/docs_en/OWASP_Application_Security_Verification_Standard_5.0.0_en.json) |
| Reference 2 | [12.2.1.4 Using Host Name Verification](https://docs.oracle.com/en/middleware/fusion-middleware/weblogic-server/12.2.1.4/secmg/hostname_verifier.html) |


### UI-02 Loaded jQuery 3.1.1 and DOM sinks

| Item | Details |
| --- | --- |
| Category | security |
| Severity | Medium |
| Severity justification | An affected library version is loaded; attacker-controlled input reachability and exploitability are unverified. |
| Evidence status | confirmed in source |
| Correction status | proposed |
| Affected role | browser user |
| Resource | Loaded jQuery 3.1.1 and DOM sinks |
| Operation | render navigation and menus |
| Entry point | Welcome.jspx loads the shipped jQuery 3.1.1; homeGrid builds and inserts HTML. |
| Server-side check | No attacker-controlled input path to these sinks was proved; source version is within the cited affected range. |
| Data access | Inspected menu values are bundled demonstration data. Review future service/configuration inputs before claiming exploitability. |
| Impact and limitations | Affected library version is present; CVE exploitability in this application remains unverified. Jettison 1.1 also needs a separate dependency review before external data is introduced. |
| Proposed correction | Replace the library with a currently supported compatible release after ADF/browser regression testing, and use safe DOM construction or context-appropriate encoding for external menu values. Do not select a version solely because it was the first historical fix. |
| Best-practice justification | The maintainer advisory identifies the vulnerable DOM-processing range and untrusted-HTML precondition. |
| Validation and acceptance | Test navigation, menus, themes, ADF partial-page rendering and hostile labels/URLs. Confirm deployed library selection and input trust; do not equate version update with proven complete remediation. |
| Rollback | Version the dependency and UI artifacts together. Retain input defenses and use an isolated rollback artifact. |
| Repository | https://github.com/oracle/apps-cloud-ui-kit |
| Source revision | 1df776531d0e75a87371358db8e6ffa9c63aa77d |
| Evidence 1 | [DemoMaster/public_html/Welcome.jspx line 16](https://github.com/oracle/apps-cloud-ui-kit/blob/1df776531d0e75a87371358db8e6ffa9c63aa77d/DemoMaster/public_html/Welcome.jspx#L16) |
| Evidence 2 | [UIKitCommon/public_html/js/jquery-3.1.1.js line 91](https://github.com/oracle/apps-cloud-ui-kit/blob/1df776531d0e75a87371358db8e6ffa9c63aa77d/UIKitCommon/public_html/js/jquery-3.1.1.js#L91) |
| Evidence 3 | [UIKitCommon/public_html/js/homeGrid.js line 105](https://github.com/oracle/apps-cloud-ui-kit/blob/1df776531d0e75a87371358db8e6ffa9c63aa77d/UIKitCommon/public_html/js/homeGrid.js#L105) |
| Reference 1 | [jQuery >=1.2 <3.5.0 CVE-2020-11022 Impact and Patches](https://github.com/jquery/jquery/security/advisories/GHSA-gxr4-xjj5-5px2) |


### UI-04 ADF resource authorization

| Item | Details |
| --- | --- |
| Category | security |
| Severity | Serious |
| Severity justification | Release gate before real business data: effective authorization is not established by source. This is a conditional impact rating, not a confirmed bypass. |
| Evidence status | insufficient evidence |
| Correction status | proposed |
| Affected role | anonymous and authenticated users |
| Resource | ADF resource authorization |
| Operation | direct page task flow and service access |
| Entry point | Main web.xml maps ADF/Trinidad filters and servlets; UtilsBean supplies helper checks. |
| Server-side check | The inspected descriptor has no login-config or security-constraint; helper presence does not prove every route calls it. External policy or SSO may supply enforcement. |
| Data access | Production business services and record policies are not established by this demo. |
| Impact and limitations | This is an enforcement evidence gap, not a confirmed bypass. Hidden UI and headless mode do not establish access rights. |
| Proposed correction | Define the intended role-resource-operation matrix, configure target-version ADF/OPSS or verified external enforcement, and bind privileged operations to trusted server checks. Map record ownership/tenant scope when real data is introduced. Do not grant a broad test role just to enable navigation. |
| Best-practice justification | ADF flow/page grants and trusted-service/data-specific authorization answer different parts of the access question. |
| Validation and acceptance | Test anonymous access, each role, direct URLs/actions, same-role other-user records, session/logout and tampered JSF requests on a matching domain. |
| Rollback | Rollback the policy and app as a reviewed pair while preserving denial for unintended users. |
| Repository | https://github.com/oracle/apps-cloud-ui-kit |
| Source revision | 1df776531d0e75a87371358db8e6ffa9c63aa77d |
| Evidence 1 | [DemoMaster/public_html/WEB-INF/web.xml line 5](https://github.com/oracle/apps-cloud-ui-kit/blob/1df776531d0e75a87371358db8e6ffa9c63aa77d/DemoMaster/public_html/WEB-INF/web.xml#L5) |
| Evidence 2 | [UIKitCommon/src/oracle/apps/uikit/common/bean/UtilsBean.java line 228](https://github.com/oracle/apps-cloud-ui-kit/blob/1df776531d0e75a87371358db8e6ffa9c63aa77d/UIKitCommon/src/oracle/apps/uikit/common/bean/UtilsBean.java#L228) |
| Evidence 3 | [UIKitCommon/src/oracle/apps/uikit/common/bean/UtilsBean.java line 223](https://github.com/oracle/apps-cloud-ui-kit/blob/1df776531d0e75a87371358db8e6ffa9c63aa77d/UIKitCommon/src/oracle/apps/uikit/common/bean/UtilsBean.java#L223) |
| Reference 1 | [12.2.1.4 Defining ADF Security Policies](https://docs.oracle.com/en/middleware/developer-tools/adf/12.2.1.4/develop/enabling-adf-security-fusion-web-application.html) |
| Reference 2 | [ASVS 5.0.0 V8.2.1 V8.2.2 V8.3.1](https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/docs_en/OWASP_Application_Security_Verification_Standard_5.0.0_en.json) |


### UI-03 JSF and ADF library alignment

| Item | Details |
| --- | --- |
| Category | other-practices |
| Severity | Medium |
| Severity justification | Target compatibility and packaged library selection are unverified; this is a deployment/maintenance issue, not an established security exploit. |
| Evidence status | runtime verification needed |
| Correction status | proposed |
| Affected role | deployment operator |
| Resource | JSF and ADF library alignment |
| Operation | build and deploy on 12.2.1.4 JDK 8 |
| Entry point | README requests migration and ADF library rebuilds; the checked-in descriptor pins JSF 1.2. |
| Server-side check | An exact-match library requirement and compiler Default settings do not establish target compatibility. |
| Data access | Root and packaged UIKitCommon JARs differ by hash; deployed choice is unverified. |
| Impact and limitations | No source-only review can claim a successful target deployment. |
| Proposed correction | Migrate in an isolated matching JDeveloper environment, reconcile the exact JSF reference using target documentation, rebuild ADF libraries in dependency order and record the tested EAR and dependency hashes. Do not blindly change only the JSF version. |
| Best-practice justification | The target sample/setup guidance establishes the need for matching tools and schema; it does not certify this independent UI kit. |
| Validation and acceptance | Compile and deploy with matching licensed libraries; test each UI module, auth policy, iframe and rollback. Record JDK vendor/update and PSU. |
| Rollback | Retain the previous tested EAR and matching dependencies; do not mix library generations. |
| Repository | https://github.com/oracle/apps-cloud-ui-kit |
| Source revision | 1df776531d0e75a87371358db8e6ffa9c63aa77d |
| Evidence 1 | [DemoMaster/public_html/WEB-INF/weblogic.xml line 10](https://github.com/oracle/apps-cloud-ui-kit/blob/1df776531d0e75a87371358db8e6ffa9c63aa77d/DemoMaster/public_html/WEB-INF/weblogic.xml#L10) |
| Evidence 2 | [DemoMaster/DemoMaster.jpr line 84](https://github.com/oracle/apps-cloud-ui-kit/blob/1df776531d0e75a87371358db8e6ffa9c63aa77d/DemoMaster/DemoMaster.jpr#L84) |
| Evidence 3 | [README.md line 34](https://github.com/oracle/apps-cloud-ui-kit/blob/1df776531d0e75a87371358db8e6ffa9c63aa77d/README.md#L34) |
| Reference 1 | [12.2.1.4 Setting Up the Summit Sample Applications for Oracle ADF](https://docs.oracle.com/en/middleware/developer-tools/adf/12.2.1.4/develop/introduction-adf-sample-application.html) |


## 6 Complete supporting assessment context

The following context is retained in full. Historical versions and findings are labelled in the source assessment and are not additional findings in the current count.

# Apps Cloud UI Kit Cryptography and Security Review

## Version 0.3.0 reassessment

Date: 5 December 2026 Asia/Dubai. This reassessment uses the same pinned source commit and adds exact evidence links, correction proposals, versioned requirements, validation and rollback for all four previously identified items. Cryptography/PQC is reviewed first, security second and other practices third. The full earlier assessment is retained verbatim below as a historical appendix, including all its scope and coverage caveats.

The root baseline was validated again with the upgraded scanner. Scanner and manual counts are separate; no waiver or code fix was applied. Structured ADF evidence collection is supplemental and does not prove runtime enforcement. The current run evidence accompanies this report. Browser-to-edge, WebLogic/provider, downstream services, certificates, key management and storage remain runtime cryptographic inventory requirements, even when the UI code has no crypto-pattern match. No licensed Oracle application deployment or live PQ handshake was tested.

## Findings and proposed corrections

### UI-01 HTTP PaaS iframe

Category: cryptography-pqc. Evidence status: confirmed in source. Fix status: proposed.

Role: browser user. Operation: load exchange-rate application.

Entry point: PaaSApplication.jsff constructs an HTTP iframe from request-derived host and port.

Server check: TLS enforcement for this destination is not established in source.

Data access: The separate sample currently returns static rates; future real service data changes the risk.

Impact and limits: The explicit scheme is confirmed. Actual plaintext exposure or mixed-content behavior requires deployment tests. This is conventional transport hardening, not proof of PQ negotiation.

Proposed correction: Use an explicitly configured, allowlisted HTTPS origin for the exchange-rate application (or a same-origin relative path only if topology permits). Supply the URL through a reviewed configuration bean and configure the actual server certificate/trust. Do not derive an arbitrary destination from an untrusted Host header.

Justification: External HTTP services need TLS without insecure fallback; destination identity and proxy topology must be verified.

Validation: Exercise the frame through the real HTTPS entry point; test proxy routing, untrusted/wrong-host certificates, no HTTP fallback and intended origin restrictions. PQ handshake validation is separate.

Rollback: Keep versioned test configuration; do not restore insecure fallback for production data.

Evidence:

- [DemoMaster/public_html/oracle/apps/uikit/page/PaaSApplication.jsff line 15](https://github.com/oracle/apps-cloud-ui-kit/blob/1df776531d0e75a87371358db8e6ffa9c63aa77d/DemoMaster/public_html/oracle/apps/uikit/page/PaaSApplication.jsff#L15)
- [DemoData/src/oracle/apps/uikit/memoryCache/SessionState.java line 125](https://github.com/oracle/apps-cloud-ui-kit/blob/1df776531d0e75a87371358db8e6ffa9c63aa77d/DemoData/src/oracle/apps/uikit/memoryCache/SessionState.java#L125)

Requirements:

- [ASVS 5.0.0 V12.2.1](https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/docs_en/OWASP_Application_Security_Verification_Standard_5.0.0_en.json)
- [12.2.1.4 Using Host Name Verification](https://docs.oracle.com/en/middleware/fusion-middleware/weblogic-server/12.2.1.4/secmg/hostname_verifier.html)

### UI-02 Loaded jQuery 3.1.1 and DOM sinks

Category: security. Evidence status: confirmed in source. Fix status: proposed.

Role: browser user. Operation: render navigation and menus.

Entry point: Welcome.jspx loads the shipped jQuery 3.1.1; homeGrid builds and inserts HTML.

Server check: No attacker-controlled input path to these sinks was proved; source version is within the cited affected range.

Data access: Inspected menu values are bundled demonstration data. Review future service/configuration inputs before claiming exploitability.

Impact and limits: Affected library version is present; CVE exploitability in this application remains unverified. Jettison 1.1 also needs a separate dependency review before external data is introduced.

Proposed correction: Replace the library with a currently supported compatible release after ADF/browser regression testing, and use safe DOM construction or context-appropriate encoding for external menu values. Do not select a version solely because it was the first historical fix.

Justification: The maintainer advisory identifies the vulnerable DOM-processing range and untrusted-HTML precondition.

Validation: Test navigation, menus, themes, ADF partial-page rendering and hostile labels/URLs. Confirm deployed library selection and input trust; do not equate version update with proven complete remediation.

Rollback: Version the dependency and UI artifacts together. Retain input defenses and use an isolated rollback artifact.

Evidence:

- [DemoMaster/public_html/Welcome.jspx line 16](https://github.com/oracle/apps-cloud-ui-kit/blob/1df776531d0e75a87371358db8e6ffa9c63aa77d/DemoMaster/public_html/Welcome.jspx#L16)
- [UIKitCommon/public_html/js/jquery-3.1.1.js line 91](https://github.com/oracle/apps-cloud-ui-kit/blob/1df776531d0e75a87371358db8e6ffa9c63aa77d/UIKitCommon/public_html/js/jquery-3.1.1.js#L91)
- [UIKitCommon/public_html/js/homeGrid.js line 105](https://github.com/oracle/apps-cloud-ui-kit/blob/1df776531d0e75a87371358db8e6ffa9c63aa77d/UIKitCommon/public_html/js/homeGrid.js#L105)

Requirements:

- [jQuery >=1.2 <3.5.0 CVE-2020-11022 Impact and Patches](https://github.com/jquery/jquery/security/advisories/GHSA-gxr4-xjj5-5px2)

### UI-04 ADF resource authorization

Category: security. Evidence status: insufficient evidence. Fix status: proposed.

Role: anonymous and authenticated users. Operation: direct page task flow and service access.

Entry point: Main web.xml maps ADF/Trinidad filters and servlets; UtilsBean supplies helper checks.

Server check: The inspected descriptor has no login-config or security-constraint; helper presence does not prove every route calls it. External policy or SSO may supply enforcement.

Data access: Production business services and record policies are not established by this demo.

Impact and limits: This is an enforcement evidence gap, not a confirmed bypass. Hidden UI and headless mode do not establish access rights.

Proposed correction: Define the intended role-resource-operation matrix, configure target-version ADF/OPSS or verified external enforcement, and bind privileged operations to trusted server checks. Map record ownership/tenant scope when real data is introduced. Do not grant a broad test role just to enable navigation.

Justification: ADF flow/page grants and trusted-service/data-specific authorization answer different parts of the access question.

Validation: Test anonymous access, each role, direct URLs/actions, same-role other-user records, session/logout and tampered JSF requests on a matching domain.

Rollback: Rollback the policy and app as a reviewed pair while preserving denial for unintended users.

Evidence:

- [DemoMaster/public_html/WEB-INF/web.xml line 5](https://github.com/oracle/apps-cloud-ui-kit/blob/1df776531d0e75a87371358db8e6ffa9c63aa77d/DemoMaster/public_html/WEB-INF/web.xml#L5)
- [UIKitCommon/src/oracle/apps/uikit/common/bean/UtilsBean.java line 228](https://github.com/oracle/apps-cloud-ui-kit/blob/1df776531d0e75a87371358db8e6ffa9c63aa77d/UIKitCommon/src/oracle/apps/uikit/common/bean/UtilsBean.java#L228)
- [UIKitCommon/src/oracle/apps/uikit/common/bean/UtilsBean.java line 223](https://github.com/oracle/apps-cloud-ui-kit/blob/1df776531d0e75a87371358db8e6ffa9c63aa77d/UIKitCommon/src/oracle/apps/uikit/common/bean/UtilsBean.java#L223)

Requirements:

- [12.2.1.4 Defining ADF Security Policies](https://docs.oracle.com/en/middleware/developer-tools/adf/12.2.1.4/develop/enabling-adf-security-fusion-web-application.html)
- [ASVS 5.0.0 V8.2.1 V8.2.2 V8.3.1](https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/docs_en/OWASP_Application_Security_Verification_Standard_5.0.0_en.json)

### UI-03 JSF and ADF library alignment

Category: other-practices. Evidence status: runtime verification needed. Fix status: proposed.

Role: deployment operator. Operation: build and deploy on 12.2.1.4 JDK 8.

Entry point: README requests migration and ADF library rebuilds; the checked-in descriptor pins JSF 1.2.

Server check: An exact-match library requirement and compiler Default settings do not establish target compatibility.

Data access: Root and packaged UIKitCommon JARs differ by hash; deployed choice is unverified.

Impact and limits: No source-only review can claim a successful target deployment.

Proposed correction: Migrate in an isolated matching JDeveloper environment, reconcile the exact JSF reference using target documentation, rebuild ADF libraries in dependency order and record the tested EAR and dependency hashes. Do not blindly change only the JSF version.

Justification: The target sample/setup guidance establishes the need for matching tools and schema; it does not certify this independent UI kit.

Validation: Compile and deploy with matching licensed libraries; test each UI module, auth policy, iframe and rollback. Record JDK vendor/update and PSU.

Rollback: Retain the previous tested EAR and matching dependencies; do not mix library generations.

Evidence:

- [DemoMaster/public_html/WEB-INF/weblogic.xml line 10](https://github.com/oracle/apps-cloud-ui-kit/blob/1df776531d0e75a87371358db8e6ffa9c63aa77d/DemoMaster/public_html/WEB-INF/weblogic.xml#L10)
- [DemoMaster/DemoMaster.jpr line 84](https://github.com/oracle/apps-cloud-ui-kit/blob/1df776531d0e75a87371358db8e6ffa9c63aa77d/DemoMaster/DemoMaster.jpr#L84)
- [README.md line 34](https://github.com/oracle/apps-cloud-ui-kit/blob/1df776531d0e75a87371358db8e6ffa9c63aa77d/README.md#L34)

Requirements:

- [12.2.1.4 Setting Up the Summit Sample Applications for Oracle ADF](https://docs.oracle.com/en/middleware/developer-tools/adf/12.2.1.4/develop/introduction-adf-sample-application.html)

## Historical full report from version 0.2.1

# Oracle Apps Cloud UI Kit Audit

## Outcome and scope

This is an ADF demonstration suite designed to run on WebLogic with server-side Java beans, reusable UI components, navigation and task flows. It is more than static UI artwork, but it is not a complete production CRM, ERP or HCM system. The inspected business data is predominantly hard-coded or maintained in session memory. A separate exchange-rate demo is packaged in a ZIP and also returns static rates rather than calling a live financial service.

PQC Migrator 0.2.0 initially scanned 119 supported files with zero crypto-pattern findings. Version 0.2.1 was developed during this assessment to include ADF and related web formats. The expanded source-only run scanned 179 files with zero findings; the extracted PaaS sample contributed 23 scanned files with zero findings. Four manual findings or deployment gates remain open. Zero matches do not establish quantum safety, production security or Oracle runtime compatibility.

Assessment date: 5 December 2026, Asia/Dubai. Repository: https://github.com/oracle/apps-cloud-ui-kit . Pinned commit: 1df776531d0e75a87371358db8e6ffa9c63aa77d, dated 5 October 2017. Remote HEAD was checked before cloning. Application source was not changed, compiled, deployed or executed. No application endpoint was contacted.

## What code and applications are included

| Project | Function evidenced in the repository |
|---|---|
| DemoMaster | Main UI shell, welcome page, springboard, filmstrip, appearance and announcements; hosts the PaaS iframe |
| DemoCRM | Contacts, contact map, opportunities and CRM infolets |
| DemoFIN | Financial-report screens, sales-revenue report and Finance infolets |
| DemoHCM | My Team, performance/evaluation screens and HCM infolets |
| DemoData | Java model objects and session-memory collections used by the demo screens |
| UIKitCommon | Shared ADF page templates, declarative components, Java helpers, JavaScript, themes and image assets |
| GlobalExchangeRates in ZIP | Separate ADF workspace with rate charts, relative-rate screens, Java beans and Jettison JSON dependency |

The main stack is Java with Oracle ADF Faces/JSF, JSPX pages, JSFF fragments, XML bindings/task flows, JavaScript, jQuery and CSS. The repository does not demonstrate a React, Angular, Python or Node backend. AppsCloudUIKit.jws includes an EAR deployment profile; the README describes opening the workspace and deploying or running the welcome page with JDeveloper/WebLogic. This is an intended execution path, not a build or deployment pass from this audit.

There are 16,022 tracked files. The root inventory includes 30 Java files, 8 JavaScript files, 40 JSFF fragments, 9 JSPX pages, 1 HTML file, 76 XML files, 3 CPX files, 6 JPR projects, 1 JWS workspace, 5 properties files and 15 CSS files. Assets dominate the count: 15,490 PNG and 275 SVG files, plus 9 GIF and 7 JPG files. There are also 34 ADF diagram files, 5 JARs, a ZIP, PDF and EPUB documentation, and a Windows Thumbs.db file. Thumbs.db is not evidence of an application database.

DemoData SessionState.java populates sample people, opportunities and report models in memory; its Math.random use generates demonstration percentages, not cryptographic keys. It parses a bundled menu resource. In the extracted PaaS app, RelativeRatesBean.java lines 59 onward return fixed JSON dated 2017, and getDataSource identifies static currency exchange rates. No real customer persistence or live SaaS transaction backend was demonstrated by these paths. A production application would still need its actual business services, data persistence, authorization and operational configuration.

Evidence: https://github.com/oracle/apps-cloud-ui-kit/blob/1df776531d0e75a87371358db8e6ffa9c63aa77d/README.md

Evidence: https://github.com/oracle/apps-cloud-ui-kit/blob/1df776531d0e75a87371358db8e6ffa9c63aa77d/DemoData/src/oracle/apps/uikit/memoryCache/SessionState.java

## Audit execution and coverage

| Run | Plugin and rules | Supported files scanned | Crypto-pattern findings |
|---|---|---:|---:|
| Original root baseline | 0.2.0, rules 2 | 119 | 0 |
| Expanded root validation | 0.2.1, rules 3 | 179 | 0 |
| Clean comparison snapshot | 0.2.1, rules 3 | 179 | 0 |
| Extracted PaaS sample | 0.2.1, rules 3 | 23 | 0 |

The original baseline was retained. Validation under rules 3 passed with zero fixed, waived, open or new scanner items and explicitly noted the version change. A separate source-only comparison was created to quantify added coverage, not to erase a failing baseline. Expanded-sample validation also passed. No waivers were introduced and no application remediation was performed. Four manual items below are independent of those scanner counts.

One intermediate comparison used an external output folder while a prior pqc-audit folder remained in the input tree. It reported 21 matches, all in the generated findings.json metadata, producing 13 synthetic tasks. These are report contamination, not application findings. The intermediate evidence is retained. The original report folder was moved intact outside the source tree, and the source-only comparison then returned zero findings across 179 files. This limitation is explicitly covered in the new audit guidance; arbitrary report folders are not automatically safe to rescan.

Two root lines longer than 2,000 characters were skipped by the scanner. Files larger than 1 MB, minified files and other unsupported formats are not comprehensively scanned. This is pattern matching, not a whole-program data-flow or full dependency vulnerability analysis. Root and archive file counts are separate coverage measures and must not be interpreted as unique executable modules.

paas-application.zip was expanded into an isolated workspace folder after checking path containment, link entries, entry limits and expanded size. It contains 113 entries with 42,574,972 expanded bytes. Archive SHA256: 5d0141c1c36c18c1622d64ae362c7e3ae207e60665e2e7d9546fa955565ec2a0. Java source and configuration were reviewed separately from build caches, Mac metadata and packaged libraries.

Five root ADF libraries and two extracted JARs were inventoried by hash, manifest and class-file header. Their bytecode bodies were not comprehensively audited. Root ADF libraries carry major class version 50; that observation is not proof of framework compatibility on Java 8. Jettison's manifest and Maven metadata identify version 1.1. The root and ZIP copies of adflibUIKitCommon.jar have different hashes, so they must not be assumed identical. Full library inventory, source counts, scanner reports and findings JSON are preserved locally. PDF/EPUB documentation and every image asset were not exhaustively reviewed.

## Manual findings and deployment gates

### UI 01 Plaintext embedded application connection

Status: OPEN. Priority: high if real sessions or sensitive data are introduced. Confidence: high for the source behavior; deployment exposure is unverified.

DemoMaster/public_html/oracle/apps/uikit/page/PaaSApplication.jsff line 15 sets the iframe source to an HTTP URL for GlobalExchangeRates. Line 11 displays the same address. Host and port come from the request through DemoData SessionState.java lines 122 to 132, while the scheme remains hard-coded. This is an active frame address, unlike XML namespace identifiers. On an HTTPS parent page it can cause mixed-content blocking; plaintext deployment offers no transport confidentiality.

Review the actual deployment origins, proxy termination and supported secure endpoint. Do not merely replace a string without verifying the destination configuration. Test HTTPS rendering, iframe behavior, expected certificate identity, rejected untrusted certificates and absence of unintended plaintext fallback. No frame or live destination was loaded in this review. Retain the original test configuration for controlled rollback, without permitting automatic insecure production fallback.

Evidence: https://github.com/oracle/apps-cloud-ui-kit/blob/1df776531d0e75a87371358db8e6ffa9c63aa77d/DemoMaster/public_html/oracle/apps/uikit/page/PaaSApplication.jsff#L15

### UI 02 Legacy dependencies and DOM input review

Status: OPEN. Priority: medium, raised if untrusted input reaches affected sinks. Confidence: high for the shipped jQuery version; application exploitation has not been demonstrated.

UIKitCommon/public_html/js/jquery-3.1.1.js identifies version 3.1.1 in its banner and runtime version constant. DemoMaster/public_html/Welcome.jspx line 16 and FilmStrip.jspx line 17 actively load that library. The maintainer's CVE-2020-11022 advisory covers versions from 1.2 to below 3.5.0 when untrusted HTML reaches affected DOM manipulation methods. This is evidence of an affected dependency version, not proof that this application has an exploitable input path.

homeGrid.js lines 105 and 107 use html and append; filmStrip.js line 109 uses html. Menu data is assembled into HTML. The reviewed demo uses bundled menu data, so attacker control is not established. Trace any future configurable or service-supplied labels, URLs and HTML before production reuse. Test malicious input rejection, correct context encoding, ADF partial-page rendering, menus, theme switching and browser behavior when updating to a currently supported compatible dependency. Do not assume 3.5.0 is the current recommended release merely because it fixed this advisory.

The PaaS app also bundles Jettison 1.1 and parses fixed demo JSON. Its metadata was verified, but this audit did not complete a transitive advisory or reachability analysis for every JAR. Record that dependency as an outstanding review item before replacing static data with external responses. No library was upgraded. Use a tested release artifact and explicit rollback criteria for eventual dependency changes.

Maintainer advisory: https://github.com/jquery/jquery/security/advisories/GHSA-gxr4-xjj5-5px2

Evidence: https://github.com/oracle/apps-cloud-ui-kit/blob/1df776531d0e75a87371358db8e6ffa9c63aa77d/DemoMaster/public_html/Welcome.jspx#L16

### UI 03 Target version and packaged library alignment

Status: OPEN deployment gate. Priority: high before adoption on the requested stack. Confidence: high for conflicting source metadata, unknown for actual runtime success.

The README targets JDeveloper 11.1.1.9.x and describes migration to 12c followed by rebuilding DemoData, UIKitCommon, DemoCRM, DemoFIN and DemoHCM libraries in that order. Its 12.1.3 workaround discusses JSF 2.0 to 2.1, but the checked-in DemoMaster weblogic.xml line 10 requires JSF 1.2 with exact-match true at line 11. DemoMaster.jpr lines 84 and 85 use source/target Default. These facts do not establish support for ADF/WebLogic 12.2.1.4 with Oracle JDK 8.

Reconcile actual descriptors, requested product/JDK/PSU versions and bundled-library provenance in an isolated licensed JDeveloper environment. Preserve migration diffs and rebuild dependent libraries before packaging. Different hashes for the two UIKitCommon JAR copies require verification of which artifacts are deployed. Compile, deploy and exercise navigation, CRM/Finance/HCM flows and the separate rates application. Use versioned deployment artifacts for rollback. No version rewrite, Java compilation, EAR deployment or certification claim was made here.

Evidence: https://github.com/oracle/apps-cloud-ui-kit/blob/1df776531d0e75a87371358db8e6ffa9c63aa77d/DemoMaster/public_html/WEB-INF/weblogic.xml#L10

### UI 04 Authentication and authorization evidence gap

Status: OPEN verification gate. Priority: high before using real business data. Confidence: high about inspected source configuration; no authentication bypass is asserted.

The main web.xml declares ADF/Trinidad filters and servlet mappings but no local login-config or security-constraint. UtilsBean.java lines 223 to 229 contains role and authentication helper methods; the reviewed source search did not show enforcement call sites for these helpers. Their existence alone cannot establish protected task-flow access. External SSO, deployment policy or proxy controls could supply protections not present in this checkout.

Verify direct access to pages, fragments, task flows and services as anonymous and differently privileged users. Review ADF/OPSS policy, session cookies, timeout/logout, cross-user requests and CSRF behavior in the actual deployment. A headless query parameter hides UI presentation and is not itself authorization. Client-side JSF state saving is configured; that setting alone does not prove a lack of state integrity protection. Require tamper testing against the matching runtime rather than treating it as a confirmed vulnerability. Preserve validated access controls in any deployment rollback.

Evidence: https://github.com/oracle/apps-cloud-ui-kit/blob/1df776531d0e75a87371358db8e6ffa9c63aa77d/DemoMaster/public_html/WEB-INF/web.xml

## PQ migration and verification status

No covered custom call site currently justifies an automatic RSA/ECC replacement. The crypto that matters may live in browser/server TLS, ADF/JSF state protection, identity providers, framework libraries, storage, certificates and external services. Those runtime boundaries are not represented completely by this UI demo. Record data sensitivity and required confidentiality lifetime before prioritizing harvest-now-decrypt-later risk. Encrypted transport alone does not establish PQ negotiation.

Static review is complete within the stated boundaries. Java 8 compilation, live ADF/WebLogic deployment, authentication/authorization testing, browser execution and cryptographic interoperability are NOT ASSESSED. No matching Oracle installation or test domain was available. Tests of the plugin's synthetic fixtures do not establish that this third-party application runs on the requested stack.

## Plugin improvement and regression checks

No additional external skill is required for this static audit. Version 0.2.1 extends the existing audit skill with an ADF UI reference covering architecture/data provenance, archive isolation, endpoint context, dependency reachability and runtime evidence gates. The scanner adds JSP, JSPX, JSFF, JPR, JWS, CPX, WSDL, HTML and XHTML inputs. Rules version advances from 2 to 3 so validation identifies newly detectable findings without silently rewriting baselines. Algorithm patterns remain unchanged and upstream remediation text remains advisory, not a vendor support guarantee.

New regression cases cover crypto detection and removal in nine added file types, XML namespace/comment negative controls, and a rules-2 baseline with a newly detectable JSFF finding. Existing upstream and multilingual suites check that this coverage addition does not alter the other detection behavior. The historical byte-for-byte upstream assertion was updated to permit only the documented rules-version and extension changes. Windows CRLF skill frontmatter is now accepted by the packaging test. Final execution evidence is retained separately; failed intermediate test attempts are not represented as passes.

Version 0.2.1 is a local/package update; the installed cache remains 0.2.0 until refreshed. The complete Markdown and FMW-styled Word report remain default outputs. Future repositories should drive concrete rules, guidance and regression improvements, not unsupported claims that the plugin automatically learns.

## Next actions

1. Review the four open manual findings and select the specific demonstration modules to adopt. No finding is marked fixed or waived.
2. Reconcile the target Oracle/JDK/PSU versions and build matching ADF libraries in an isolated licensed environment.
3. Verify authorization, secure transport, iframe behavior and dependency input paths before connecting real services or business data.
4. Inventory actual runtime cryptographic boundaries and peer capabilities, then design supported PQ changes with interoperability and rollback tests.
5. Refresh the installed PQC plugin to 0.2.1 after reviewing the release test evidence. Keep original audit baselines and full report revisions.

The Word document uses the requested FMW appearance without shortening findings or caveats. Markdown is preserved byte-for-byte and ordered text/table-cell equivalence is checked. Visual QA and font substitution details are recorded separately. Oracle artwork does not imply authorship, endorsement or certification of this assessment.