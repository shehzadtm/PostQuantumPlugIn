# Oracle-target audit fixtures

Synthetic Java 8-compatible custom application helpers only. No Oracle binaries, ADF APIs, WebCenter services or running WebLogic domain are included. These samples do not establish ADF/WebCenter deployment compatibility.

Legacy: RSA signing plus intentional MD5. Control: SHA-256 known-answer check, not a functional PQ replacement for the legacy signature use case. No private keys are saved.

Run node tests/oracle-audit.mjs for static checks. CI also compiles and runs both helpers inside a Java 8 Temurin container. That confirms Java 8 language/runtime compatibility, not Oracle JDK vendor certification.
