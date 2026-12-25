# Data Processing Addendum (DPA) — Evergreen for Confluence

This Data Processing Addendum (“DPA”) forms part of the Terms of Service between the customer entity using the App (the
“Controller”) and Muskein Singh Ratra (“Processor”) for Evergreen for Confluence (the “App”).

## 1. Roles and scope

The Controller determines the purposes and means of processing Customer Data in its Atlassian
Cloud site. The Processor processes Customer Data solely to provide the App as instructed through
the Controller's configuration and these terms. The App runs on Atlassian's Forge platform; the
Controller's agreement with Atlassian governs Atlassian's own processing as the platform provider.

Where the Digital Personal Data Protection Act, 2023 (India) applies, the Controller is the Data
Fiduciary and the Processor acts as Data Processor under that Act, processing Personal Data only
for providing the App in accordance with the Controller's instructions and assisting with
data-principal requests, security safeguards and breach notifications.

## 2. Subject matter & duration

Processing lasts for the term of the Controller's use of the App (until uninstall), as described in
the Privacy Policy (`privacy-policy.md`).

## 3. Categories of data and data subjects

- **Data subjects:** Confluence/Jira users, page owners/backups, Atlassian account IDs referenced in
  content or audit entries, VCS commit authors/repository metadata included in webhooks.
- **Personal data:** account IDs, names/identifiers if present in page content or Jira issues,
  ownership and audit attribution, Jira issue metadata, token references from VCS payloads, AI usage
  counters. Special-category data is not intentionally processed; controllers should avoid placing
  special-category data in pages processed by the App or in VCS payloads.

## 4. Processor obligations

- Process only on documented instructions (the App configuration and Terms).
- Confidentiality: limit access to personnel who need it and bind them to confidentiality.
- Security: implement appropriate technical and organizational measures (see §5).
- Sub-processors: **none** outside Atlassian's Forge platform (Forge runtime/SQL, Confluence Cloud,
  Jira Cloud, and `@forge/llm` only when Pro AI is enabled). The Controller's Atlassian agreement
  governs Atlassian's role.
- Assistance: provide reasonable assistance for data-subject requests, DPIAs and consultations
  through the App's export/delete capabilities and configuration.
- Breach notification: notify the Controller without undue delay after becoming aware of a personal
  data breach affecting Customer Data, with information reasonably available.
- Deletion/return: on termination, app state is deleted through uninstall per Forge platform
  behavior; hidden content properties may require customer-side cleanup (contact support).
- Audit: provide the security documentation in the Marketplace Security & Privacy tab and answer
  reasonable security questionnaires.

## 5. Security measures

- Forge-only architecture; no external servers and no network egress beyond Atlassian endpoints.
- Least-privilege scopes; no delete scopes; webhook HMAC/token verification with timestamp window
  and idempotency; parameterized SQL; input validation and output escaping (XSS-safe rendering).
- AI features are Pro-only, disabled by default, opt-in by a Pro admin, with monthly quotas/token
  caps and hard circuit breakers; output is strictly validated and never auto-applied.
- Operational logging excludes page content, prompts, outputs and secrets.

## 6. Sub-processors

None outside Atlassian's Forge platform. A current list can be maintained at `None outside Atlassian's Forge platform (see Section 5)`.

## 7. International transfers

Transfers are handled within Atlassian's cloud infrastructure under the Controller's agreement with
Atlassian and, where applicable, Standard Contractual Clauses or the UK Addendum.

## 8. Controller responsibilities

The Controller is responsible for configuring policies, AI settings, webhook secrets and user
access, for the lawfulness of its content, and for obtaining any required notices or consents from
its users.

## 9. Governing terms

This DPA is governed by the laws of **India**; the courts at `Bangalore`, `Karnataka`, India have
exclusive jurisdiction. In case of conflict between this DPA and the Terms regarding data
protection, this DPA prevails.
