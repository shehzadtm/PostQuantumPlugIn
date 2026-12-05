# ADF Spring Security Cryptography and Security Review

## Source and test provenance

| Item | Details |
| --- | --- |
| Original Git URL (primary source) | https://github.com/florinmarcus/adf-spring-security |
| Reviewed revision | 7718fd8f0362f36a240a69167e30b6cd14378bd3 |
| Local scan folder (secondary) | C:/customer data/PostQuantumPlugin/audit-targets/adf-spring-security (sparse source checkout) |
| Review date | 5 December 2026 Asia/Dubai; scanner timestamp 2026-12-05T16:58:58Z |
| Analysis and test environment | Windows local source review using plugin 0.4.2, rules v4. No application server started. |
| Checks performed | 31 text files scanned; zero crypto-pattern matches. ADF collector: 38 records, zero parse issues. Manual login, policy, session, bindings and dependency review. |
| Test evidence | reports/adf-spring-security-042/scanner/findings.json; adf-evidence.json; findings-reviewed.json; tracked-tree.txt (workspace-relative). |
| Application runtime verification | NOT ASSESSED: Java compilation, Payara/ADF or WebLogic deployment, authentication/session attacks, database connectivity and PQ TLS negotiation. |

## 1 Document control

| Item | Details |
| --- | --- |
| Report date | 5 December 2026 Asia/Dubai |
| Plugin | Oracle ADF Post-Quantum Cryptography & Security Auditor 0.4.2 |
| Assessment | Source review; runtime validation is separate |
| Review status | Prepared for stakeholder review; not vendor certification |

## 2 Executive overview

This review records 5 findings or verification gaps. Cryptography and post-quantum readiness come first, followed by security and other practices. Severity describes assessed impact; evidence status describes what has been established. Proposed corrections have not been applied unless explicitly marked otherwise.

| Critical | Serious | Medium | Low |
| --- | --- | --- | --- |
| 0 | 1 | 4 | 0 |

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
| SPR-C01 Transport and cryptographic deployment evidence | Cryptography / PQC | Medium | Before deployment, inventory browser-to-edge, edge-to-container and JDBC legs; enforce authenticated TLS and verify certificate trust/hostname handling. Record JDK/provider versions, key exchange and fallback evidence before claiming PQ readiness. Keep key material outside the repository. |
| SPR-S01 Hard-coded demo authentication | Security | Serious | Remove the custom constant-comparison login path and production demo account. Route login through a supported Spring authentication filter and provider backed by an approved identity store; use an adaptive password encoder if local password storage is required. Align the login action and processing URL. |
| SPR-S02 CSRF protection disabled | Security | Medium | Re-enable CSRF protection and integrate token delivery/validation for login and ADF full and partial requests. Use narrowly justified exemptions only for endpoints with a verified alternative defense. |
| SPR-S03 Custom authentication session lifecycle | Security | Medium | Prefer the standard authentication filter/provider lifecycle. If a custom endpoint is necessary, integrate the matching-version session authentication strategy, credential erasure and security-context persistence, and test logout cleanup. Do not copy newer Spring 6/7 persistence defaults into 5.6 blindly. |
| SPR-O01 Dependency and deployment compatibility | Other practices | Medium | Obtain and hash actual deployed dependencies, produce an SBOM, assess current primary advisories and reachability, then choose a maintained compatible stack. Rebuild and test on the declared Payara/ADF environment; treat WebLogic 12.2.1.4 as a separate migration validation. |

## 5 Detailed finding records

### SPR-C01 Transport and cryptographic deployment evidence

| Item | Details |
| --- | --- |
| Category | cryptography-pqc |
| Severity | Medium |
| Severity justification | Conditional deployment gate for credential confidentiality; no plaintext deployment or broken algorithm is demonstrated. |
| Evidence status | runtime verification needed |
| Correction status | proposed |
| Affected role | Application user or deployment operator |
| Resource | Transport and cryptographic deployment evidence |
| Operation | Submit credentials and connect to datasource |
| Entry point | The relative login form posts to adflogin; the model references an external JNDI datasource. |
| Server-side check | No inspected source establishes effective TLS termination, certificates, negotiated groups or datasource encryption. |
| Data access | Login credentials and any later database data cross deployment-dependent boundaries. |
| Impact and limitations | 31 scanned source files have zero crypto-pattern matches. This does not establish PQ protection or secure deployed transport. No custom RSA/ECC replacement is justified by the inspected source. |
| Proposed correction | Before deployment, inventory browser-to-edge, edge-to-container and JDBC legs; enforce authenticated TLS and verify certificate trust/hostname handling. Record JDK/provider versions, key exchange and fallback evidence before claiming PQ readiness. Keep key material outside the repository. |
| Best-practice justification | Transport and key-store controls are deployment evidence, not properties inferred from a relative form URL. PQ key exchange must be verified separately from ordinary TLS. |
| Validation and acceptance | Capture redacted TLS/certificate and JDBC configuration evidence; reject invalid certificates; test no HTTP credential submission or downgrade. Record actual negotiated PQ or classical groups. Do not change providers without support checks. |
| Rollback | Keep a versioned application and configuration rollback in an isolated test environment. Do not restore demo credentials or disabled protection for real users. |
| Repository | https://github.com/florinmarcus/adf-spring-security |
| Source revision | 7718fd8f0362f36a240a69167e30b6cd14378bd3 |
| Evidence 1 | [ViewController/public_html/login.html line 7](https://github.com/florinmarcus/adf-spring-security/blob/7718fd8f0362f36a240a69167e30b6cd14378bd3/ViewController/public_html/login.html#L7) |
| Evidence 2 | [Model/src/model/common/bc4j.xcfg line 7](https://github.com/florinmarcus/adf-spring-security/blob/7718fd8f0362f36a240a69167e30b6cd14378bd3/Model/src/model/common/bc4j.xcfg#L7) |
| Evidence 3 | [src/META-INF/jps-config.xml line 10](https://github.com/florinmarcus/adf-spring-security/blob/7718fd8f0362f36a240a69167e30b6cd14378bd3/src/META-INF/jps-config.xml#L10) |
| Reference 1 | [OPSS 12.2.1.4 Credentials keys and certificates; scope differs from Spring/Payara](https://docs.oracle.com/en/middleware/fusion-middleware/platform-security/12.2.1.4/jisec/stores.html) |
| Reference 2 | [WebLogic 12.2.1.4; applies if migrating to WebLogic Host name verification](https://docs.oracle.com/en/middleware/fusion-middleware/weblogic-server/12.2.1.4/secmg/hostname_verifier.html) |


### SPR-S01 Hard-coded demo authentication

| Item | Details |
| --- | --- |
| Category | security |
| Severity | Serious |
| Severity justification | Public demo credentials would grant access if this path were reused for real users; this is a production reuse gate, not a claim of compromise. |
| Evidence status | confirmed in source |
| Correction status | proposed |
| Affected role | Application user or deployment operator |
| Resource | Hard-coded demo authentication |
| Operation | Authenticate through POST adflogin |
| Entry point | login.html posts to the mapped public adflogin servlet. |
| Server-side check | LoginServlet compares the supplied values with constants, then creates a trusted token; the configured UserDetailsService is not called by this servlet. |
| Data access | Authenticated users can reach the home page; the current model returns a fixed literal from DUAL. No real customer records are demonstrated. |
| Impact and limitations | Credential values exist in Java and the README; report values are redacted. Encoding an in-memory user elsewhere does not protect the separate constant-comparison servlet. |
| Proposed correction | Remove the custom constant-comparison login path and production demo account. Route login through a supported Spring authentication filter and provider backed by an approved identity store; use an adaptive password encoder if local password storage is required. Align the login action and processing URL. |
| Best-practice justification | Spring marks its default-password demo builder unsuitable for production. Trusted authentication should follow validated provider checks rather than duplicate credential logic in a servlet. |
| Validation and acceptance | Verify correct and incorrect credentials, disabled/locked users, unauthenticated direct URLs and rate limiting; prove the old demo values cannot authenticate. Confirm login form reaches the intended provider. |
| Rollback | Keep a versioned application and configuration rollback in an isolated test environment. Do not restore demo credentials or disabled protection for real users. |
| Repository | https://github.com/florinmarcus/adf-spring-security |
| Source revision | 7718fd8f0362f36a240a69167e30b6cd14378bd3 |
| Evidence 1 | [ViewController/public_html/login.html line 7](https://github.com/florinmarcus/adf-spring-security/blob/7718fd8f0362f36a240a69167e30b6cd14378bd3/ViewController/public_html/login.html#L7) |
| Evidence 2 | [ViewController/public_html/WEB-INF/web.xml line 61](https://github.com/florinmarcus/adf-spring-security/blob/7718fd8f0362f36a240a69167e30b6cd14378bd3/ViewController/public_html/WEB-INF/web.xml#L61) |
| Evidence 3 | [ViewController/src/com/redsam/adfsecurity/LoginServlet.java line 57](https://github.com/florinmarcus/adf-spring-security/blob/7718fd8f0362f36a240a69167e30b6cd14378bd3/ViewController/src/com/redsam/adfsecurity/LoginServlet.java#L57) |
| Evidence 4 | [ViewController/src/com/redsam/adfsecurity/LoginServlet.java line 60](https://github.com/florinmarcus/adf-spring-security/blob/7718fd8f0362f36a240a69167e30b6cd14378bd3/ViewController/src/com/redsam/adfsecurity/LoginServlet.java#L60) |
| Evidence 5 | [ViewController/src/com/redsam/adfsecurity/SpringSecurityConfig.java line 50](https://github.com/florinmarcus/adf-spring-security/blob/7718fd8f0362f36a240a69167e30b6cd14378bd3/ViewController/src/com/redsam/adfsecurity/SpringSecurityConfig.java#L50) |
| Reference 1 | [Spring Security 5.6.1 withDefaultPasswordEncoder demo-only warning](https://raw.githubusercontent.com/spring-projects/spring-security/5.6.1/core/src/main/java/org/springframework/security/core/userdetails/User.java) |
| Reference 2 | [Spring Security 5.6.12 API (same 5.6 family) Trusted three-argument constructor and eraseCredentials](https://docs.spring.io/spring-security/site/docs/5.6.12/api/org/springframework/security/authentication/UsernamePasswordAuthenticationToken.html) |


### SPR-S02 CSRF protection disabled

| Item | Details |
| --- | --- |
| Category | security |
| Severity | Medium |
| Severity justification | The disabling statement and tokenless login form are confirmed; a cross-site exploit and business-data modification are not demonstrated. |
| Evidence status | confirmed in source |
| Correction status | proposed |
| Affected role | Application user or deployment operator |
| Resource | CSRF protection disabled |
| Operation | Login and session-based state changes |
| Entry point | The browser posts credentials from login.html to adflogin. |
| Server-side check | SpringSecurityConfig explicitly calls http.csrf().disable(); the custom form has no token field. |
| Data access | The current home page is a minimal demonstration; future update operations increase impact. |
| Impact and limitations | Global disabling removes the Spring synchronizer-token check. ADF state machinery is not evidence that the independent custom servlet is protected. |
| Proposed correction | Re-enable CSRF protection and integrate token delivery/validation for login and ADF full and partial requests. Use narrowly justified exemptions only for endpoints with a verified alternative defense. |
| Best-practice justification | The 5.6.1 CsrfFilter implements server validation of tokens on unsafe methods. Browser forms and AJAX need compatible token submission. |
| Validation and acceptance | Reject missing/incorrect/cross-session tokens on login and state-changing requests while legitimate full/partial ADF requests succeed. Exercise session expiry and logout. |
| Rollback | Keep a versioned application and configuration rollback in an isolated test environment. Do not restore demo credentials or disabled protection for real users. |
| Repository | https://github.com/florinmarcus/adf-spring-security |
| Source revision | 7718fd8f0362f36a240a69167e30b6cd14378bd3 |
| Evidence 1 | [ViewController/src/com/redsam/adfsecurity/SpringSecurityConfig.java line 41](https://github.com/florinmarcus/adf-spring-security/blob/7718fd8f0362f36a240a69167e30b6cd14378bd3/ViewController/src/com/redsam/adfsecurity/SpringSecurityConfig.java#L41) |
| Evidence 2 | [ViewController/public_html/login.html line 7](https://github.com/florinmarcus/adf-spring-security/blob/7718fd8f0362f36a240a69167e30b6cd14378bd3/ViewController/public_html/login.html#L7) |
| Reference 1 | [Spring Security 5.6.1 Synchronizer token validation for state-changing methods](https://raw.githubusercontent.com/spring-projects/spring-security/5.6.1/web/src/main/java/org/springframework/security/web/csrf/CsrfFilter.java) |


### SPR-S03 Custom authentication session lifecycle

| Item | Details |
| --- | --- |
| Category | security |
| Severity | Medium |
| Severity justification | The servlet omits explicit session strategy and credential erasure; effective framework/container behavior needs testing before asserting session fixation. |
| Evidence status | runtime verification needed |
| Correction status | proposed |
| Affected role | Application user or deployment operator |
| Resource | Custom authentication session lifecycle |
| Operation | Establish authenticated session |
| Entry point | POST adflogin constructs a token after its local comparison. |
| Server-side check | The three-argument constructor receives the submitted password; the servlet sets SecurityContextHolder directly without an explicit SessionAuthenticationStrategy or eraseCredentials call. |
| Data access | Security context handling can affect authenticated session state; persistence and cookie behavior were not exercised. |
| Impact and limitations | The servlet route may miss normal authentication lifecycle hooks. The inspected code retains the password in the token; session storage duration and actual fixation susceptibility are unverified. |
| Proposed correction | Prefer the standard authentication filter/provider lifecycle. If a custom endpoint is necessary, integrate the matching-version session authentication strategy, credential erasure and security-context persistence, and test logout cleanup. Do not copy newer Spring 6/7 persistence defaults into 5.6 blindly. |
| Best-practice justification | The trusted token constructor is intended for verified authentication providers; session strategy and persistence behavior differ by Spring version. |
| Validation and acceptance | Compare session IDs before and after login; verify old session cannot access protected resources, raw credentials are erased, logout invalidates access and concurrent requests remain isolated. |
| Rollback | Keep a versioned application and configuration rollback in an isolated test environment. Do not restore demo credentials or disabled protection for real users. |
| Repository | https://github.com/florinmarcus/adf-spring-security |
| Source revision | 7718fd8f0362f36a240a69167e30b6cd14378bd3 |
| Evidence 1 | [ViewController/src/com/redsam/adfsecurity/LoginServlet.java line 59](https://github.com/florinmarcus/adf-spring-security/blob/7718fd8f0362f36a240a69167e30b6cd14378bd3/ViewController/src/com/redsam/adfsecurity/LoginServlet.java#L59) |
| Evidence 2 | [ViewController/src/com/redsam/adfsecurity/LoginServlet.java line 60](https://github.com/florinmarcus/adf-spring-security/blob/7718fd8f0362f36a240a69167e30b6cd14378bd3/ViewController/src/com/redsam/adfsecurity/LoginServlet.java#L60) |
| Reference 1 | [Spring Security 5.6.12 API (same 5.6 family) Trusted three-argument constructor and eraseCredentials](https://docs.spring.io/spring-security/site/docs/5.6.12/api/org/springframework/security/authentication/UsernamePasswordAuthenticationToken.html) |
| Reference 2 | [Current guide 7.2.0; version differences explicitly noted Session management components and manual authentication; verify 5.6 implementation](https://docs.spring.io/spring-security/reference/servlet/authentication/session-management.html) |


### SPR-O01 Dependency and deployment compatibility

| Item | Details |
| --- | --- |
| Category | other-practices |
| Severity | Medium |
| Severity justification | Declared versions and missing inspected binary content create a release verification gate; no exploitable dependency CVE is asserted. |
| Evidence status | runtime verification needed |
| Correction status | proposed |
| Affected role | Application user or deployment operator |
| Resource | Dependency and deployment compatibility |
| Operation | Build and deploy the demonstration |
| Entry point | README targets Payara 5 with ADF Essentials and JDeveloper 12.2.1.4. |
| Server-side check | JDeveloper metadata references Spring Framework 5.3.15, Boot 2.6.3 and Security 5.6.1; sparse source review does not establish packaged or deployed versions. |
| Data access | Framework libraries mediate HTTP/authentication and ADF runtime access. |
| Impact and limitations | Spring 5.3.15 falls within the advisory version range for CVE-2022-22965. Its described JDK 9+/Tomcat WAR exploit prerequisites are not established here; user target JDK 8 and repository target Payara differ. Do not label this application confirmed vulnerable to that exploit. |
| Proposed correction | Obtain and hash actual deployed dependencies, produce an SBOM, assess current primary advisories and reachability, then choose a maintained compatible stack. Rebuild and test on the declared Payara/ADF environment; treat WebLogic 12.2.1.4 as a separate migration validation. |
| Best-practice justification | Dependency declarations alone do not establish runtime selection or exploitability; the Spring advisory specifies environmental conditions. |
| Validation and acceptance | Compile and deploy with licensed matching ADF libraries, reconcile JAR hashes, test Spring filter registration and authentication, then verify supported updates and negative security cases. |
| Rollback | Keep a versioned application and configuration rollback in an isolated test environment. Do not restore demo credentials or disabled protection for real users. |
| Repository | https://github.com/florinmarcus/adf-spring-security |
| Source revision | 7718fd8f0362f36a240a69167e30b6cd14378bd3 |
| Evidence 1 | [README.md line 6](https://github.com/florinmarcus/adf-spring-security/blob/7718fd8f0362f36a240a69167e30b6cd14378bd3/README.md#L6) |
| Evidence 2 | [ViewController/ViewController.jpr line 367](https://github.com/florinmarcus/adf-spring-security/blob/7718fd8f0362f36a240a69167e30b6cd14378bd3/ViewController/ViewController.jpr#L367) |
| Evidence 3 | [ViewController/ViewController.jpr line 419](https://github.com/florinmarcus/adf-spring-security/blob/7718fd8f0362f36a240a69167e30b6cd14378bd3/ViewController/ViewController.jpr#L419) |
| Reference 1 | [CVE-2022-22965 advisory Affected versions and exploit prerequisites](https://spring.io/security/cve-2022-22965/) |


## 6 Complete supporting assessment context

The following context is retained in full. Historical versions and findings are labelled in the source assessment and are not additional findings in the current count.

### Outcome and coverage

This is an authentication integration demonstration, not a complete production application. Do not deploy it unchanged for real users. Five review findings comprise one Serious and four Medium items; no Critical issue or successful exploit is asserted. Corrections are proposed, not applied. The scanner independently found zero cryptographic-pattern matches and created zero migration tasks.

The remote HEAD and clean local checkout were checked at commit 7718fd8f0362f36a240a69167e30b6cd14378bd3. Git tracks 71 paths. The existing sparse checkout materializes source/configuration formats and excludes binary dependencies and wallet files. The scan covers 31 text files; the collector returned 38 structural records, zero grants, zero application roles and zero parse issues. These are collector counts, not proof of absent Spring authorization. DTD definitions were not loaded. No bytecode, EAR contents or dependency manifests were inspected. A binary-inventory file is empty because binary files are absent from this sparse working tree, not absent from Git.

### Layer and operation trace

| Layer | Source evidence and interpretation |
| --- | --- |
| UI | login.html posts to adflogin. home.jspx displays a secured-page heading; public.jspx is explicitly permitted. No production workflow is demonstrated. |
| Authentication | web.xml maps adflogin to LoginServlet. The servlet performs a constant comparison and directly sets the context. The separately configured form-login provider is a different path. |
| Authorization | SpringSecurityConfig permits a small list of routes then requires authentication for other requests. No role-specific or record-specific authorization is established. The servlet grants ROLE_USER while the in-memory user uses another role; authenticated-only matching currently does not differentiate them. Native OPSS policy behavior must not be assumed on Payara. |
| Bindings and model | DataBindings.cpx maps home.jspx to homePageDef; its iterator references AppModuleDataControl and ViewObj1. AppModule exposes ViewObj1. ViewObj.xml line 19 returns a fixed string from Oracle DUAL. No write operation, entity ownership policy or customer record set is demonstrated. |
| Database | bc4j.xcfg references an external JNDI datasource. Credentials, privileges, transport and database policies are not supplied as deployed evidence. |
| Runtime | README names Payara 5 with ADF Essentials. JDeveloper metadata is not proof of WebLogic compatibility or deployed filter ordering. |

### Additional observations and exclusions

Git tracks src/META-INF/cwallet.sso and its lock file. jps-config.xml declares a local credential-store provider. Wallet contents were not retrieved, decoded or validated; no exposed production secret or private key is asserted. An owner should establish whether the wallet contains only disposable sample material and keep real environment credentials out of distribution. Git object identifiers are retained in tracked-tree.txt as provenance, not as SHA256 binary-content verification.

application.properties enables Spring Security DEBUG logging; LoginServlet writes principal details to stderr. Review log access, retention and data minimization before production; no password logging was demonstrated. web.xml sets client-side JSF state and differentOrigin frame busting. Neither setting alone proves missing state integrity or effective clickjacking defense. Test state tampering, response headers and cookie settings on the actual runtime.

The login failure configuration points to faces/login.jspx, but the inspected tree contains login.html rather than that JSPX page. The custom servlet uses its own failure redirect. Reconcile both authentication routes when correcting the login architecture.

No external application endpoint was contacted. No source fixes, waivers, password use, wallet extraction or application deployment occurred. No exhaustive CVE inventory or full data-flow analysis is claimed. Current Spring reference pages describe newer releases and are used only for concepts explicitly qualified in the finding; 5.6 source/API references support the legacy implementation review.

### Acceptance plan

1. Replace demonstration authentication and prove demo credentials no longer work.
2. Verify CSRF enforcement on login and ADF partial/full state-changing requests.
3. Verify session rotation, credential erasure, logout and direct-resource access for anonymous and authenticated users.
4. For future business operations, trace server-side role and record ownership checks through bindings to SQL; test cross-user and cross-role denial.
5. Inventory actual dependencies and runtime versions, then compile/deploy on the intended supported stack.
6. Validate each TLS and datasource leg, trust and key lifecycle; record PQ handshake evidence separately. A TLS connection alone is not a PQ result.
