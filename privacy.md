# Privacy Policy — Evergreen for Confluence

Effective date: 25 December 2026

Muskein Singh Ratra (“we”, “us”) provides **Evergreen for Confluence** (the “App”), a native
Atlassian Forge app that helps Confluence Cloud administrators and teams track documentation
ownership, freshness, drift and remediation. This policy explains what data the App processes and
how.

## 1. Data we process

The App runs entirely inside Atlassian's Forge platform and stores its application state in Forge
SQL (hosted by Atlassian for your installation) and in hidden Confluence content properties. We do
not operate an external backend and we do not receive your data outside Atlassian.

| Category | Examples | Purpose |
| --- | --- | --- |
| Confluence page data | Page ID, title, space, labels, version, page body text (read to compute structure/link health and, only if AI is enabled, to build an AI prompt), page-view counts | Policy matching, health scoring, drift detection, reporting, optional AI assist |
| App content properties | `evergreen-byline-props`, `evergreen-page-state`, `evergreen-pending-incidents` written on governed pages | Byline status display and cross-product incident bridge |
| Ownership & identity data | Atlassian account IDs of page owners/backups/actors, Atlassian Team IDs, Jira account active-status flag (cached for 24 hours) | Ownership routing, orphan detection, audit attribution |
| Governance records | Policies (names, label filters, review intervals, Jira project keys), governance state, drift signals (including token references from VCS webhooks), immutable audit ledger entries, weekly digest delivery timestamps | Providing the core service, audit evidence |
| Jira data | Issue keys, summaries, descriptions/links of issues used in remediation and incident drift, workflow transitions | Creating/closing remediation tickets and incident drift |
| VCS webhook metadata | Repository name, commit SHA, changed file paths / route / environment / Terraform token references, signature headers | Pro VCS drift detection |
| AI usage metadata | Billing month, draft call count, input/output token counts, cost cents, hard-cap flag (no prompts or model outputs are stored by the App) | Pro AI quotas, circuit breakers and usage metering |
| Rovo agent (Pro) | Read-only actions return governance metadata (backlog ranks, page health/ownership, drift signal counts/refs) for pages the invoking user can read; Rovo Chat prompts/outputs are processed by Atlassian Rovo under your Atlassian agreement | Answering Rovo Chat questions about Evergreen governance |
| Operational logs | Structured events (counts, IDs, outcomes, error messages) written to Forge logs; no page content, prompts or secrets | Troubleshooting, support, reliability |

## 2. How we use data

We process the data above solely to provide and secure the App: matching policies and computing
freshness, routing ownership, creating/closing Jira remediation tickets, delivering weekly digest
pages, producing audit exports, detecting VCS drift (Pro), generating AI drafts when a Pro
administrator explicitly enables AI (Pro), and troubleshooting. We do not sell your data, use it for
advertising, or train general-purpose AI models on it.

**AI features (Pro, opt-in, disabled by default):** When a Pro administrator enables AI, selected
page plain text (up to 8,000 characters), page title, relevant signal tokens and the
administrator's change description are sent to Atlassian's `@forge/llm` service to produce a triage
result or patch draft. Responses are validated and returned in the UI; drafts are never applied
automatically. No external AI provider is called directly by the App.

**No external egress:** The App makes no network calls outside Atlassian's platform (Forge runtime,
Confluence/Jira REST APIs on your site, and `@forge/llm` when Pro AI is enabled).

## 3. Legal bases (GDPR/UK GDPR, where applicable)

Where the EU/UK GDPR applies to the customer's use: the customer is the controller of its
Confluence/Jira content; Muskein Singh Ratra acts as a processor. Processing is based on the
customer's instructions under the Atlassian Marketplace terms and our Data Processing Addendum
(`dpa.md`). Where we process account identifiers for security/support, we rely on our legitimate
interest in operating a secure service or the customer's instructions.

**India — Digital Personal Data Protection Act, 2023 (DPDP Act):** Where the DPDP Act applies,
the customer is the Data Fiduciary and Muskein Singh Ratra acts as a Data Processor, processing
personal data only to provide the App on the customer's instructions. We apply reasonable
security safeguards as described in Section 6, do not sell data or make it available to
third-party advertisers, and assist the customer with data-principal requests and breach
notifications. Data principals may contact our Grievance Officer at muskeinsingh93@gmail.com,
K221, Assetz Marq, Kannamangala, Bangalore, Karnataka 560067, India.

## 4. Sharing

We do not share your data with third parties. Data is hosted and processed by Atlassian as part of
the Forge platform and your Atlassian Cloud site (see Atlassian's privacy notice and DPA). We may
disclose information if required by law, but the App does not give us routine access to customer
site data beyond what is necessary to provide support when you contact us.

## 5. Retention and deletion

- Forge SQL tables and app settings are scoped to your installation and are deleted by Atlassian
  when the App is uninstalled, in accordance with Forge platform behaviour.
- Hidden content properties written by the App may remain on pages after uninstall until removed;
  contact muskeinsingh93@gmail.com if you need guidance on removing them.
- Operational logs are retained per Atlassian Forge logging retention.
- AI prompts/responses are not stored by the App; only aggregate monthly usage counters remain.

## 6. Security

Data is encrypted in transit by Atlassian and stored within Atlassian's infrastructure. The App
uses least-privilege OAuth scopes, makes no external network calls except Atlassian endpoints,
validates webhook signatures, and restricts destructive operations (no delete scopes are requested).
See the Marketplace Privacy & Security tab for details.

## 7. Your rights

You can access, export, correct or delete App data through your Atlassian site
administration (policies, content properties, Forge SQL via the App's Control Center exports and
uninstall/reinstall). For requests or questions, contact muskeinsingh93@gmail.com. EU/UK individuals may
also lodge a complaint with their supervisory authority.

## 8. International transfers

Data is processed within the Atlassian Cloud infrastructure used for your site; any transfers are
governed by the customer's agreement with Atlassian and our DPA.

## 9. Changes

We may update this policy from time to time. Material changes will be posted with a new effective
date and, where required, notified to the Marketplace listing.

## 10. Contact

Muskein Singh Ratra, K221, Assetz Marq, Kannamangala, Bangalore, Karnataka 560067, India — muskeinsingh93@gmail.com — muskeinsingh93@gmail.com.

**Grievance Officer (India):** Muskein Singh Ratra, muskeinsingh93@gmail.com, K221, Assetz Marq, Kannamangala, Bangalore, Karnataka 560067, India.
