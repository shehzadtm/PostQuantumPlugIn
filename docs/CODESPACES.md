# Run all tests in Codespaces

1. Select the uploaded plugin branch in GitHub. Create a Codespace from that branch (Code > Codespaces > Create).
2. If using an existing Codespace, first preserve uncommitted work, fetch and switch to the plugin branch, then choose Dev Containers: Rebuild Container. Do not discard existing work.
3. The included container supplies Node, Python, JDK 17, GCC/G++, OpenSSL development libraries and .NET 8 SDK.
4. In its terminal run: node tests/run-all.mjs
5. Read test-output/test-summary.json, integration-results.json and individual logs. Missing tools count as a failed acceptance gate, never a pass.
6. Test plugin installation separately in Codex using README.md. VS Code source execution does not prove Codex plugin loading.

No test commits or pushes. No sample writes private keys or calls external services. Initial container setup downloads public runtime packages; .NET fixtures have no external NuGet dependencies. The container is for testing, not production deployment.
