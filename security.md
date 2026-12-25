# Evergreen for Confluence — Security

**Evergreen for Confluence** is a 100% native Atlassian Forge app for Confluence Cloud and Jira Cloud. This page describes our security practices and how to report a vulnerability.

## Reporting a security issue

Email **support@evergreendocs.dev** with:
- the affected component (Confluence app, Jira app, VCS webhook, Rovo agent, or AI features),
- steps to reproduce and impact,
- your contact details for follow-up.

Please do **not** include page content, credentials, webhook secrets or personal data in your report. We aim to acknowledge reports within **2 business days** and will keep you updated on remediation. We support coordinated disclosure.

## Architecture and data protection

- **Forge-only, no external servers:** the app runs entirely on Atlassian Forge (UI Kit, Forge SQL, Forge functions, static webtrigger, optional `@forge/llm`). There are no Connect modules, external backend services or third-party analytics.
- **No external egress:** network calls go only to the customer's Atlassian site and, when a Pro administrator enables AI, to Atlassian's `@forge/llm` service.
- **Least-privilege scopes:** read/write scopes are limited to the endpoints used; no delete scopes are requested. Details are in the Marketplace listing's Privacy & Security tab.
- **Data location:** app state is stored in the installation's Forge SQL database and hidden Confluence content properties. Page bodies of customer content are never modified; the Pro weekly digest creates/updates the app's own "Evergreen Weekly Digest" page.
- **Webhook security (Pro):** HMAC-SHA256 or token verification, 300-second timestamp window and commit-SHA idempotency; the webhook secret is stored in Forge environment variables and is never logged.
- **SQL:** parameterized statements only; the only inlined literal is a validated, clamped positive integer `LIMIT` (required because Forge SQL rejects bound `LIMIT ?` parameters).
- **Access control:** Rovo agent actions check each page with the Authorize API for the invoking user (fail-closed). Policy administration is scoped to the invoking space; global policies are protected from space-level editing.
- **AI guardrails (Pro, opt-in, disabled by default):** monthly draft quota and token cap, hard circuit breaker, strict JSON schema validation, drafts are never applied automatically, and prompts/responses are not stored. Rovo Chat prompts and responses are processed by Atlassian Rovo.
- **Logging:** structured operational metadata only (outcomes, counts, IDs, error messages); no page content, prompts, AI outputs or secrets are logged.
- **Licensing:** edition resolved from the Forge license; inactive/missing licenses fail closed to Standard.

## Data deletion

Uninstalling the app removes installation-scoped Forge SQL data per Atlassian Forge behaviour. Hidden content properties may remain on pages after uninstall; contact us for guidance. Enterprise customers may request our Data Processing Addendum (DPA).

## Documents

- [Privacy Policy](privacy.html)
- [Terms of Service](terms.html)
- [Data Processing Addendum](dpa.html)
- [Support](support.html)
