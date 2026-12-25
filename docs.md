# Evergreen for Confluence — Documentation

**Evergreen for Confluence** is a native Atlassian Forge app that keeps runbooks, SOPs and other
governed Confluence pages current. It shows which pages are out of date, who owns them and what to
fix, creates Jira tasks for stale pages, and confirms the fix when the page is updated.

It runs entirely inside your Confluence and Jira Cloud sites. There are no external servers and no
data leaves Atlassian.

## Install

1. Install **Evergreen for Confluence** from the Atlassian Marketplace on your Confluence Cloud site.
2. Optional: install the same app on your Jira Cloud site to let Jira issues and Jira tasks work with
   Evergreen. The app appears in Confluence only; the Jira install enables the Jira side of the
   workflow.
3. Open a space and go to **Space settings → Evergreen Policies**.

## Quick start

1. **Create a policy.** In **Space settings → Evergreen Policies**, add a policy with a page label
   (for example `sre-runbook`), a review interval in days (for example `60`), and the Jira project
   where remediation tasks should be created. Only pages with a matching label are governed.
2. **Review a governed page.** Pages with a matching policy show an **Evergreen** status in the
   page byline (Fresh, Due soon, Stale or Orphaned). Open it to see the health score, next review
   date, open issues and any linked Jira task.
3. **Check the queue.** Open **Evergreen Queue** from a space's apps menu. It ranks governed pages
   by Page Views × Staleness Risk so you can fix the most important pages first.
4. **Fix and verify.** Update the page and confirm the review. Updating or verifying the page marks
   it Fresh, closes its linked Jira task and records the evidence.
5. **Wait for the weekly summary.** A Confluence page named **Evergreen Weekly Digest** is
   published in the space each week with what is out of date, who owns it and what to review next.

## What Evergreen does

- **Policies by label or space** — set review intervals, exclusion labels and a Jira project for
  each policy. Policies can be created, edited, activated, deactivated and deleted from Space
  settings → Evergreen Policies.
- **Page status in the byline** — each governed page displays Fresh / Due soon / Stale / Orphaned
  with a health score, next review date, open issues and linked Jira task.
- **Clear ownership** — every page has an owner, a backup owner and a Team fallback. If an owner
  is unavailable, ownership falls back automatically; pages with no available owner are flagged.
- **Scheduled checks** — a daily governance sweep and hourly reconciliation keep page status,
  ownership, links and incident drift up to date in the background.
- **Jira tasks** — an out-of-date page creates a Jira task in the responsible project. Updating or
  verifying the page closes the task and records the evidence. Resolving a linked Jira incident
  flags linked Confluence runbooks for review.
- **Priority queue** — **Evergreen Queue** ranks pages by Page Views × Staleness Risk.
- **Weekly summary** — one **Evergreen Weekly Digest** page per space, updated on a weekly cadence.
- **Control Center** — shows your edition, installation summary and audit history. Site admins can
  open it from **Confluence administration → Evergreen Control Center**.

## Pro features

Pro features are enabled by the Pro (Advanced) edition or its free 30-day trial. On the Standard
edition the same screens show a short description of what Pro adds.

- **Audit evidence export** — export the audit history as CSV, JSON or print-ready HTML, mapped to
  SOC 2 Type II and ISO/IEC 27001:2022.
- **Code-change alerts** — connect GitHub, GitLab or Bitbucket webhooks so changes to code, API
  paths, configuration or environment variables flag affected pages and create Jira tasks. Webhook
  URLs, payload examples and setup steps are in **Control Center → Code-change alerts**. On the
  Standard edition the webhook endpoint returns HTTP `402 upgrade_required`.
- **Optional AI help** — off by default. A Pro administrator can enable it and set monthly limits.
  AI produces summaries and draft wording for human review only; it is never applied
  automatically. Hard limits stop AI calls once a monthly quota is reached.
- **Ask Rovo** — the read-only **Evergreen Governance** Rovo agent answers questions about the
  governance backlog, page health and open drift signals. Open it from the byline or the queue, or
  from Rovo Chat.
- **Priority support** — email support with a two-business-day response target.

## Billing and editions

- **Standard edition** and **Pro edition** (called **Advanced** on the Marketplace listing) are
  available through the Atlassian Marketplace. Pro includes a 30-day free trial.
- Prices, trials, billing, invoices, taxes and refunds are handled by Atlassian under the
  Marketplace terms. Check the Marketplace listing for current prices.
- When a Pro trial ends without a purchase, the site continues on the Standard edition.

## Data, security and legal

- **Privacy Policy** — https://muskeinsingh.github.io/evergreen-legal/privacy.html
- **Terms of Service / EULA** — https://muskeinsingh.github.io/evergreen-legal/terms.html
- **Data Processing Addendum** — https://muskeinsingh.github.io/evergreen-legal/dpa.html
- **Security Policy** — https://muskeinsingh.github.io/evergreen-legal/security.html
- **Support** — https://muskeinsingh.github.io/evergreen-legal/support.html

## Support

Email **support@evergreendocs.dev**. Pro: target first response within 2 business days. Standard:
best-effort. Please include your site URL, whether the app is installed in Confluence, Jira or
both, the Confluence page ID or space key, and the error message. Do not send page content,
passwords or webhook secrets.
