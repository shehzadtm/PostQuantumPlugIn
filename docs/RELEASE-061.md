# Version 0.6.1

CSS Post-Quantum Cryptography & Application Security Auditor expands the tested Java ECC surface and adds a collaboration and repository-history package. Scanner rules are now v7. Technical identifier remains `pqc-migrator@pqc-local`.

The 66-case Java matrix exposed 12 gaps in 0.6.0: eleven SEC/X9.62 binary/older, SM2 and FRP curve names and the generic Java EdEC API. Version 0.6.1 detects those explicit cases. P-256 policy priority and unique target-specific CSS report naming from 0.6.0 are retained. Other curve families do not inherit the P-256 CA deadline.

The matrix separates 63 positive/negative assertions from three documented limitations: constructed aliases, environment-driven configuration and opaque wrappers. It includes JCA and representative Bouncy Castle, Nimbus, JJWT, Auth0, Tink, Conscrypt, PKCS11 and Android source shapes. Third-party fragments are not compiled or runtime-tested. Detection is not exhaustive across libraries, versions or curves.

Runnable Java examples exercise P-256/P-384/P-521 signing and ECDH plus Ed25519/Ed448 and X25519/X448. Twenty functional and negative assertions pass on the tested JDK 17. The classic example compiles with --release 8; this is not evidence of execution on WebLogic/JDK 8. Keys are ephemeral and no production endpoint is used.

The installed plugin now includes `references/tested-repositories.md` and JSON, recording public repository links, activity and limitations. Historical scans remain tied to their original rules. A team invitation and issue templates encourage testing, missing-pattern reports and additional feature contributions.

## Install or update

Extract the full ZIP into your chosen marketplace source folder. For a new marketplace:

```powershell
codex plugin marketplace add "C:\path\to\extracted-marketplace"
codex plugin add pqc-migrator@pqc-local
```

For an existing `pqc-local`, update its existing source folder and run only the second command. Restart Codex and confirm version 0.6.1. Do not edit the installed cache. CLI availability depends on the local installation; use its full executable path if needed.

## Reproduce Java coverage

From the extracted full package, with Node, Python and the appropriate JDK available:

```text
python tests/java-ecc/run_matrix.py --plugin plugins/pqc-migrator --output test-output/java-ecc-new --runtime
```

Use a new output folder each time. Exit 0 means the asserted scanner cases pass; the three documented limitations remain. The scanner's separate validation intentionally returns 1 because the vulnerable/classical test inputs remain unchanged. This is distinct from runtime cryptographic correctness or production security.
