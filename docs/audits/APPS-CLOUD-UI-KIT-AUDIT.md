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