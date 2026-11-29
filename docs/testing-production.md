# Testing a DOKU integration in a real Rust application

This repository itself is not a running application and has no Cargo build/test target by design.

For the target Rust application:
1. Add unit tests for canonical strings and hash/digest values.
2. Add fixed test vectors from public DOKU examples where available.
3. Test both valid and invalid signatures.
4. Test response-signature verification with raw response bytes.
5. Add notification fixtures for each selected channel.
6. Test duplicate and out-of-order callbacks.
7. Test malformed JSON, DOKU application errors, HTTP errors and timeouts.
8. Run opt-in Sandbox contract tests for every merchant-enabled channel.
9. Reconcile payment, refund, payout and settlement states.
10. Record exact source pages and test evidence.

Do not include live Production transactions in default CI. See [production safety](ai/production-safety.md), [source update process](ai/source-update-playbook.md) and [coverage](coverage.md).
