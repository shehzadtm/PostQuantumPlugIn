# Lessons from the reviewed ADF corpus

Use these examples to recognize architectures, not as universal security verdicts. Exact commits and review coverage are in docs/audits/ADF-CORPUS-030.md in the release repository.

## SummitADF1221

Native roles, bounded flows, page bindings and Business Components plus schema scripts. Customer row selection uses securityContext.userName; entity permission checks in the UI require separate server and record-scope verification.

## FusionOrderDemo_R1PS6

StoreFront checkout bindings reach OrderBean and StoreServiceAMImpl. Reconcile-shopping-cart code uses the authenticated principal. SOA modules add integration boundaries; checkout access alone does not establish order ownership on every path.

## SalesAssist

User profile page bindings reach an application module and schema. Direct user grants occur without declared application roles; do not assume every jazn policy is role based.

## BookStoreApplication

Student and librarian roles, flow grants and backing-bean role redirects are present. Librarian criteria methods need record-scope review beyond navigation checks. No SQL setup found in the reviewed tracked source.

## AdfAuctionWebApp

Create-auction flow binds CreateInsert and Commit to Business Components. A test role grant is demonstrative; production membership and ownership enforcement need separate evidence.

## HR-Portal

Legacy WebCenter Portal layout uses Portal rather than ViewController. Some anonymous grants target framework resources; evaluate each resource and intended audience before reporting excessive access.

## adf-samples-security

Selected AD FToyStoreJSF subtree uses custom sign-in and a JSF phase listener. It predates modern bounded-flow policy layouts. Password comparison is a concrete review finding; build copies can duplicate evidence.

## adf-leilaoweb

Custom LoginBean passes credentials to a DAO and stores user state in session. SQL password equality is present. DAO paths must be reviewed alongside any ADF bindings; native OPSS enforcement must not be assumed.

## adf-spring-security

ADF Essentials on Payara with Spring Security differs from native WebLogic OPSS. CSRF is explicitly disabled in source. Provider-specific authentication, session and CSRF rules apply.

## jdev11g-security

Selected ADFSecurity subtree demonstrates native flow grants and BASIC login. It lacks a full business/database layer; transport and deployed identity mappings remain runtime questions.

Never infer backend authorization from disabled controls, role redirects or a flow grant alone. Keep custom DAO authentication, Spring/Payara and native OPSS paths distinct. All deployment enforcement and target compatibility require runtime evidence.

## Extension ambiguity

EDI schema values can match cipher names: DES enumerations in FOD are not evidence of cipher use. Keep raw matches and document adjudication. JDeveloper .trigger, .package and .package_body files can be PL/SQL with comment-prefixed metadata rather than XML; structural parse failures must be disclosed and routed to SQL review.

## Spring/Payara follow-up (saved 0.4.2 review)

The reviewed LoginServlet constructs an authenticated token and writes SecurityContext after a literal credential comparison. Trace authentication-provider invocation, context persistence and session strategy rather than treating a token object as proof of successful authentication. The configured provider may be bypassed by the custom servlet. CSRF configuration and session handling require state-changing request tests. Dependency version alone does not prove exploit prerequisites or target certification. The pinned audit remains in docs/audits/ADF-SPRING-SECURITY-042.md in the distribution.
