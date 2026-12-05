# WebCenter / ADF first-step audit

## Target declared by user
WebCenter and ADF 12.2.1.4.0; WebLogic 12.2.1.4; Oracle JDK 8. Exact JDK update/vendor build, PSU, WebCenter component and topology are not yet evidenced.

## Actual customer application
**NOT ASSESSED.** No application source, deployment package or Oracle test domain was found in the project folder. No actual customer vulnerabilities or deployment passes are asserted. Only synthetic fixtures and plugin behavior can be tested at this stage.

## Inputs needed
- Local application source folder or authorized repository, including build/dependency manifests and tests.
- Exact java -version output from the server, WebLogic patch level and WebCenter product/component.
- Sanitized deployment descriptors and TLS topology/configuration. Exclude passwords, private keys, wallets and credential-store exports.
- Non-production environment location, access method and permitted deployment scope for actual WebCenter/ADF testing.

## Test gates
1. Static: triage custom crypto calls, dependencies, descriptors and transport boundaries; record source locations and false positives.
2. Java 8: compile and execute custom code on the target vendor/update where available; baseline and negative tests.
3. ADF/WebCenter deployment: build with matching licensed libraries, deploy to an isolated domain, verify startup and classloading; no domain-wide provider replacement.
4. Functional: ADF login, navigation, bindings and CRUD; WebCenter product-specific content/search/workflow/portal features; outbound integrations; certificate trust and hostname validation; unauthorized/tampered requests rejected.
5. Operational: compare logs and performance with baseline, confirm no secret leakage, demonstrate rollback and preserve evidence.

Gates 3–5 require the actual application and Oracle environment. Generic Java fixtures, an OpenJDK container or a clean scanner result cannot substitute for them. This first step authorizes audit/testing, not production crypto changes.
