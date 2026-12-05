# Oracle 12c audit profile

Target supplied by user: WebCenter 12.2.1.4.0, ADF 12.2.1.4.0, WebLogic 12.2.1.4, Oracle JDK 8. Record actual JDK vendor/update, WebLogic PSU, WebCenter product (Portal or Content), ADF libraries and deployed topology before establishing compatibility. User-supplied minimum versions are not proof of certification for every deployment.

Audit only unless remediation is requested. Separate custom application findings from Oracle product/framework internals. Never rewrite Oracle JARs, OPSS credential stores, domain encryption files, SerializedSystemIni.dat, boot.properties, production keys or domain keystores. Do not request passwords, private keys or full credential-store exports.

Inspect custom Java/JCA/JCE calls, third-party dependencies, build files, web.xml, weblogic.xml, weblogic-application.xml, adf-config.xml and jps-config.xml when provided. Treat descriptors as evidence for analyst review: the bundled scanner does not semantically understand ADF, OPSS or WebCenter. Trace application call sites and distinguish signatures, encrypted storage, passwords and non-security checksums.

Map inbound and outbound HTTPS, T3S, JDBC, LDAP, SOAP/REST, OHS/load-balancer termination and WebCenter integrations. A change on one leg does not establish end-to-end PQ protection. Check identity/trust store types and certificate public metadata without collecting private material.

Stay within Java 8 APIs. Built-in JDK 8 provider documentation does not list ML-KEM/ML-DSA; never propose newer built-in APIs as a drop-in fix. Adding a third-party provider does not establish Oracle support or WebLogic JSSE interoperability. Verify those separately. TLS 1.3 availability depends on provider and update; Oracle documents 8u261+ for this WebLogic line. TLS 1.3 itself is not PQ TLS. Do not weaken disabledAlgorithms or replace security providers to silence scanner findings.

Report four distinct gates: (1) static source audit, (2) Java 8 compile/runtime checks, (3) deployment on licensed matching WebCenter/ADF/WebLogic, (4) integration and cryptographic interoperability. Passing gates 1–2 does not establish gates 3–4. Mark missing evidence NOT ASSESSED, not PASS. Record generic scanner runtime hints as advisory if they recommend a JDK outside the certified stack.

Official references (verify for the installed patch level):
- https://docs.oracle.com/en/middleware/fusion-middleware/weblogic-server/12.2.1.4/secmg/standards.html
- https://docs.oracle.com/en/middleware/fusion-middleware/weblogic-server/12.2.1.4/secmg/ssl_version.html
- https://docs.oracle.com/javase/8/docs/technotes/guides/security/SunProviders.html
- https://www.oracle.com/middleware/technologies/fusion-certification.html
