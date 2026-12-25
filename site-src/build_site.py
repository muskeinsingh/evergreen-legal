#!/usr/bin/env python3
"""Build the Evergreen for Confluence site (landing + docs + support + legal pages).

Sources:
  - Markdown docs/legal pages in ~/.evergreen-legal-publish (kept in the public legal repo)
  - Static template assets in this folder (assets/style.css, assets/img, ...)
Output:
  - ~/.evergreen-site-build/_site (deployed to Cloudflare Worker "evergreen-legal")
"""
from __future__ import annotations

import os
import re
import shutil
from pathlib import Path

import markdown

HOME = Path.home()
LEGAL = HOME / ".evergreen-legal-publish"
SRC = HOME / ".evergreen-site-build" / "site-src"
OUT = HOME / ".evergreen-site-build" / "_site"
SITE_URL = "https://evergreendocs.dev"
BRAND = "Evergreen for Confluence"

# --------------------------------------------------------------------------- icons
_SVG_OPEN = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
ICONS = {
    "policy": _SVG_OPEN + '<path d="M8 6h12M8 12h12M8 18h12"/><circle cx="4" cy="6" r="1"/><circle cx="4" cy="12" r="1"/><circle cx="4" cy="18" r="1"/></svg>',
    "status": _SVG_OPEN + '<circle cx="12" cy="12" r="9"/><path d="M8.3 12.3l2.5 2.5 4.9-5.4"/></svg>',
    "owners": _SVG_OPEN + '<circle cx="9" cy="8" r="3"/><path d="M3.5 19v-1.3A4.2 4.2 0 0 1 7.7 13.5h2.6a4.2 4.2 0 0 1 4.2 4.2V19"/><path d="M16.5 11.2a2.8 2.8 0 0 0 0-5.4"/><path d="M20.5 19v-1.2a3.8 3.8 0 0 0-2.7-3.6"/></svg>',
    "refresh": _SVG_OPEN + '<path d="M20 11a8 8 0 0 0-14.9-3"/><path d="M4 4v4h4"/><path d="M4 13a8 8 0 0 0 14.9 3"/><path d="M20 20v-4h-4"/></svg>',
    "task": _SVG_OPEN + '<rect x="4" y="4" width="16" height="16" rx="3"/><path d="M8.2 12.2l2.5 2.5 5-5.4"/></svg>',
    "queue": _SVG_OPEN + '<path d="M4 20V10"/><path d="M10 20V4"/><path d="M16 20v-7"/><path d="M22 20H2"/></svg>',
    "digest": _SVG_OPEN + '<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4"/><path d="M9 12h7M9 16h7"/></svg>',
    "audit": _SVG_OPEN + '<path d="M12 3l7 3v6c0 4.5-3 7.8-7 9-4-1.2-7-4.5-7-9V6z"/><path d="M9 12l2 2 4-4"/></svg>',
    "export": _SVG_OPEN + '<path d="M12 4v11"/><path d="M8 11l4 4 4-4"/><path d="M5 20h14"/></svg>',
    "code": _SVG_OPEN + '<path d="M8 8l-4 4 4 4"/><path d="M16 8l4 4-4 4"/><path d="M13.5 5l-3 14"/></svg>',
    "sparkles": _SVG_OPEN + '<path d="M12 3l1.8 4.7L18.5 9.5l-4.7 1.8L12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/><path d="M19 16l.8 2.2L22 19l-2.2.8L19 22l-.8-2.2L16 19l2.2-.8z"/></svg>',
    "chat": _SVG_OPEN + '<path d="M21 12a8 8 0 0 1-11.8 7L4 20l1.1-4.6A8 8 0 1 1 21 12z"/><path d="M8.5 11h7M8.5 14h4.5"/></svg>',
    "support": _SVG_OPEN + '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/><path d="M5.6 5.6l3.8 3.8M18.4 5.6l-3.8 3.8M5.6 18.4l3.8-3.8M18.4 18.4l-3.8-3.8"/></svg>',
    "stack": _SVG_OPEN + '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/><path d="M3 17l9 5 9-5"/></svg>',
}


def ico(name: str) -> str:
    return ICONS[name]


# --------------------------------------------------------------------------- shared chrome
def header_html(active: str = "") -> str:
    def nav(href: str, label: str, key: str = "", cls: str = "") -> str:
        cur = ' aria-current="page"' if key and key == active else ""
        c = f' class="{cls}"' if cls else ""
        return f'<a{c} href="{href}"{cur}>{label}</a>'

    return f"""
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap nav">
    <a class="brand" href="index.html" aria-label="{BRAND} home">
      <span class="mark" aria-hidden="true">E</span>
      <span>Evergreen <small>for Confluence</small></span>
    </a>
    <button class="menu-btn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="nav-links"><span></span><span></span><span></span></button>
    <nav class="nav-links" id="nav-links" aria-label="Main">
      {nav("index.html#features", "Features")}
      {nav("index.html#tour", "Product tour")}
      {nav("docs.html", "Docs", "docs")}
      {nav("index.html#editions", "Editions")}
      {nav("index.html#trust", "Security")}
      {nav("index.html#faq", "FAQ")}
      {nav("support.html", "Support", "support")}
      {nav("docs.html", "Get started", "", "btn")}
    </nav>
  </div>
</header>"""


def footer_html() -> str:
    return f"""
<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="brand" href="index.html"><span class="mark" aria-hidden="true">E</span><span>Evergreen <small>for Confluence</small></span></a>
        <p>Keep runbooks, SOPs and architecture notes current. See which pages are out of date, who owns them and what to fix — inside Confluence and Jira.</p>
        <p><a href="mailto:support@evergreendocs.dev">support@evergreendocs.dev</a></p>
      </div>
      <div>
        <h4>Product</h4>
        <ul>
          <li><a href="index.html#features">Features</a></li>
          <li><a href="index.html#tour">Read-only product tour</a></li>
          <li><a href="index.html#editions">Editions</a></li>
          <li><a href="index.html#faq">FAQ</a></li>
        </ul>
      </div>
      <div>
        <h4>Resources</h4>
        <ul>
          <li><a href="docs.html">Documentation</a></li>
          <li><a href="support.html">Support</a></li>
          <li><a href="security.html">Security</a></li>
          <li><a href="dpa.html">Data Processing Addendum</a></li>
        </ul>
      </div>
      <div>
        <h4>Legal</h4>
        <ul>
          <li><a href="privacy.html">Privacy Policy</a></li>
          <li><a href="terms.html">Terms of Service / EULA</a></li>
          <li><a href="security.html">Security Policy</a></li>
          <li><a href="dpa.html">DPA</a></li>
        </ul>
      </div>
    </div>
    <div class="foot-bottom">
      <span>© 2026 Muskein Singh Ratra · Evergreen for Confluence</span>
      <span>Runs inside Atlassian · No external servers · Atlassian, Confluence and Jira are trademarks of Atlassian Pty Ltd.</span>
    </div>
  </div>
</footer>
<script src="assets/site.js" defer></script>"""


def head_html(title: str, description: str, slug: str) -> str:
    canonical = f"{SITE_URL}/" if slug == "index" else f"{SITE_URL}/{slug}.html"
    og_image = f"{SITE_URL}/assets/img/hero.png"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#0b3d2e">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og_image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{description}">
<meta name="twitter:image" content="{og_image}">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>"""


# --------------------------------------------------------------------------- landing page
FEATURES = [
    ("policy", "Policies by label or space", "Choose which pages are governed with labels or space-wide rules. Set review intervals, exclusion labels and the Jira project that should receive remediation tasks."),
    ("status", "Page status in the byline", "Every governed page shows Fresh, Due soon, Stale or Orphaned. Open the status for a health score out of 100, next review date, open issues and the linked Jira task."),
    ("owners", "Clear ownership", "Each page has an owner, a backup and a Team fallback. When an owner is unavailable, Evergreen falls back automatically and flags pages where no one is available."),
    ("refresh", "Background checks", "A daily governance sweep and hourly reconciliation keep freshness, ownership, links and incident signals up to date. Large spaces are handled in batches with per-page failure isolation."),
    ("task", "Jira tasks that close the loop", "Out-of-date pages create a task in the responsible Jira project. Updating or verifying the page marks it fresh, closes the task and records the evidence. Works with Jira and Jira Service Management."),
    ("queue", "Fix what matters first", "Evergreen Queue ranks governed pages by page views × staleness risk, with a space health summary, so the most important docs get fixed first."),
    ("digest", "Weekly summary", "One Evergreen Weekly Digest page per space lists what needs attention — page, status, health, open signals and next due date."),
    ("audit", "Audit history", "Every policy change, ownership change, open issue, verification and Jira ticket is recorded in an append-only history. Pro exports it for audits."),
]

PRO_FEATURES = [
    ("export", "Audit evidence export", "Download the audit history as CSV, JSON or print-ready HTML, mapped to SOC 2 Type II and ISO/IEC 27001:2022."),
    ("code", "Code-change alerts", "Connect GitHub, GitLab or Bitbucket webhooks. When a change touches a page's APIs, paths, configuration or environment variables, Evergreen flags the affected pages and creates Jira tasks."),
    ("sparkles", "Optional AI help", "Off by default. A Pro admin can enable summaries and draft updates with monthly draft quotas and token caps. Drafts are never applied automatically."),
    ("chat", "Ask Rovo", "The read-only Evergreen Governance agent answers questions in Rovo Chat — for example, “What is the Evergreen backlog for space EVG?” or “Why does this page need attention?” Open it from the byline or the queue."),
    ("support", "Priority support", "Email support with a two-business-day response target for Pro customers."),
    ("stack", "Everything in Standard", "Policies, page status, ownership, background checks, Jira tasks, priority queue, weekly digest and audit history are all included."),
]

FAQS = [
    ("Does Evergreen need Jira?",
     "Confluence Cloud is the primary app. Install Evergreen on Jira Cloud too to create Jira tasks for out-of-date pages and to carry incident links across. Page status, policies, ownership, the queue and weekly digests work with the Confluence install alone."),
    ("Does my content leave Atlassian?",
     "No. Evergreen is a 100% native Forge app with no external servers and no third-party analytics. App state is stored in Forge SQL and hidden Confluence page properties inside your site. If a Pro admin enables AI help, only the bounded text needed for that request goes to Atlassian's LLM service through Forge."),
    ("Which pages does it govern?",
     "Only pages that match a policy. You can create policies by label (for example <code>sre-runbook</code> or <code>soc2-policy</code>) or space-wide, add exclusion labels, and set a review interval and Jira project for each policy. App-generated digest pages are excluded."),
    ("Can I try Pro?",
     "Yes. Pro (the Advanced edition on Atlassian Marketplace) includes a 30-day free trial. If you do not subscribe when the trial ends, the site continues on the Standard edition and your governance history stays intact."),
    ("What does Standard include — and what does it cost?",
     "Standard includes the complete core loop: policies, byline status, ownership fallback, daily and hourly checks, Jira tasks, the priority queue, weekly digests and audit history. Standard is free for teams of up to 10 users, with paid per-user tiers for larger sites. See the Atlassian Marketplace listing for current prices."),
    ("How do I get support?",
     "Email <a href=\"mailto:support@evergreendocs.dev\">support@evergreendocs.dev</a>. Pro customers have a two-business-day response target; Standard is best effort. Include your site URL, which products the app is installed on, the page ID or space key and any error message."),
]


def build_index() -> str:
    title = "Evergreen for Confluence — Know which docs are out of date"
    desc = ("Evergreen keeps Confluence runbooks, SOPs and architecture notes current. See which docs are out of date, who owns them and what to fix. Stale pages become Jira tasks that close when the page is fixed.")

    feature_cards = "\n".join(
        f'<div class="card"><div class="ico">{ico(i)}</div><h3>{h}</h3><p>{p}</p></div>'
        for i, h, p in FEATURES
    )
    pro_cards = "\n".join(
        f'<div class="pro-card"><span class="mini">Pro</span><h3>{h}</h3><p>{p}</p></div>'
        for i, h, p in PRO_FEATURES
    )
    faqs = "\n".join(
        f'<details><summary>{q}</summary><div class="a"><p>{a}</p></div></details>' for q, a in FAQS
    )

    body = f"""
<main id="main">
<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <span class="pill">Documentation governance for Confluence</span>
      <h1>Know which docs are out of date — <span class="hl">and who should fix them.</span></h1>
      <p class="lead">Evergreen keeps runbooks, SOPs and architecture notes current. Every governed page shows whether it is fresh or out of date, who owns it and what to fix. Out-of-date pages become Jira tasks that close when the page is fixed.</p>
      <div class="actions">
        <a class="btn" href="docs.html">Explore the documentation</a>
        <a class="btn ghost" href="#tour">Take the read-only tour</a>
      </div>
      <ul class="ticks">
        <li>Runs fully inside Atlassian</li>
        <li>No external servers</li>
        <li>No delete permissions</li>
      </ul>
    </div>
    <div class="hero-visual">
      <div class="shot-frame">
        <div class="shot-bar"><i></i><i></i><i></i><span>Payments Runbook · Confluence Cloud</span></div>
        <img src="assets/img/byline.png" width="1460" height="855" alt="A Confluence page called Payments Runbook with an Evergreen status of Fresh (95/100), next review date, last verified date, two open drift signals and an active remediation ticket." fetchpriority="high" decoding="async">
      </div>
      <span class="float-badge">Read-only preview</span>
    </div>
  </div>
</section>

<div class="strip">
  <div class="wrap strip-grid">
    <div class="strip-item"><span class="dot">✓</span>100% native Atlassian Forge</div>
    <div class="strip-item"><span class="dot">✓</span>Runs on Atlassian eligible</div>
    <div class="strip-item"><span class="dot">✓</span>No external network calls</div>
    <div class="strip-item"><span class="dot">✓</span>No page caps on governed content</div>
  </div>
</div>

<section class="section" id="features">
  <div class="wrap">
    <div class="section-head">
      <div class="eyebrow">What Evergreen does</div>
      <h2 class="section-title">A closed loop from stale doc to verified fix</h2>
      <p class="section-lead">Evergreen lives where your docs live. It watches the pages you choose, shows their status in the page, and drives the fix through Jira — without leaving Atlassian.</p>
    </div>
    <div class="cards">
{feature_cards}
    </div>
  </div>
</section>

<section class="section dark" id="tour">
  <div class="wrap">
    <div class="section-head">
      <div class="eyebrow">Read-only product tour</div>
      <h2 class="section-title">See it in the page, in Jira and in the queue</h2>
      <p class="section-lead">Screenshots from a demo Confluence and Jira site. Nothing here connects to your Atlassian site — the tour is read-only.</p>
    </div>
    <div data-tabs>
      <div class="tour-tabs" role="tablist" aria-label="Product tour">
        <button class="tab-btn" type="button" role="tab" id="tab-status" aria-selected="true" aria-controls="panel-status">Page status</button>
        <button class="tab-btn" type="button" role="tab" id="tab-jira" aria-selected="false" aria-controls="panel-jira" tabindex="-1">Jira tasks</button>
        <button class="tab-btn" type="button" role="tab" id="tab-queue" aria-selected="false" aria-controls="panel-queue" tabindex="-1">Queue &amp; digest</button>
        <button class="tab-btn" type="button" role="tab" id="tab-pro" aria-selected="false" aria-controls="panel-pro" tabindex="-1">Pro features</button>
      </div>

      <div class="tab-panel" role="tabpanel" id="panel-status" aria-labelledby="tab-status">
        <div class="tour-shot"><img src="assets/img/page-status.png" width="1840" height="900" loading="lazy" decoding="async" alt="A Confluence page for Payments Runbook with the Evergreen status Fresh 95/100 and a popup showing the next review date, last verified date, two open drift signals and active remediation ticket ITO-9644."></div>
        <div class="tour-caption"><span class="tag">In the page</span><span>Fresh at a glance: a 95/100 health score, next review date, last verified date, two open drift signals (a code change and a linked incident) and the active remediation ticket ITO-9644.</span></div>
      </div>

      <div class="tab-panel" role="tabpanel" id="panel-jira" aria-labelledby="tab-jira" hidden>
        <div class="tour-shot"><img src="assets/img/jira-tasks.png" width="1840" height="900" loading="lazy" decoding="async" alt="A Jira issue titled &#91;Evergreen&#93; Stale documentation review required: Payments Runbook, showing the page ID, space, status STALE, next due date and the open drift signal."></div>
        <div class="tour-caption"><span class="tag">In Jira</span><span>Out-of-date docs create a task in the responsible project. The task carries the page title, space, status, next due date and the drift signals that need attention.</span></div>
      </div>

      <div class="tab-panel" role="tabpanel" id="panel-queue" aria-labelledby="tab-queue" hidden>
        <div class="tour-shot"><img src="assets/img/queue-digest.png" width="1840" height="900" loading="lazy" decoding="async" alt="The Evergreen Queue and an Evergreen Weekly Digest table showing page, status, health, open signals and next due date."></div>
        <div class="tour-caption"><span class="tag">In the queue</span><span>Evergreen Queue ranks pages by views and staleness risk so the worst come first. The weekly digest gives each space a clear status table and next due dates.</span></div>
      </div>

      <div class="tab-panel" role="tabpanel" id="panel-pro" aria-labelledby="tab-pro" hidden>
        <div class="pro-grid">
{pro_cards}
        </div>
        <div class="tour-caption"><span class="tag">Pro</span><span>Included in the Pro (Advanced) edition with a 30-day free trial. Everything is designed to stay inside Atlassian; AI help is off by default and never applied automatically.</span></div>
      </div>
    </div>
  </div>
</section>

<section class="section alt" id="how">
  <div class="wrap">
    <div class="section-head">
      <div class="eyebrow">How it works</div>
      <h2 class="section-title">From first policy to audit-ready proof</h2>
      <p class="section-lead">Four steps. No external connectors and no changes to how your team writes docs.</p>
    </div>
    <div class="steps">
      <div class="step"><span class="n">01</span><h3>Create a policy</h3><p>Open Space settings → Evergreen Policies. Pick a label such as <code>sre-runbook</code>, a review interval in days and the Jira project for tasks.</p></div>
      <div class="step"><span class="n">02</span><h3>See what is due</h3><p>Governed pages show their status in the page byline. Evergreen Queue ranks pages by views and risk; space health appears at the top.</p></div>
      <div class="step"><span class="n">03</span><h3>Fix and verify</h3><p>Update the page and verify it. Evergreen resets the review clock, closes the linked Jira task and records the evidence.</p></div>
      <div class="step"><span class="n">04</span><h3>Keep proof</h3><p>A weekly digest summarises each space. Pro adds exportable audit evidence, code-change alerts and optional AI help.</p></div>
    </div>
  </div>
</section>

<section class="section" id="editions">
  <div class="wrap">
    <div class="section-head">
      <div class="eyebrow">Editions</div>
      <h2 class="section-title">Two editions, billed by Atlassian</h2>
      <p class="section-lead">Standard gives every team the core loop. Pro adds compliance evidence and engineering-grade automation. Prices, trials and invoices are handled by Atlassian Marketplace.</p>
    </div>
    <div class="editions">
      <div class="edition">
        <div class="ed-top"><h3>Standard</h3><span class="badge">Core loop</span></div>
        <p class="price"><strong>Free for teams of up to 10 users</strong><br>Paid per-user tiers for larger sites</p>
        <ul>
          <li>Policies by label or space, exclusions and Jira project</li>
          <li>Page status in the byline with a health score out of 100</li>
          <li>Owner, backup and Team fallback with orphan flags</li>
          <li>Daily sweep and hourly reconciliation</li>
          <li>Jira tasks for out-of-date pages that close when fixed</li>
          <li>Priority queue ranked by page views × staleness risk</li>
          <li>Weekly summary page per space</li>
          <li>Audit history of changes, issues and verifications</li>
        </ul>
        <p class="note">No page limits on governed content. Install on Confluence Cloud; add Jira Cloud for tasks and incident links.</p>
      </div>
      <div class="edition pro">
        <div class="ed-top"><h3>Pro</h3><span class="badge">Advanced edition · 30-day trial</span></div>
        <p class="price"><strong>Paid per user</strong><br>Includes a 30-day free trial</p>
        <ul>
          <li>Everything in Standard</li>
          <li>Audit evidence export — CSV, JSON or print-ready HTML mapped to SOC 2 Type II and ISO/IEC 27001:2022</li>
          <li>Code-change alerts for GitHub, GitLab and Bitbucket webhooks</li>
          <li>Optional AI help — off by default, monthly quotas and token caps, never applied automatically</li>
          <li>Evergreen Governance Rovo agent — read-only answers in Rovo Chat</li>
          <li>Priority support with a two-business-day response target</li>
        </ul>
        <p class="note">If you do not subscribe after the trial, the site continues on Standard and your history stays intact.</p>
      </div>
    </div>
    <p class="small-print">Standard is free for teams of up to 10 users; larger sites pay per-user tiers. Prices and billing are handled by Atlassian Marketplace and may exclude taxes. See the Marketplace listing for current prices.</p>
  </div>
</section>

<section class="section alt" id="trust">
  <div class="wrap">
    <div class="section-head">
      <div class="eyebrow">Security &amp; trust</div>
      <h2 class="section-title">Built to stay inside your Atlassian site</h2>
      <p class="section-lead">Evergreen is a native Forge app. There are no external servers, no third-party analytics and no data resale.</p>
    </div>
    <div class="trust-grid">
      <div class="trust-card"><h3>Runs inside Atlassian</h3><p>The app runs on Forge with no remote backends and makes no external network calls. Your page content never leaves your site.</p></div>
      <div class="trust-card"><h3>Your data stays in your site</h3><p>App state is stored in Forge SQL and hidden Confluence page properties inside your site. Audit history lives there too — nothing is sold or shared.</p></div>
      <div class="trust-card"><h3>Least-privilege permissions</h3><p>No delete scopes. Every permission is tied to a feature — read the Privacy &amp; Security tab on Atlassian Marketplace for the full list.</p></div>
    </div>
    <div class="inline-links">
      <a href="privacy.html">Privacy Policy</a>
      <a href="security.html">Security Policy</a>
      <a href="dpa.html">Data Processing Addendum</a>
      <a href="terms.html">Terms of Service / EULA</a>
    </div>
  </div>
</section>

<section class="section" id="faq">
  <div class="wrap">
    <div class="section-head" style="text-align:center;margin-left:auto;margin-right:auto">
      <div class="eyebrow">FAQ</div>
      <h2 class="section-title">Questions before you start</h2>
    </div>
    <div class="faq">
{faqs}
    </div>
  </div>
</section>

<section class="section tight">
  <div class="wrap">
    <div class="cta">
      <div>
        <h2>Bring your runbooks back to life</h2>
        <p>Read the docs to set up your first policy, or get in touch — Pro support replies within two business days.</p>
      </div>
      <div class="actions">
        <a class="btn light" href="docs.html">Read the documentation</a>
        <a class="btn outline-light" href="support.html">Contact support</a>
      </div>
    </div>
  </div>
</section>
</main>"""
    return head_html(title, desc, "index") + header_html("") + body + footer_html() + "\n</body>\n</html>\n"


# --------------------------------------------------------------------------- markdown pages
LINK_EMAIL_RE = re.compile(r"(?<!mailto:)support@evergreendocs\.dev")


def md_to_html(md_text: str):
    md_text = LINK_EMAIL_RE.sub("[support@evergreendocs.dev](mailto:support@evergreendocs.dev)", md_text)
    md = markdown.Markdown(extensions=["extra", "toc", "sane_lists"])
    html = md.convert(md_text)
    return html, md.toc_tokens


def strip_first_h1(md_text: str) -> str:
    return re.sub(r"^\s*#\s+[^\n]*\n+", "", md_text, count=1)


def build_toc(tokens) -> str:
    items = [t for t in tokens if t.get("level") == 2]
    if not items:
        items = tokens[:12]
    lis = "\n".join(f'<li><a href="#{t["id"]}">{t["name"]}</a></li>' for t in items)
    return f'<aside class="toc" aria-label="On this page"><strong>On this page</strong><ol>{lis}</ol></aside>'


def markdown_page(md_file: str, slug: str, label: str, title: str, desc: str, with_toc: bool = False, note: str = "") -> str:
    raw = (LEGAL / md_file).read_text(encoding="utf-8")
    raw = strip_first_h1(raw)
    html, tokens = md_to_html(raw)
    toc = build_toc(tokens) if with_toc and tokens else ""
    note_html = f'<div class="lead-note">{note}</div>' if note else ""
    if toc:
        main = f'<div class="page-grid">{toc}<article class="prose">{note_html}{html}</article></div>'
    else:
        main = f'<div class="page-narrow"><article class="prose">{note_html}{html}</article></div>'
    body = f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <a class="crumb" href="index.html">← Evergreen for Confluence</a>
    <div class="eyebrow">{label}</div>
    <h1>{title}</h1>
    <p class="sub">{desc}</p>
  </div>
</section>
<section class="page-body">
  <div class="wrap">
    {main}
  </div>
</section>
</main>"""
    active = "docs" if slug == "docs" else ("support" if slug == "support" else "")
    return head_html(f"{title} — {BRAND}", desc, slug) + header_html(active) + body + footer_html() + "\n</body>\n</html>\n"


# --------------------------------------------------------------------------- build
def main() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "assets").mkdir(parents=True, exist_ok=True)
    shutil.copytree(SRC / "assets", OUT / "assets", dirs_exist_ok=True)

    pages = {}
    pages["index.html"] = build_index()
    pages["docs.html"] = markdown_page(
        "docs.md",
        "docs",
        "Documentation",
        "Documentation &amp; quick start",
        "Everything you need to install Evergreen, set up policies and understand page status, Jira tasks, weekly digests and Pro features.",
        with_toc=True,
        note="This is the read-only documentation and quick start for Evergreen for Confluence. Use the links below to install, set up policies and explore Pro features.",
    )
    pages["support.html"] = markdown_page(
        "support.md",
        "support",
        "Support",
        "Support",
        "Get help with Evergreen for Confluence — what to include in your message and the response targets for Standard and Pro.",
        with_toc=False,
    )
    pages["privacy.html"] = markdown_page(
        "privacy.md",
        "privacy",
        "Legal",
        "Privacy Policy",
        "How Evergreen for Confluence handles information inside your Atlassian site.",
    )
    pages["terms.html"] = markdown_page(
        "terms.md",
        "terms",
        "Legal",
        "Terms of Service / EULA",
        "The terms that govern use of Evergreen for Confluence.",
    )
    pages["dpa.html"] = markdown_page(
        "dpa.md",
        "dpa",
        "Legal",
        "Data Processing Addendum",
        "Data processing terms for Evergreen for Confluence.",
    )
    pages["security.html"] = markdown_page(
        "security.md",
        "security",
        "Legal",
        "Security Policy",
        "How Evergreen for Confluence is built to keep your content inside Atlassian.",
    )

    for name, html in pages.items():
        (OUT / name).write_text(html, encoding="utf-8")
        print(f"wrote {name}: {len(html):,} chars")
    # simple 404 page
    (OUT / "404.html").write_text(not_found_html(), encoding="utf-8")


def not_found_html() -> str:
    body = """
<main id="main">
<section class="page-head">
  <div class="wrap">
    <a class="crumb" href="index.html">← Evergreen for Confluence</a>
    <div class="eyebrow">404</div>
    <h1>Page not found</h1>
    <p class="sub">That page does not exist. Try the home page, the documentation or support.</p>
  </div>
</section>
<section class="page-body"><div class="wrap page-narrow"><article class="prose">
<p><a class="btn" href="index.html">Back to home</a> <a class="btn ghost" href="docs.html">Documentation</a></p>
</article></div></section>
</main>"""
    return head_html(f"Page not found — {BRAND}", "Page not found", "404") + header_html("") + body + footer_html() + "\n</body>\n</html>\n"


if __name__ == "__main__":
    main()
