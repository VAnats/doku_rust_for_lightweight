# Prompt template for AI-assisted DOKU Rust integration

Use this template when asking an AI to implement an operation in an existing Rust application.

~~~text
Implement the DOKU operation below in my existing Rust application.

Product:
Payment channel/provider:
Operation:
Environment: Sandbox / Production
Merchant country:
Available credentials (names only, no secret values):
Existing Rust framework and architecture:
Database / order model:
Webhook endpoint:
Expected customer experience:

Requirements:
1. Read AGENTS.md and the exact official DOKU endpoint page.
2. State the exact method, path, host, auth, required headers and request schema before coding.
3. Identify Non-SNAP, SNAP B2B token, SNAP symmetric, SNAP asymmetric, legacy or product-specific auth.
4. Explain each signature component and timestamp format from the source.
5. Implement typed Rust request/response models where schema is confirmed.
6. Serialize once and sign exactly the bytes sent.
7. Preserve exact request target.
8. Verify response signature where documented.
9. Implement status, notification, idempotency and timeout behavior.
10. Provide unit tests and sample request/response fixtures.
11. Mark any unknown/merchant-specific requirement instead of guessing.
12. Cite the official source and identify what has not been Sandbox-tested.
~~~
