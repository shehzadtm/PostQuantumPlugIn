# ADF Repository Cryptography and Security Review

## 1 Document control

| Item | Details |
| --- | --- |
| Report date | 5 December 2026 Asia/Dubai |
| Plugin | Oracle ADF Post-Quantum Cryptography & Security Auditor 0.4.0 |
| Assessment | Source review; runtime validation is separate |
| Review status | Prepared for stakeholder review; not vendor certification |

## 2 Executive overview

This review records 3 findings or verification gaps. Cryptography and post-quantum readiness come first, followed by security and other practices. Severity describes assessed impact; evidence status describes what has been established. Proposed corrections have not been applied unless explicitly marked otherwise.

| Critical | Serious | Medium | Low |
| --- | --- | --- | --- |
| 0 | 2 | 1 | 0 |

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
| ADF-C01 Custom password storage and comparison | Cryptography / PQC | Serious | Replace direct password equality with a vetted password-verification service: look up the account by login, retrieve a salted KDF representation and verify through a maintained password-KDF implementation. Update registration and password change together; migrate through verified login or reset, never by guessing existing formats. |
| ADF-C02 Legacy Toy Store password predicate | Cryptography / PQC | Serious | For reuse, delegate authentication to the supported identity provider or implement a vetted salted password-KDF verification service. Remove the password-equality query and migrate existing account representations safely. |
| ADF-S01 Disabled Spring CSRF control | Security | Medium | Configure anti-forgery protection compatible with the actual JSF/ADF request lifecycle, including partial submissions. Prefer narrow documented exceptions for verified stateless endpoints rather than blanket CSRF disablement. |

## 5 Detailed finding records

### ADF-C01 Custom password storage and comparison

| Item | Details |
| --- | --- |
| Category | cryptography-pqc |
| Severity | Serious |
| Severity justification | Credential-protection design issue for real accounts; actual database storage, exposure and deployment remain unverified. |
| Evidence status | confirmed in source |
| Correction status | proposed |
| Affected role | prospective/authenticating user |
| Resource | Custom password storage and comparison |
| Operation | register update and sign in |
| Entry point | LoginBean.logar passes login and senha to UsuarioDao.buscaPor. |
| Server-side check | The inspected DAO compares the supplied password directly in a bound SQL predicate. No password KDF appears in this path. |
| Data access | adiciona and atualiza bind usuario.getSenha into SENHA; buscaPor binds the submitted senha for equality. Database-side transformation or trigger behavior is not established. |
| Impact and limitations | Conventional password-protection weakness in the reviewed application path, not a PQ algorithm occurrence. Runtime database behavior and deployed exposure remain unverified. |
| Proposed correction | Replace direct password equality with a vetted password-verification service: look up the account by login, retrieve a salted KDF representation and verify through a maintained password-KDF implementation. Update registration and password change together; migrate through verified login or reset, never by guessing existing formats. |
| Best-practice justification | Parameter binding helps SQL injection resistance but does not supply password hashing. The correction addresses computationally expensive password storage rather than replacing passwords with a PQ signature. |
| Validation and acceptance | Test correct and incorrect passwords, per-account salts, no raw password persistence/logging, migration/reset, lockout/rate limits and existing account compatibility. Verify actual schema and triggers before migration. |
| Rollback | Version the schema and application together. Do not roll back to raw password storage; use a controlled reset/recovery path. |
| Repository | https://github.com/rponte/adf-leilaoweb |
| Source revision | ced189dd94bb14058763d347658677d905807be5 |
| Evidence 1 | [ViewController/src/br/com/triadworks/leilaoweb/view/LoginBean.java line 22](https://github.com/rponte/adf-leilaoweb/blob/ced189dd94bb14058763d347658677d905807be5/ViewController/src/br/com/triadworks/leilaoweb/view/LoginBean.java#L22) |
| Evidence 2 | [Model/src/br/com/triadworks/leilaoweb/dao/UsuarioDao.java line 33](https://github.com/rponte/adf-leilaoweb/blob/ced189dd94bb14058763d347658677d905807be5/Model/src/br/com/triadworks/leilaoweb/dao/UsuarioDao.java#L33) |
| Evidence 3 | [Model/src/br/com/triadworks/leilaoweb/dao/UsuarioDao.java line 121](https://github.com/rponte/adf-leilaoweb/blob/ced189dd94bb14058763d347658677d905807be5/Model/src/br/com/triadworks/leilaoweb/dao/UsuarioDao.java#L121) |
| Reference 1 | [ASVS 5.0.0 V11.4.2](https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/docs_en/OWASP_Application_Security_Verification_Standard_5.0.0_en.json) |


### ADF-C02 Legacy Toy Store password predicate

| Item | Details |
| --- | --- |
| Category | cryptography-pqc |
| Severity | Serious |
| Severity justification | Legacy direct password-comparison path is unsuitable for sensitive-account reuse; actual database transformations and deployment are unverified. |
| Evidence status | confirmed in source |
| Correction status | proposed |
| Affected role | customer |
| Resource | Legacy Toy Store password predicate |
| Operation | sign in |
| Entry point | ToyStoreServiceImpl.validSignon delegates to AccountsImpl.findAccountByUsernamePassword. |
| Server-side check | AccountsImpl builds username/password equality using bound values. The inspected call path does not derive a password KDF. |
| Data access | Accounts view applies setWhereClause and setWhereClauseParam then executeQuery. Database transformations and complete deployment controls are unverified. |
| Impact and limitations | Historical custom authentication should not be copied as a modern password-storage design. This is a source fact about direct comparison, not a claim that live accounts were compromised. |
| Proposed correction | For reuse, delegate authentication to the supported identity provider or implement a vetted salted password-KDF verification service. Remove the password-equality query and migrate existing account representations safely. |
| Best-practice justification | A bind variable is not a substitute for a password hashing function; a page login listener is not proof of secure credential storage. |
| Validation and acceptance | Test valid/invalid credentials, reset and migration paths, protected pages and direct service access. Verify database storage behavior and session invalidation. |
| Rollback | Keep the old environment isolated; do not restore weak storage as an automatic production fallback. |
| Repository | https://github.com/oracle/adf-samples |
| Source revision | acb2fe10ad971a1fa602818c8def1bb73406476c |
| Evidence 1 | [src/ADFToyStoreJSF/ToyStoreModel/src/toystore/model/services/ToyStoreServiceImpl.java line 116](https://github.com/oracle/adf-samples/blob/acb2fe10ad971a1fa602818c8def1bb73406476c/src/ADFToyStoreJSF/ToyStoreModel/src/toystore/model/services/ToyStoreServiceImpl.java#L116) |
| Evidence 2 | [src/ADFToyStoreJSF/ToyStoreModel/src/toystore/model/dataaccess/AccountsImpl.java line 50](https://github.com/oracle/adf-samples/blob/acb2fe10ad971a1fa602818c8def1bb73406476c/src/ADFToyStoreJSF/ToyStoreModel/src/toystore/model/dataaccess/AccountsImpl.java#L50) |
| Evidence 3 | [src/ADFToyStoreJSF/ToyStoreViewController/src/toystore/controller/adf/LoginRequiredPagePhaseListener.java line 17](https://github.com/oracle/adf-samples/blob/acb2fe10ad971a1fa602818c8def1bb73406476c/src/ADFToyStoreJSF/ToyStoreViewController/src/toystore/controller/adf/LoginRequiredPagePhaseListener.java#L17) |
| Reference 1 | [ASVS 5.0.0 V11.4.2](https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/docs_en/OWASP_Application_Security_Verification_Standard_5.0.0_en.json) |
| Reference 2 | [12.2.1.4 Authentication Basics](https://docs.oracle.com/en/middleware/fusion-middleware/platform-security/12.2.1.4/jisec/stores.html) |


### ADF-S01 Disabled Spring CSRF control

| Item | Details |
| --- | --- |
| Category | security |
| Severity | Medium |
| Severity justification | CSRF protection is explicitly disabled, but an exploitable request path and other compensating defenses are not established. |
| Evidence status | confirmed in source |
| Correction status | proposed |
| Affected role | authenticated browser user |
| Resource | Disabled Spring CSRF control |
| Operation | state changing browser requests |
| Entry point | Spring HttpSecurity config uses form login and anyRequest().authenticated(). |
| Server-side check | http.csrf().disable() explicitly disables this Spring control. Other ADF, proxy or token defenses are not established by the reviewed path. |
| Data access | The full set of reachable mutating AM/DB operations and alternative anti-forgery checks requires runtime review. |
| Impact and limitations | Disabled control is confirmed; an exploitable cross-site request is not demonstrated. ADF Essentials on Payara must not be treated as native WebLogic OPSS behavior. |
| Proposed correction | Configure anti-forgery protection compatible with the actual JSF/ADF request lifecycle, including partial submissions. Prefer narrow documented exceptions for verified stateless endpoints rather than blanket CSRF disablement. |
| Best-practice justification | Authentication alone does not prove that a browser request originated from the intended application. |
| Validation and acceptance | Test valid full and partial submissions, rejected missing/invalid tokens, cross-origin form attempts, logout and login flows on the intended Payara/ADF Essentials stack. |
| Rollback | Revert only the tested deployment artifact; retain compensating controls and do not silently reinstate global disablement. |
| Repository | https://github.com/florinmarcus/adf-spring-security |
| Source revision | 7718fd8f0362f36a240a69167e30b6cd14378bd3 |
| Evidence 1 | [ViewController/src/com/redsam/adfsecurity/SpringSecurityConfig.java line 31](https://github.com/florinmarcus/adf-spring-security/blob/7718fd8f0362f36a240a69167e30b6cd14378bd3/ViewController/src/com/redsam/adfsecurity/SpringSecurityConfig.java#L31) |
| Evidence 2 | [ViewController/src/com/redsam/adfsecurity/SpringSecurityConfig.java line 41](https://github.com/florinmarcus/adf-spring-security/blob/7718fd8f0362f36a240a69167e30b6cd14378bd3/ViewController/src/com/redsam/adfsecurity/SpringSecurityConfig.java#L41) |
| Reference 1 | [ASVS 5.0.0 V3.5.1](https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/docs_en/OWASP_Application_Security_Verification_Standard_5.0.0_en.json) |


## 6 Complete supporting assessment context

The following context is retained in full. Historical versions and findings are labelled in the source assessment and are not additional findings in the current count.

# ADF Corpus Cryptography and Security Review

Date: 5 December 2026 Asia/Dubai. Plugin 0.3.0; scanner rules 4.

## Conclusion and scope

Ten public repositories were examined through source inventory, crypto-pattern scans, structural XML collection and selected sensitive-path review. Three manual findings are documented below. These are focused source reviews, not exhaustive application security assessments or successful Oracle deployments. Cryptography and PQ readiness take priority, followed by authentication and authorization, then other practices.

The sparse source checkouts exclude some binaries and assets. The Oracle samples review is limited to src/ADFToyStoreJSF; the JDeveloper examples review is limited to ADFSecurity. Repository code was not executed. Record counts may include generated/build copies and are not unique business operations. External DTDs are not loaded; defaults and deployed policy remain unverified. Wallet artifacts in tracked inventories require separate authorized inspection; presence does not prove a private-key exposure.

## Repository coverage

### SummitADF1221

[Pinned source revision ea869591302ec08f6bb346dc724ab007aef11905](https://github.com/gitgirish2/SummitADF1221/tree/ea869591302ec08f6bb346dc724ab007aef11905)

Crypto scan: 1137 files; 0 matches. Structural evidence: 1122 records, 37 permissions, 3 application roles; 0 parse or coverage issues.

Native roles, bounded flows, page bindings and Business Components plus schema scripts. Customer row selection uses securityContext.userName; entity permission checks in the UI require separate server and record-scope verification.

- [Example Entity at line 13](https://github.com/gitgirish2/SummitADF1221/blob/ea869591302ec08f6bb346dc724ab007aef11905/SummitADF_Core1221/Model/src/oracle/summit/model/entities/CountryEO.xml#L13)
- [Example Entity at line 13](https://github.com/gitgirish2/SummitADF1221/blob/ea869591302ec08f6bb346dc724ab007aef11905/SummitADF_Core1221/Model/src/oracle/summit/model/entities/CreditRatingEO.xml#L13)

### FusionOrderDemo_R1PS6

[Pinned source revision 1d71a85ab085213ea557723322b8cdb852987826](https://github.com/vjaeng/FusionOrderDemo_R1PS6/tree/1d71a85ab085213ea557723322b8cdb852987826)

Crypto scan: 1577 files; 2 matches. Structural evidence: 1243 records, 111 permissions, 5 application roles; 21 parse or coverage issues.

StoreFront checkout bindings reach OrderBean and StoreServiceAMImpl. Reconcile-shopping-cart code uses the authenticated principal. SOA modules add integration boundaries; checkout access alone does not establish order ownership on every path.

- [Example action at line 3](https://github.com/vjaeng/FusionOrderDemo_R1PS6/blob/1d71a85ab085213ea557723322b8cdb852987826/CompositeServices/B2BX12OrderGateway/sensorAction.xml#L3)
- [Example action at line 16](https://github.com/vjaeng/FusionOrderDemo_R1PS6/blob/1d71a85ab085213ea557723322b8cdb852987826/CompositeServices/bin/soa-seed/apps/FusionOrderDemoShared/policy/fault-policies.xml#L16)

### SalesAssist

[Pinned source revision 0b7e31788dd2964a9ceeb5100665cc8fe21b67aa](https://github.com/HyzamAli/Sales-Force-Automation---Oracle-ADF/tree/0b7e31788dd2964a9ceeb5100665cc8fe21b67aa)

Crypto scan: 222 files; 0 matches. Structural evidence: 541 records, 28 permissions, 0 application roles; 0 parse or coverage issues.

User profile page bindings reach an application module and schema. Direct user grants occur without declared application roles; do not assume every jazn policy is role based.

- [Example servlet-class at line 7](https://github.com/HyzamAli/Sales-Force-Automation---Oracle-ADF/blob/0b7e31788dd2964a9ceeb5100665cc8fe21b67aa/Model/public_html/WEB-INF/web.xml#L7)
- [Example servlet-class at line 12](https://github.com/HyzamAli/Sales-Force-Automation---Oracle-ADF/blob/0b7e31788dd2964a9ceeb5100665cc8fe21b67aa/Model/public_html/WEB-INF/web.xml#L12)

### BookStoreApplication

[Pinned source revision 2b7b8348c067e5ddb19ff55c515603c59d6fc9cb](https://github.com/Infinitetrance/BookStoreApplication/tree/2b7b8348c067e5ddb19ff55c515603c59d6fc9cb)

Crypto scan: 153 files; 0 matches. Structural evidence: 312 records, 26 permissions, 4 application roles; 0 parse or coverage issues.

Student and librarian roles, flow grants and backing-bean role redirects are present. Librarian criteria methods need record-scope review beyond navigation checks. No SQL setup found in the reviewed tracked source.

- [Example Entity at line 13](https://github.com/Infinitetrance/BookStoreApplication/blob/2b7b8348c067e5ddb19ff55c515603c59d6fc9cb/Model/src/bookStore/model/entity/BookCategoriesEO.xml#L13)
- [Example Entity at line 13](https://github.com/Infinitetrance/BookStoreApplication/blob/2b7b8348c067e5ddb19ff55c515603c59d6fc9cb/Model/src/bookStore/model/entity/BooksEO.xml#L13)

### AdfAuctionWebApp

[Pinned source revision 98882590eb230819f9ef748171488727834cf580](https://github.com/Nisarg7112/AdfAuctionWebApp/tree/98882590eb230819f9ef748171488727834cf580)

Crypto scan: 187 files; 0 matches. Structural evidence: 385 records, 19 permissions, 1 application roles; 0 parse or coverage issues.

Create-auction flow binds CreateInsert and Commit to Business Components. A test role grant is demonstrative; production membership and ownership enforcement need separate evidence.

- [Example AppModule at line 9](https://github.com/Nisarg7112/AdfAuctionWebApp/blob/98882590eb230819f9ef748171488727834cf580/Model/classes/model/AppModule.xml#L9)
- [Example ViewUsage at line 12](https://github.com/Nisarg7112/AdfAuctionWebApp/blob/98882590eb230819f9ef748171488727834cf580/Model/classes/model/AppModule.xml#L12)

### HR-Portal

[Pinned source revision 9b4b295aa6800b2df8a8bd0ddd2cd4fb7bdd994e](https://github.com/rajeshduggal/HR-Portal/tree/9b4b295aa6800b2df8a8bd0ddd2cd4fb7bdd994e)

Crypto scan: 78 files; 0 matches. Structural evidence: 132 records, 113 permissions, 3 application roles; 0 parse or coverage issues.

Legacy WebCenter Portal layout uses Portal rather than ViewController. Some anonymous grants target framework resources; evaluate each resource and intended audience before reporting excessive access.

- [Example AppModule at line 9](https://github.com/rajeshduggal/HR-Portal/blob/9b4b295aa6800b2df8a8bd0ddd2cd4fb7bdd994e/Model/src/devguide/model/AppModule.xml#L9)
- [Example ViewUsage at line 15](https://github.com/rajeshduggal/HR-Portal/blob/9b4b295aa6800b2df8a8bd0ddd2cd4fb7bdd994e/Model/src/devguide/model/AppModule.xml#L15)

### adf-samples-security

[Pinned source revision acb2fe10ad971a1fa602818c8def1bb73406476c](https://github.com/oracle/adf-samples/tree/acb2fe10ad971a1fa602818c8def1bb73406476c)

Crypto scan: 226 files; 0 matches. Structural evidence: 257 records, 0 permissions, 0 application roles; 0 parse or coverage issues.

Selected AD FToyStoreJSF subtree uses custom sign-in and a JSF phase listener. It predates modern bounded-flow policy layouts. Password comparison is a concrete review finding; build copies can duplicate evidence.

- [Example ViewObject at line 12](https://github.com/oracle/adf-samples/blob/acb2fe10ad971a1fa602818c8def1bb73406476c/src/ADFToyStoreJSF/FwkExtensions/build/toystore/fwk/rules/dataaccess/StatesForCountry.xml#L12)
- [Example SQLQuery at line 13](https://github.com/oracle/adf-samples/blob/acb2fe10ad971a1fa602818c8def1bb73406476c/src/ADFToyStoreJSF/FwkExtensions/build/toystore/fwk/rules/dataaccess/StatesForCountry.xml#L13)

### adf-leilaoweb

[Pinned source revision ced189dd94bb14058763d347658677d905807be5](https://github.com/rponte/adf-leilaoweb/tree/ced189dd94bb14058763d347658677d905807be5)

Crypto scan: 65 files; 0 matches. Structural evidence: 82 records, 0 permissions, 0 application roles; 0 parse or coverage issues.

Custom LoginBean passes credentials to a DAO and stores user state in session. SQL password equality is present. DAO paths must be reviewed alongside any ADF bindings; native OPSS enforcement must not be assumed.

- [Example jdbc-operation at line 30](https://github.com/rponte/adf-leilaoweb/blob/ced189dd94bb14058763d347658677d905807be5/Model/src/br/com/triadworks/leilaoweb/dao/UsuarioDao.java#L30)
- [Example jdbc-operation at line 52](https://github.com/rponte/adf-leilaoweb/blob/ced189dd94bb14058763d347658677d905807be5/Model/src/br/com/triadworks/leilaoweb/dao/UsuarioDao.java#L52)

### adf-spring-security

[Pinned source revision 7718fd8f0362f36a240a69167e30b6cd14378bd3](https://github.com/florinmarcus/adf-spring-security/tree/7718fd8f0362f36a240a69167e30b6cd14378bd3)

Crypto scan: 31 files; 0 matches. Structural evidence: 37 records, 0 permissions, 0 application roles; 0 parse or coverage issues.

ADF Essentials on Payara with Spring Security differs from native WebLogic OPSS. CSRF is explicitly disabled in source. Provider-specific authentication, session and CSRF rules apply.

- [Example AppModule at line 10](https://github.com/florinmarcus/adf-spring-security/blob/7718fd8f0362f36a240a69167e30b6cd14378bd3/Model/src/model/AppModule.xml#L10)
- [Example ViewUsage at line 16](https://github.com/florinmarcus/adf-spring-security/blob/7718fd8f0362f36a240a69167e30b6cd14378bd3/Model/src/model/AppModule.xml#L16)

### jdev11g-security

[Pinned source revision 2aecd51c9595b47ea24cb74712146dd83fcc75ce](https://github.com/biemond/jdev11g_examples/tree/2aecd51c9595b47ea24cb74712146dd83fcc75ce)

Crypto scan: 21 files; 0 matches. Structural evidence: 54 records, 11 permissions, 2 application roles; 0 parse or coverage issues.

Selected ADFSecurity subtree demonstrates native flow grants and BASIC login. It lacks a full business/database layer; transport and deployed identity mappings remain runtime questions.

- [Example pageMap at line 10](https://github.com/biemond/jdev11g_examples/blob/2aecd51c9595b47ea24cb74712146dd83fcc75ce/ADFSecurity/ViewController/adfmsrc/nl/amis/adf/security/view/DataBindings.cpx#L10)
- [Example page at line 12](https://github.com/biemond/jdev11g_examples/blob/2aecd51c9595b47ea24cb74712146dd83fcc75ce/ADFSecurity/ViewController/adfmsrc/nl/amis/adf/security/view/DataBindings.cpx#L12)

## Findings and correction plans

### ADF-C01 Custom password storage and comparison

Category: cryptography-pqc. Evidence status: confirmed in source. Fix status: proposed.

Role: prospective/authenticating user. Operation: register update and sign in.

Entry point: LoginBean.logar passes login and senha to UsuarioDao.buscaPor.

Server check: The inspected DAO compares the supplied password directly in a bound SQL predicate. No password KDF appears in this path.

Data access: adiciona and atualiza bind usuario.getSenha into SENHA; buscaPor binds the submitted senha for equality. Database-side transformation or trigger behavior is not established.

Impact and limits: Conventional password-protection weakness in the reviewed application path, not a PQ algorithm occurrence. Runtime database behavior and deployed exposure remain unverified.

Proposed correction: Replace direct password equality with a vetted password-verification service: look up the account by login, retrieve a salted KDF representation and verify through a maintained password-KDF implementation. Update registration and password change together; migrate through verified login or reset, never by guessing existing formats.

Justification: Parameter binding helps SQL injection resistance but does not supply password hashing. The correction addresses computationally expensive password storage rather than replacing passwords with a PQ signature.

Validation: Test correct and incorrect passwords, per-account salts, no raw password persistence/logging, migration/reset, lockout/rate limits and existing account compatibility. Verify actual schema and triggers before migration.

Rollback: Version the schema and application together. Do not roll back to raw password storage; use a controlled reset/recovery path.

Evidence:

- [ViewController/src/br/com/triadworks/leilaoweb/view/LoginBean.java line 22](https://github.com/rponte/adf-leilaoweb/blob/ced189dd94bb14058763d347658677d905807be5/ViewController/src/br/com/triadworks/leilaoweb/view/LoginBean.java#L22)
- [Model/src/br/com/triadworks/leilaoweb/dao/UsuarioDao.java line 33](https://github.com/rponte/adf-leilaoweb/blob/ced189dd94bb14058763d347658677d905807be5/Model/src/br/com/triadworks/leilaoweb/dao/UsuarioDao.java#L33)
- [Model/src/br/com/triadworks/leilaoweb/dao/UsuarioDao.java line 121](https://github.com/rponte/adf-leilaoweb/blob/ced189dd94bb14058763d347658677d905807be5/Model/src/br/com/triadworks/leilaoweb/dao/UsuarioDao.java#L121)

Requirements:

- [ASVS 5.0.0 V11.4.2](https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/docs_en/OWASP_Application_Security_Verification_Standard_5.0.0_en.json)

### ADF-C02 Legacy Toy Store password predicate

Category: cryptography-pqc. Evidence status: confirmed in source. Fix status: proposed.

Role: customer. Operation: sign in.

Entry point: ToyStoreServiceImpl.validSignon delegates to AccountsImpl.findAccountByUsernamePassword.

Server check: AccountsImpl builds username/password equality using bound values. The inspected call path does not derive a password KDF.

Data access: Accounts view applies setWhereClause and setWhereClauseParam then executeQuery. Database transformations and complete deployment controls are unverified.

Impact and limits: Historical custom authentication should not be copied as a modern password-storage design. This is a source fact about direct comparison, not a claim that live accounts were compromised.

Proposed correction: For reuse, delegate authentication to the supported identity provider or implement a vetted salted password-KDF verification service. Remove the password-equality query and migrate existing account representations safely.

Justification: A bind variable is not a substitute for a password hashing function; a page login listener is not proof of secure credential storage.

Validation: Test valid/invalid credentials, reset and migration paths, protected pages and direct service access. Verify database storage behavior and session invalidation.

Rollback: Keep the old environment isolated; do not restore weak storage as an automatic production fallback.

Evidence:

- [src/ADFToyStoreJSF/ToyStoreModel/src/toystore/model/services/ToyStoreServiceImpl.java line 116](https://github.com/oracle/adf-samples/blob/acb2fe10ad971a1fa602818c8def1bb73406476c/src/ADFToyStoreJSF/ToyStoreModel/src/toystore/model/services/ToyStoreServiceImpl.java#L116)
- [src/ADFToyStoreJSF/ToyStoreModel/src/toystore/model/dataaccess/AccountsImpl.java line 50](https://github.com/oracle/adf-samples/blob/acb2fe10ad971a1fa602818c8def1bb73406476c/src/ADFToyStoreJSF/ToyStoreModel/src/toystore/model/dataaccess/AccountsImpl.java#L50)
- [src/ADFToyStoreJSF/ToyStoreViewController/src/toystore/controller/adf/LoginRequiredPagePhaseListener.java line 17](https://github.com/oracle/adf-samples/blob/acb2fe10ad971a1fa602818c8def1bb73406476c/src/ADFToyStoreJSF/ToyStoreViewController/src/toystore/controller/adf/LoginRequiredPagePhaseListener.java#L17)

Requirements:

- [ASVS 5.0.0 V11.4.2](https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/docs_en/OWASP_Application_Security_Verification_Standard_5.0.0_en.json)
- [12.2.1.4 Authentication Basics](https://docs.oracle.com/en/middleware/fusion-middleware/platform-security/12.2.1.4/jisec/stores.html)

### ADF-S01 Disabled Spring CSRF control

Category: security. Evidence status: confirmed in source. Fix status: proposed.

Role: authenticated browser user. Operation: state changing browser requests.

Entry point: Spring HttpSecurity config uses form login and anyRequest().authenticated().

Server check: http.csrf().disable() explicitly disables this Spring control. Other ADF, proxy or token defenses are not established by the reviewed path.

Data access: The full set of reachable mutating AM/DB operations and alternative anti-forgery checks requires runtime review.

Impact and limits: Disabled control is confirmed; an exploitable cross-site request is not demonstrated. ADF Essentials on Payara must not be treated as native WebLogic OPSS behavior.

Proposed correction: Configure anti-forgery protection compatible with the actual JSF/ADF request lifecycle, including partial submissions. Prefer narrow documented exceptions for verified stateless endpoints rather than blanket CSRF disablement.

Justification: Authentication alone does not prove that a browser request originated from the intended application.

Validation: Test valid full and partial submissions, rejected missing/invalid tokens, cross-origin form attempts, logout and login flows on the intended Payara/ADF Essentials stack.

Rollback: Revert only the tested deployment artifact; retain compensating controls and do not silently reinstate global disablement.

Evidence:

- [ViewController/src/com/redsam/adfsecurity/SpringSecurityConfig.java line 31](https://github.com/florinmarcus/adf-spring-security/blob/7718fd8f0362f36a240a69167e30b6cd14378bd3/ViewController/src/com/redsam/adfsecurity/SpringSecurityConfig.java#L31)
- [ViewController/src/com/redsam/adfsecurity/SpringSecurityConfig.java line 41](https://github.com/florinmarcus/adf-spring-security/blob/7718fd8f0362f36a240a69167e30b6cd14378bd3/ViewController/src/com/redsam/adfsecurity/SpringSecurityConfig.java#L41)

Requirements:

- [ASVS 5.0.0 V3.5.1](https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/docs_en/OWASP_Application_Security_Verification_Standard_5.0.0_en.json)

## Cryptographic readiness and remaining validation

Zero pattern matches do not establish quantum safety. Inventory browser-to-edge and edge-to-WebLogic TLS, outgoing JDBC and service connections, certificate signature and key algorithms, OPSS credential stores, wallets, signing, backups and data lifetime. The source does not establish all of these deployment properties. A conventional password or CSRF finding is not a PQ algorithm finding.

For WebLogic and ADF 12.2.1.4 with JDK 8, capture exact JDK vendor/update, PSU, provider, peer capabilities and Oracle certification before selecting PQ or hybrid changes. No automatic provider replacement or application-only TLS compatibility claim is made. Test login/logout, direct URL access, role separation, same-role cross-record requests, tampered JSF requests, SQL binds and datasource privileges on the matching licensed runtime.

All corrections in this report are proposed. No third-party application was patched or deployed. Validate each correction with the listed negative and functional tests, preserving a tested rollback artifact.

## Plugin improvements and limits

The original scanner and regression suite are retained. Rules version 4 expands text coverage by 18 ADF, SOA and database extensions. The new ADF skill adds layered review guidance, a versioned reference registry, XML evidence collection and a reviewed-finding contract requiring a pinned source revision, real file/line evidence, correction rationale, validation and rollback. The collector is not a Java call-graph analyzer, dependency vulnerability engine or automatic authorization proof.

The existing scanner size, minified-line and binary exclusions still apply. The new extensions enable lexical detection, not semantic understanding of every format. Separate archive and runtime assessment remains necessary.

References and target-version caveats are distributed with the plugin in skills/pqc-adf-security/references/sources.md. Each finding above cites its specific requirement.

## Scanner match adjudication and structural limitations

The two Fusion Order Demo matches are retained in raw scanner evidence. Both match the literal DES in EDI X12 schema enumerations, not a demonstrated cipher call. They are classified as non-cryptographic lexical matches after source inspection; no waiver or baseline erasure was used. No application code correction is justified by these matches alone. Reassess if a runtime consumer uses these values to select cryptography.

- [850.xsd line 6210](https://github.com/vjaeng/FusionOrderDemo_R1PS6/blob/1d71a85ab085213ea557723322b8cdb852987826/CompositeServices/B2BX12OrderGateway/xsd/EDI_X12/4010/850/850_Def/850.xsd#L6210)
- [855.xsd line 6003](https://github.com/vjaeng/FusionOrderDemo_R1PS6/blob/1d71a85ab085213ea557723322b8cdb852987826/CompositeServices/B2BX12OrderGateway/xsd/EDI_X12/4010/855/855_Def/855.xsd#L6003)

The 21 structural coverage issues in Fusion Order Demo are SQL trigger and package files containing comment-prefixed XML metadata and PL/SQL. The XML collector cannot structurally analyze these files. The lexical crypto scanner still scans the supported extensions. Manual SQL and PL/SQL review is required; a parse issue is neither an application defect nor a clean security result.
