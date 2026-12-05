# Oracle sample audit and candidate selection — 2026-12-05

## Conclusion
Use tompeez/BlogDigitalClock (develop) for the first ADF 12.2.1.4 deployment smoke test, then BlogAdfRestMethod for ADF Business Components/REST/HR database testing. DanielMerchan/adf-examples offers richer Java 8 ADF scenarios but pins 12.2.1.3 artifacts and needs version alignment. srinathkm/Webcenter is a WebCenter Content RIDC/component sample collection, not an ADF application. Oracle's weblogic-examples is useful reference material but its current samples are not uniformly Java 8-ready.

This was a static audit and suitability review. No third-party application was built, deployed or executed. No source code or server configuration was changed. No real customer environment was assessed. Public sample usernames/passwords are not reproduced here and are not asserted to be active credentials.

## Pinned sources and scanner coverage

| Repository | Commit | Scanner text files | Crypto-pattern findings |
|---|---|---:|---:|
| srinathkm/Webcenter | c3dd18ca67abe1433a1ec318ce5b3fb0aa3ca4e5 | 7 root; 18 expanded archive files | 0; 0 |
| oracle-samples/weblogic-examples | 77a8d1344ff9a9f8b1da23b1506693ebd896b546 | 12 | 0 |
| DanielMerchan/adf-examples | ed5e438707790937ca6c75c95022f3558996da50 | 83 | 0 |
| tompeez/BlogDigitalClock, develop | 1f9c03fc80050df32c25cf8074e48766e244ec90 | 12 | 0 |
| tompeez/BlogAdfRestMethod | 87854f1dea39170a8e55794096b66f6f7cd68903 | 13 | 0 |

Counts are scanner-supported files, NOT all files or a complete security audit. The tool does not semantically analyze ADF descriptors, RIDC configuration or authorization. A zero-match result does not establish TLS/PQ negotiation or platform safety. Dependencies, Oracle runtime JARs, infrastructure and nested archive contents are outside the complete static coverage claim.

Webcenter has 12 top-level .zip files. Three are Base64 text containing ZIPs (AddAnnotate, AddFSP, AddToBasket); they were decoded before extraction. All 12 top-level archives were extracted with path and size checks. Nested ZIPs in MetaSuggest were inventoried but not recursively audited. JavaScript vendor/minified content and binary files are incompletely covered. A superseded archive scan accidentally included previously generated reports; its 21 matches were report contamination, not source findings. Those reports were moved outside the input tree and the final source-only scan returned zero matches. Both superseded and final evidence are retained locally.

## Manual findings and gates

### WCC-01 — Plaintext sample transports (high priority if used with sensitive content)
Reservation.java:35 and PhysicalUpdate.java:34 select idc://. CheckOut.wsdl:88 contains a placeholder HTTP service endpoint. Expanded AddAnnotate/config.file:1, AddFSP/config.file:1, AddToBasket/config.file:1 and Annotation/config.file:1 select IDC_PROTOCOL=idc. These are sample defaults, not proof of production configuration. Establish whether the deployment uses idcs/HTTPS, validate trust/hostname handling, and test actual transport negotiation. TLS alone does not establish PQ protection.

Evidence: https://github.com/srinathkm/Webcenter/blob/c3dd18ca67abe1433a1ec318ce5b3fb0aa3ca4e5/Reservation.java#L35

### WCC-02 — Hard-coded sample identity/password and Intradoc trust boundary
Reservation.java:39 and FolderItemsMove.java:39 contain literal example credentials. Do not carry these into deployment. Oracle documents Intradoc as trusted-client communication without password validation; supplying a password is not proof it is checked. Verify trusted-client restrictions and application-side authorization, and obtain runtime configuration before concluding exposure.

Evidence: https://github.com/srinathkm/Webcenter/blob/c3dd18ca67abe1433a1ec318ce5b3fb0aa3ca4e5/FolderItemsMove.java#L39
Oracle: https://docs.oracle.com/middleware/1221/wcc/webcenter-content-develop/ridc.htm

### WCC-03 — Request/response metadata logging (medium, data-dependent)
AddAnnotation.java:83 and :91 serialize request/response binders to stdout. Similar logging exists in other helpers. Review whether metadata includes sensitive content or identifiers; redact or restrict logs as appropriate. This is an analyst finding, not a PQ rule hit.

### ADF-01 — WebSocket always uses plaintext scheme (high priority for real sessions)
WebSocketConcurrentTaskFlowEdit/public_html/resources/js/TaskFlowWebSocket.js:1 sets ws://; getWSUri at :8–12 uses it regardless of page scheme. This does not provide encrypted transport and can be blocked as mixed content on HTTPS pages. A later remediation should select secure transport for HTTPS and test both browser policy and server TLS configuration; this audit made no change.

Evidence: https://github.com/DanielMerchan/adf-examples/blob/ed5e438707790937ca6c75c95022f3558996da50/WebSocketConcurrentTaskFlowEdit/public_html/resources/js/TaskFlowWebSocket.js#L1

### ADF-02 — User identity derived from path (authorization review required)
TaskFlowWebSocketServer.java:24 and :38–40 receive userId in the endpoint path and construct UserSessionWS from it. No binding to Session.getUserPrincipal() is visible in this method. Container authentication may exist, so this is not a confirmed exploitable authentication bypass. Test authenticated-user binding, cross-user impersonation, task-flow authorization and origin validation in a controlled deployment.

Evidence: https://github.com/DanielMerchan/adf-examples/blob/ed5e438707790937ca6c75c95022f3558996da50/WebSocketConcurrentTaskFlowEdit/src/com/magicpigeon/poc/ws/TaskFlowWebSocketServer.java#L38

### ADF-03 — Version and support boundaries
README says ADF 12.2.1.3+ and Java 1.8+, while pom.xml:30–33 pins the Oracle ADF parent to 12.2.1-3-0. Module POMs pin the same release and Java 1.8. Exact 12.2.1.4 execution is not demonstrated. The README explicitly labels the PrimeFaces/ADF combination unsupported; exclude that module from a supported baseline. Align dependencies using the matching licensed Oracle installation and record JDeveloper migration changes.

### WLS-01 — README compatibility is not a Java 8 build guarantee
samples/basicfaces/build.gradle:15–16 targets Java 17, although the root compatibility table lists WebLogic 12.2.1.4. This app currently contains a JSP rather than substantial Java source; a Java 17 build setting still needs review before adopting it for Java 8. samples/simpleservlet/pom.xml:19 targets Java 17 and depends on Jakarta EE 9.1; exclude it from the Java 8/WebLogic 12.2.1.4 baseline. The PetClinic 12.2.1.4 tutorial fetches an external Spring repository and demonstrates packaging with skipped tests; this review did not download or validate that external application.

Evidence: https://github.com/oracle-samples/weblogic-examples/blob/77a8d1344ff9a9f8b1da23b1506693ebd896b546/samples/basicfaces/build.gradle#L15

## Independently found candidates

1. BlogDigitalClock: https://github.com/tompeez/BlogDigitalClock/tree/develop . BDCViewController/BDCViewController.jpr:22 records 12.2.1.4.0; real ADF task-flow/view-controller artifacts exist. Author states no database dependency. Best low-dependency ADF deployment smoke-test candidate. Not a cryptographic migration benchmark.
2. BlogAdfRestMethod: https://github.com/tompeez/BlogAdfRestMethod . Both .jpr projects record 12.2.1.4.0 at line 22. Author states HR schema required. Good later REST/ADF BC test candidate; requires database configuration and permission checks.
3. Oracle official sample catalog: https://www.oracle.com/tools/downloads/adf1213samples-downloads.html . Summit examples are 12.1.3 and require a matching schema; useful breadth but not an exact-version shortcut.
4. Oracle ADF archive: https://github.com/oracle/adf-samples . Useful additional reference, but contains many older 10g/11g projects; not cloned or audited in this run.

First-hand author/version evidence: https://tompeez.wordpress.com/category/12-2-1-4-0/ . Checked project metadata locally rather than relying only on the blog claim. No third-party sample source is being redistributed in the plugin repository; reuse rights must be checked before copying or modifying examples for publication.

## Next test sequence

1. Keep original sample snapshots immutable; use an isolated working copy for eventual adaptation.
2. Open BlogDigitalClock in JDeveloper 12.2.1.4, resolve matching ADF libraries, build, deploy to a non-production matching domain, and verify task-flow rendering and interaction.
3. Add a separately owned deliberate crypto fixture if testing PQ detection/remediation; UI-only samples do not contain a meaningful RSA-to-PQ migration case.
4. Run ADF login/session/authorization and TLS negative checks, then HR-backed REST tests using BlogAdfRestMethod.
5. Run RIDC read-only connectivity/authorization tests against disposable WCC content before any mutating sample service. These examples can check in/move/update content and must not be executed blindly.
6. Only after an audit baseline and reviewed migration design, run fixes with functional, protocol interoperability and rollback validation.

Missing to execute: licensed matching Oracle libraries/server, target JDK update/vendor and PSU, test-domain access and (for REST) HR schema. No environment was provisioned and no real deployment pass is claimed.
