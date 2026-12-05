# Multilingual local scanner fixtures

Java, Python, JavaScript, C, C++ and C# each have legacy and control directories. Legacy code intentionally exercises known scanner findings. Controls use a SHA-256 known-answer test; they are not equivalent PQ migrations of the legacy functionality.

Java requires JDK 17+, Python requires Python 3, JavaScript requires Node 18+, C/C++ require a compiler plus OpenSSL development libraries, and C# requires .NET 8 SDK. No credentials or real key files are included. Signature samples generate temporary in-memory keys. MD5 may be unavailable under enforced FIPS policies; record that as an environment constraint.

Scanner tests require only Node and can assess all these languages without executing them. Runtime/compiler results must be reported separately. tests/integration.mjs copies fixtures into test-output before scanning, leaving source fixtures unchanged.
