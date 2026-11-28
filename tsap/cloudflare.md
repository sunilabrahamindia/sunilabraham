---
layout: default
title: "Cloudflare Services (Documentation)"
description: "Documentation of Cloudflare services used by The Sunil Abraham Project (TSAP), including their purpose, implementation, and the reasons for selecting them."
categories: [TSAP Documentation]
permalink: /tsap/cloudflare/
page_id: TSAP-1367
created: 2026-10-31
homepage_featured: true
---

{% include documentation-notice.html %}

The Sunil Abraham Project (TSAP) uses Cloudflare and a range of its services as part of the project's website infrastructure, service delivery, monitoring, and experimental search systems. This page documents Cloudflare services that are currently in use, as well as services or configurations used in the past, explaining how they have been used and, where the available record establishes it, why they were selected. Like the project's other documentation pages, this is an evolving record of implementation and design decisions rather than a general guide to Cloudflare.

## Cloudflare Pages

### Purpose

Cloudflare Pages hosts a secondary deployment of the TSAP website. The primary public website remains hosted through GitHub Pages at [sunilabraham.in](https://sunilabraham.in/). The mirror serves two related purposes: it provides an independent deployment against which the GitHub Pages deployment can be compared, and it offers a fallback access route if the primary hosting arrangement or custom domain becomes unavailable.

### Deployment and access

The mirror is deployed from the same Git repository as the primary website. Its Cloudflare Pages address is:

- `https://sunilabraham.pages.dev/`

The mirror is intentionally not promoted through the primary website's navigation or ordinary public links. This keeps it as a secondary infrastructure route rather than a competing public entry point. Anyone who knows the address may still be able to access it.

### Search engine exclusion

A root-level `_headers` file configures the following response header for the Pages mirror:

```text
https://sunilabraham.pages.dev/*
  X-Robots-Tag: noindex, nofollow, noarchive
```

This instructs compliant search engines not to index, follow links from, or retain an archive of the mirror's pages. The purpose is to reduce duplicate indexing while retaining the independently hosted copy. The `_headers` file is intended for Cloudflare Pages; GitHub Pages does not process it as a hosting configuration file.

### Rationale and limitations

An important operational use of the mirror is deployment diagnosis. When a recent change appears on Cloudflare Pages but not on GitHub Pages, the comparison provides evidence that the source change can build and deploy successfully in at least one environment. This can help narrow the investigation towards a GitHub Pages-specific build, deployment, caching, or serving issue instead of immediately assuming that the source change itself is at fault. It is a diagnostic indicator, not conclusive proof: the two hosting platforms may use different build environments or configurations, and a successful deployment does not guarantee that every part of the site is correct.

The mirror also provides domain and hosting resilience. It offers another route to the content if the custom domain cannot be renewed, is suspended, experiences a DNS problem, or becomes inaccessible through the primary hosting service. A separate hosting platform reduces dependence on a single deployment provider.

The mirror is not a complete solution to every failure scenario. Both deployments use the same source repository, so a damaging commit or repository-level problem could affect both copies. Cloudflare Pages is an additional access route, not a substitute for independent repository backups and archival copies.

## Cloudflare DNS and CDN

### DNS management

DNS management for `sunilabraham.in` was moved from BigRock DNS to Cloudflare DNS. BigRock remains the domain registrar, responsible for domain registration and renewal; Cloudflare is responsible for authoritative DNS management. The migration involved auditing the existing records, verifying the imported configuration, restoring records that had been omitted during import, deploying the Cloudflare nameservers, and testing the active configuration.

Centralising DNS management in Cloudflare also provides a more convenient interface for maintaining and verifying records, including CNAME records and other changes needed for services connected to the domain. This is a practical operational benefit: DNS changes are easier to review and manage from the Cloudflare dashboard than they were through the previous interface.

### CDN and performance

The domain also uses Cloudflare's network in front of the website. Depending on the DNS record's proxy status and the resource being requested, Cloudflare can provide edge delivery, caching, and other network-level optimisations. The aim is to improve delivery and reduce dependence on a direct connection to the origin service, although the actual effect varies by request, cache status, location, and the service being accessed.

Some observed response-time measurements appeared modestly better after the migration, but small differences in individual measurements are not enough to establish a reliable site-wide speed improvement. DNS lookup time, time to first byte, and total page-load time measure different parts of the request and should not be treated as interchangeable. Performance claims should be based on repeated, comparable measurements rather than a single reading.

## Cloudflare Email Routing

Cloudflare Email Routing is configured for the `sunilabraham.in` domain to forward incoming messages sent to configured domain addresses to a destination mailbox. This makes it possible to use addresses at the project's custom domain without treating Cloudflare Email Routing as a standalone mailbox or outbound email service.

The configuration was tested with incoming messages, including a message containing Bengali text, to check that forwarding worked. Email Routing depends on the relevant DNS records and verified destination address remaining correctly configured. Any future changes to the domain's DNS should preserve the records required for email delivery.

### Configured addresses and forwarding destination

As checked on 15 November 2026, the following custom addresses are active in Cloudflare Email Routing for `sunilabraham.in`:

| Custom address | Action | Status |
|---|---|---|
| `admin@sunilabraham.in` | Forward to `sunilabrahamindia@gmail.com` | Active |
| `publications@sunilabraham.in` | Forward to `sunilabrahamindia@gmail.com` | Active |

Both addresses forward to the same verified destination mailbox. This allows general administrative correspondence and publication-related correspondence to use distinct public addresses while being received in one inbox. No separate Gmail mailbox is required for the publications address.

The new `publications@sunilabraham.in` address was tested on 15 November 2026 by sending a message from an external personal Gmail account. The message reached the configured destination mailbox, confirming that the new forwarding rule was working at the time of the test.

Cloudflare Email Routing handles incoming forwarding; it is not a standalone mailbox or an outbound email service. Sending a message from the destination Gmail account does not, by itself, make that message originate from the custom domain address. The MX and other Email Routing DNS records, along with the verified destination, must be preserved.

## Cloudflare Workers

### TSAP Status Monitoring System

Cloudflare Workers is used to serve the public TSAP Status Monitoring System dashboard. The Worker retrieves monitoring information from a JSON endpoint provided by Google Apps Script and renders the dashboard for visitors. Google Apps Script performs the monitoring and Google Sheets stores the results; the Worker handles the presentation layer.

The dashboard is available at:

- [status.sunilabraham.in](https://status.sunilabraham.in/)
- [Cloudflare Workers fallback address](https://status.sunilabrahamindia.workers.dev/)

Separating the dashboard from the monitoring and storage components allows the presentation layer to be changed independently. The fallback Workers address also provides another route if the custom status domain experiences a DNS-related problem. Further details are documented in the [TSAP Status Monitoring System documentation](/tsap/status-monitoring-system/).

## Cloudflare AI Search

Cloudflare AI Search has been explored as a search and retrieval backend for selected TSAP content. One documented use is the knowledge-search interface for A. M. A. Ayrookuzhiel, available at [A. M. A. Ayrookuzhiel — Knowledge Engine](/amaa/search/).

The search interface and its indexing configuration are separate parts of the system: the interface provides the visitor-facing experience, while the search backend indexes selected content for retrieval. The implementation and scope of indexing may change as the feature develops. This page records the use of Cloudflare AI Search as a project component; it does not imply that every TSAP page is indexed by it.

## Cross-platform compatibility and testing

Cloudflare Pages is maintained as a secondary deployment of the TSAP website, while GitHub Pages remains the primary deployment. The two deployments use the same repository, but that alone does not establish that every feature behaves identically in both hosting environments.

Some elements, including the site's dark-mode presentation and header behaviour, have been tested on Cloudflare Pages. However, a complete feature-by-feature compatibility audit has not been carried out. Other features may therefore remain unverified on the Cloudflare deployment. The observed behaviour of Jekyll's `redirect_from` feature, which appeared to send some Cloudflare Pages URLs to the home page rather than the intended destination, is one example that needs further investigation; its cause has not yet been established.

A comprehensive audit would require a significant amount of work. It would involve identifying the features and generated outputs used by the site, testing expected behaviour on both deployments, and recording any differences. Until that work is completed, features should not be assumed to work on Cloudflare Pages solely because they work on GitHub Pages.

A future compatibility review can be carried out incrementally, beginning with high-impact behaviour such as redirects, navigation, page URLs, generated metadata, assets, headers and interactive tools. Each item should be marked as verified on both deployments, verified only on GitHub Pages, unverified on Cloudflare Pages, or a reproduced failure under investigation. These labels should reflect actual testing rather than assumptions.

This is a recognised maintenance limitation, not a claim that all untested features are faulty. No comprehensive audit has been completed, and no general compatibility guarantee is made.

## Cloudflare Observability pricing notice

On 29 October 2026, an email notice about upcoming Cloudflare Observability pricing changes was received at the project's administrative mailbox. A similar notice had been received at a personal mailbox on 27 October 2026. A further, more detailed notice with the subject "Notice] Cloudflare Observability pricing changes starting December 1, 2026" was received on 20 November 2026. This entry records the substance of the notices and the subsequent dashboard checks without reproducing mailbox addresses, account identifiers, or other private information.

The notices state that the new pricing is due to take effect on 1 December 2026. Observability will become a separate subscription, with volume-based pricing for log and trace data ingested and stored. The outcome depends on the account's existing plan:

- **Workers Paid:** the account automatically receives a paid Observability subscription. From 1 December 2026, usage beyond the included allowances is billed under the new Observability pricing.
- **Workers Free, with no Enterprise contract:** the account remains on Observability Free and does not incur Observability charges. Ingestion pauses when the daily limit is reached and resumes when the limit resets.
- **Enterprise:** existing contract terms continue until renewal, after which the new pricing applies.

### Pricing stated in the 20 November 2026 email

| Plan | Included ingestion | Included retention/storage | Additional usage |
|---|---:|---:|---|
| Observability Free | 0.5 GB per day | 7-day retention | No additional paid usage; ingestion pauses at the daily limit |
| Observability Paid | 50 GB per billing cycle | 10 GB-month per billing cycle | $0.25 per additional GB ingested and $0.10 per additional GB-month stored |

The email states that ingestion and storage charges apply only to data ingested on or after 1 December 2026; usage from before that date will not be charged retroactively. The included allowances are shared across the covered datasets: Cloudflare Traces, Workers Logs and Workers Traces, Containers logs, R2 Data Access Logs, AI Gateway logs, Issues, and any future datasets enabled on the account.

### Dashboard review on 28 November 2026

The Cloudflare dashboard for the Sunil Abraham Project account was checked on 28 November 2026. The account was shown as **Workers Free — Active**, and the sunilabraham.in zone was shown on the Free plan. The account had not subscribed to Workers Paid.

The Workers & Pages overview listed the TSAP Pages project and the Workers tsapbot-worker, tsaposaurus, status, and noindex. The overview showed 67 of 100,000 requests and 67 of 200,000 Observability events for the day at the time of checking.

The Observability dashboard confirmed that Workers Free includes 200,000 events of Observability data per day, with new event ingestion pausing at the daily limit until 00:00 UTC. The Observability Usage page showed the current cycle as 1–30 November 2026, with the following usage:

| Usage measure | Dashboard reading on 28 November 2026 |
|---|---:|
| Ingested today | 0.00 / 0.50 GB |
| Workers Logs in the current cycle | 0.04 GB |
| Events recorded for Workers Logs | 8.1K |
| Average event size | 5.3 kB |
| Days at the daily cap | 0 of 28 days |
| Retention | 7 days |

The separate billable-usage view showed 0 B for Argo traffic and 0 B for Spectrum. That view noted that its data is refreshed daily and is an estimate; it was not treated as a complete invoice or subscription audit.

### Assessment for the TSAP account

The dashboard checks establish that the Sunil Abraham Project account was on Workers Free, not Workers Paid, on 28 November 2026. Under the terms stated in the 20 November email, it therefore remains on Observability Free and is not automatically converted to a paid Observability subscription on 1 December. The usage shown was comfortably within the Free allowance.

No Workers were disabled or deleted, and no logging, tracing, or sampling settings were changed in response to this notice. There was no operational reason to disable the project's Workers merely to avoid the new Observability charges. The Free plan's stated behaviour is to pause ingestion at its daily limit, rather than charge for additional ingestion.

This assessment is specific to the Sunil Abraham Project account checked on 28 November 2026. It does not establish the plan or usage of any separate personal Cloudflare account, which must be checked independently.

### Action points before 1 December 2026

1. **Completed on 28 November 2026:** checked the Workers plan and confirmed that the Sunil Abraham Project account was on Workers Free.
2. **Completed on 28 November 2026:** reviewed Observability usage, including daily ingestion, Workers Logs volume, event count, retention, and days at the daily cap.
3. **Completed on 28 November 2026:** reviewed the available billable-usage view for Argo and Spectrum; both showed zero usage. This view was not treated as a complete billing audit.
4. **No configuration change required for this account:** keep the existing Workers active. No change to logging, tracing, or sampling was made because the account was on Workers Free and the recorded usage was well within its allowance.
5. **Still to check:** review the separate personal Cloudflare account, if it is used, and confirm its Workers plan and Observability usage independently.

The email says that no action is required merely to transition to the new pricing. This record distinguishes the email's stated pricing rules from the account-specific findings observed in the dashboard on 28 November 2026.

## Design considerations

Cloudflare services have been used for specific operational purposes rather than as a replacement for TSAP's static-site architecture. The main website remains a Git-based static site, while Cloudflare services provide additional hosting, a serverless presentation layer, and experimental search infrastructure where useful.

The project's reasons for choosing a service should be documented only where they can be supported by the implementation or a recorded decision. Where the historical reason for a choice is not established, it should remain undocumented rather than be inferred retrospectively.

## Maintenance record

This page should be updated when a Cloudflare service is introduced, substantially reconfigured, retired, or replaced. Entries should distinguish current use from experiments and past use, and should record the service's role, relevant public endpoints, dependencies, limitations, and documented reasons for selection where known.

{% include navbox-tsap.html %}
