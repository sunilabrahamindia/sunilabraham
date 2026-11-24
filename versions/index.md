---
layout: default
title: Versions
categories: [Project pages, Versions]
description: "Version history of the Sunil Abraham Project website, documenting updates, milestones, and design improvements."
permalink: /versions/
page_id: TSAP-0009
created: 2025-10-21
---

The **Versions** page documents the release history of the Sunil Abraham Project website. Each entry records structural updates, content milestones, and technical improvements across successive releases, providing a chronological record of the project's evolution.

📚 Older versions are available in the [**Versions Archive 1**](/versions/1/) and [**Versions Archive 2**](/versions/2/).

## Contents
1. [Version 2.1](#version-21)
2. [Version 2.1.1](#version-211)
3. [Version 2.1.2](#version-212)
4. [Version 2.1.3](#version-213)
5. [Version 2.2](#version-22)
6. [Version 2.2.1](#version-221)
7. [Version 2.2.2](#version-222)
8. [Version 2.2.3](#version-223)
9. [Version 2.3](#version-23)
10. [Version 2.3.1](#version-231)
11. [Version 2.3.2](#version-232)
12. [Version 2.4](#version-24)
13. [Version 2.4.1](#version-241)
14. [Version 2.4.2](#version-242)
15. [Version 2.5](#version-25)
16. [Version 2.5.1](#version-251)
17. [Version 2.6](#version-26)
18. [Version 2.7](#version-27)
19. [Version 2.8](#version-28)
20. [Version 2.8.1](#version-281)
21. [Version 2.9](#version-29)
22. [Version 2.9.1](#version-291)

<div align="center" style="width:75%; margin:auto;">
  <img    src="https://github.com/sunilabrahamindia/sunilabraham/blob/main/assets/images/Every%20Sun%20New%20Version%20banner.png?raw=true" 
    alt="Psychedelic poster for The Sunil Abraham Project with large text: 'Every Sun, New Version'" 
    style="width:100%; height:auto; max-width:480px;">
</div>

## Version 2.1

Because Version 2.0 was completed mid-week on 17 June 2026, the weekly report for Sunday, 21 June 2026, was omitted. A new reporting cycle has now begun.

Between 17 June and 27 June 2026, 29 new pages were published.

**GitHub Release**
- Extended the formal release history of The Sunil Abraham Project (TSAP) by creating and publishing the GitHub release for Version 2.0.
- The release is anchored to the historical repository snapshot of 17 June 2026 through the Git tag `v2.0`, providing a stable and verifiable reference point marking the completion of the Version 2.0 development cycle.

**Page ID System**
- Completed the assignment of permanent Page IDs to all eligible production pages.
- Updated the `add_page_ids.py` utility to continue numbering from the highest existing Page ID rather than restarting from the beginning, ensuring that Page IDs remain permanent, are never renumbered, and are never reused.

**Digital Preservation**
- Created a new preservation snapshot of the GitHub repository in [Software Heritage](https://www.softwareheritage.org/) following completion of Version 2.0.
- Updated the [Preservation](/tsap/preservation/) page to document the latest archival snapshot.

**Offline Preservation**
- Initiated the Offline TSAP preservation workflow by creating the first offline backup of the project's Git repository following completion of Version 2.0.
- The repository, including its complete Git history, has been preserved on local storage and uploaded to the public [Google Drive preservation archive](https://drive.google.com/drive/folders/1HM0vSnyA5uZWuHZFYt3zudDawZczGat3).
- Updated the [Preservation](/tsap/preservation/) page to document the new offline preservation workflow.

**Status** ✅ Done  
Completion date: 27 June 2026

## Version 2.1.1

Between 28 June and 4 July 2026, 14 new pages were published.

**Dark Mode**
- Continued the systematic rollout of the TSAP dark mode architecture, making substantial progress across the site.
- Following the transition to a centralised CSS custom properties framework, major layout improvements were completed for the Artificial Intelligence index, the A. M. A. Ayrookuzhiel portal, the Timeline biography, and the Query lookup tool.
- Experimental dark mode has now been enabled site-wide. It follows the user's device preference and may also be toggled manually using the Alt + Shift + D keyboard shortcut.
- Development and ongoing refinements are tracked in [Issue #8](https://github.com/sunilabrahamindia/sunilabraham/issues/8).

**TSAP Incidents**
- Published [Git Repository Storage Inflation Incident (1 July 2026)](/tsap/git-repository-storage-inflation/).
- Published [Git Repository Corruption Recovery (1 July 2026)](/tsap/git-repository-corruption-recovery/).

**Centre for Internet and Society**
- On 4 July 2026, marking the 18th anniversary of the Centre for Internet and Society, published [Centre for Internet and Society: 18th Anniversary](/cis/18/).

**Status** ✅ Done  
Completion date: 4 July 2026

## Version 2.1.2

Between 5 July and 11 July 2026, 12 new pages were published.

**TSAP Status**
- Developed and deployed the first public TSAP Status page. A lightweight monitoring system was built using Google Apps Script to perform hourly checks of selected website resources and record the results in a private Google Sheets spreadsheet. The monitoring data is exposed through a JSON API, while a Cloudflare Worker renders a public, mobile-friendly status page under a custom domain. This provides TSAP with an independent, serverless monitoring system built using free services and establishes a foundation for future additions such as expanded service checks, incident history, and uptime reporting. Please see it [here](https://status.sunilabraham.in/).

**Biographical and Book Articles**
- Started an article on [Rev. Dr. Y. T. Vinayaraj](/vinayaraj/).
- Started work on [*Sacrafanations: Dalit Religion(s): Epistemology, Theology, and Politics*](/amaa/sacrafanations/), edited by Y. T. Vinayaraj.

**A. M. A. Ayrookuzhiel**
- Started [Unfinished Manuscript of A. M. A. Ayrookuzhiel (Working Document)](/amaa/unfinished-manuscript/), a preparatory project to document and explore the possible reconstruction of an unfinished manuscript by Rev. A. M. A. Ayrookuzhiel, tentatively titled *Dalit and Hindu Religious Identity*. The manuscript remained incomplete at the time of his death in 1996 and was intended to explore questions surrounding caste identity and religious identity in India.
- Started work on [*The Dalit Deśiyata: The Kerala Experience in Development and Class Struggle*](/amaa/the-dalit-desiyata/), a 1990 volume edited by Rev. A. M. A. Ayrookuzhiel that brings together perspectives on the experiences of Dalit communities in Kerala in relation to development, class struggle, and wider social, economic, and political conditions.

**Status** ✅ Done  
Completion date: 11 July 2026

## Version 2.1.3

Between 12 and 18 July 2026, 16 new pages were published.

**Pages Index Automation**
- The generation and publication of TSAP's `pages.json` index were successfully automated using GitHub Actions. The workflow now regenerates the index automatically when relevant Markdown content changes, commits updates only when necessary, ignores its own commits to prevent recursive runs, and correctly skips commits when no changes are detected.
- The automation was fully verified when the newly created *Template:Versions* page was automatically added to `pages.json` without manual intervention. The Pages Index documentation was updated accordingly. Further details are available in [GitHub Issue #23](https://github.com/sunilabrahamindia/sunilabraham/issues/23).

**TSAP Monitoring Systems**
- Documented the development and implementation of the [TSAP Status Monitor](/tsap/status-monitoring-system/).
- Started work on the [TSAP Domain Expiry Monitor](/tsap/domain-expiry-monitor/), an automated system that monitors the registration expiry date of TSAP's primary domain. The system periodically retrieves authoritative registration data from the official NIXI RDAP service, detects domain renewals, and sends email reminders as the expiry date approaches.

**A. M. A. Ayrookuzhiel**
- Started the [A. M. A. Ayrookuzhiel Storytelling Project](/amaa/storytelling/), which documents the planning, development, and implementation of accessible storytelling resources based on the writings and ideas of Rev. A. M. A. Ayrookuzhiel.

**TSAP Documentation**
- Created [Linux and Git Commands for TSAP Repository Maintenance](/tsap/linux-git-commands/), documenting commands frequently used in the maintenance and management of the TSAP repository.

**Centre for Internet and Society**
- Following the 18th anniversary of the Centre for Internet and Society (CIS) in July 2026, continued work on documenting the organisation's history between 2008–2019.
- Articles created during this period include [Centre for Internet and Society Section 12A Registration](/cis/12a-registration-2010/) (2010), [Centre for Internet and Society FCRA Registration](/cis/fcra-registration-2012/) (2012), [Centre for Internet and Society FCRA Registration Renewal](/cis/fcra-renewal-2016/) (2016), and [Organisational Policies of the Centre for Internet and Society](/cis/organisational-policies-2019/) (2019).

**Status** ✅ Done  
Completion date: 18 July 2026

## Version 2.2

Between 19 and 25 July 2026, 17 new pages were published.

**Honesty**
- Started documenting [Honesty](/tsap/honesty/) as a core value of The Sunil Abraham Project. The page proposes that honesty is essential to the project and that everyone involved should make every sincere effort to be honest in their work, conduct, and interactions. The page remains under construction.

**Repository Maintenance**
- Added a repository-level `.gitignore` file covering common Python cache files, local virtual environments, environment variable and secret files, Jekyll build output, local Git backups, operating system artefacts, and editor-specific files.
- The `.git-backup/` directory is now explicitly ignored, helping prevent local Git backup data from being accidentally committed to the repository.

**Category System**
- Added optional support for “main article” links on TSAP category pages. Categories can now identify a principal overview page or work through their front matter, displaying a short “The main article for this category is...” notice below the category description and above the alphabetical page listing. The feature was initially implemented for the Swami Anand Thirth category.
- Improved the category system to support custom category permalinks while maintaining compatibility with existing category links. This allows category pages to use shorter, more meaningful URLs without disrupting existing categories or internal navigation.

**Automatic Last Updated Dates**
- Enhanced TSAP's [Automatic Last Updated Dates](/tsap/automatic-last-updated-dates-documentation/) system to prevent non-substantive maintenance changes from appearing as meaningful page updates.
- The system now ignores the repository-wide Page ID migration commit and commits explicitly marked with `[Minor]`, `[Minor edit]`, `[Metadata]`, `[Batch edit]`, or `[Maintenance]`, continuing backwards through Git history to identify the latest substantive edit.
- The updated system was tested across 1,169 Markdown files, verified to produce deterministic output, and manually checked against page history.

**ICANN Documentary Information Disclosure Policy**
- Started documenting the [ICANN Documentary Information Disclosure Policy (DIDP)](/didp/), covering the policy and process, selected requests and responses, and related transparency and accountability resources. The page will serve as the central hub for DIDP-related documentation, research, and archival work on TSAP.

**Status** ✅ Done  
Completion date: 25 July 2026

## Version 2.2.1

Between 26 July and 1 August 2026, 16 new pages were published.

**Category System**
- Fixed a category display issue where unwanted spaces appeared before commas separating category names. The problem was caused by whitespace within inline `<li>` elements and was resolved by placing each `<li><a>...</a></li>` element on a single line without requiring CSS changes.
- Added support for hidden maintenance categories. Pages can now use a `hidden_categories` front matter field so maintenance categories remain part of the site's category system while being omitted from the category list displayed at the bottom of individual pages.
- Introduced automatic population of technical maintenance categories, with the first implementation identifying pages containing embedded YouTube videos.

**Elonnai Hickok**
- Started a biographical article on [Elonnai Hickok](/elonnai/) together with several related articles, primarily documenting blog posts written by Elonnai in 2010.
- The pages are grouped under [Template:Elonnai Hickok](/elonnai/template).

**Centre for Internet and Society**
- Started [Category:CIS-A2K](/categories/cis-a2k/) under the Centre for Internet and Society category. This category will document selected articles relating to the history of CIS-A2K during the period when Sunil Abraham served as Executive Director of the organisation.

**Status** ✅ Done  
Completion date: 1 August 2026

## Version 2.2.2

Between 2 August and 8 August 2026, 20 new pages were published on The Sunil Abraham Project.

**Elonnai Hickok**
- Expanded [Template:Elonnai Hickok](/elonnai/template/) and continued documenting her CIS Blog posts. 12 new pages were published as part of this work during the week.

**Maintenance Categories**
- Started [Maintenance Categories](/category/maintenance-categories/) as a dedicated space for technical tracking, editorial workflows, and other site maintenance tasks.
- The section currently contains 8 maintenance categories.

**Dark Mode**
- Continued the site-wide dark mode audit and implemented a range of page-specific fixes and refinements.
- Further details are documented in [GitHub Issue #8](https://github.com/sunilabrahamindia/sunilabraham/issues/8).

**Status** ✅ Done  
Completion date: 8 August 2026

## Version 2.2.3

Between 9 August and 15 August 2026

- 25 new pages have been published on The Sunil Abraham Project.

**Elonnai Hickok**
- Continued documenting and archiving the works of [Elonnai Hickok](/elonnai/), including [*An Interview with Dr. Ann Cavoukian, Information and Privacy Commissioner, Ontario, Canada*](/elonnai/interview-with-anne-cavoukian/), [*Privacy Perspectives on the 2012–2013 Goa Beach Shack Policy*](/elonnai/privacy-perspectives-on-the-2012-2013-goa-beach-shack-policy/), and [*SCOSTA and UID Comparison Not Valid, Says Finance Committee*](/elonnai/scosta-uid-comparison-invalid/).

**General Maintenance**
- Carried out general fixes and maintenance, including removing the Utilities option from the Top Bar and restoring the first version of the Top Bar.
- The Utility Toolbox has not yet been restored. Progress is being tracked in [GitHub Issue #16](https://github.com/sunilabrahamindia/sunilabraham/issues/16).

**Status** ✅ Done  
Completion date: 15 August 2026

## Version 2.3

From Sunday 16 August 2026 to Saturday 22 August 2026, 11 pages were created. Some of those are—

* **[Draft International Principles on Communications Surveillance and Human Rights](/elonnai/draft-intl-principles-on-communications-surveillance-and-human-rights/)**, created on 17 August 2026 – A 2013 CIS post by Elonnai Hickok outlining the Draft International Principles on Communications Surveillance and Human Rights developed by Privacy International and the Electronic Frontier Foundation, with feedback from CIS and other international participants under the SAFEGUARDS project.
* **[Data Retention in India](/elonnai/data-retention-in-india/)**, created on 17 August 2026 – A 2013 CIS post by Elonnai Hickok examining data retention mandates and practices in India, comparing them with European and US approaches, and presenting findings from RTI requests filed with BSNL and MTNL under the SAFEGUARDS project.
* **[A Comparison of Indian Legislation to Draft International Principles on Surveillance of Communications](/elonnai/comparison-of-indian-legislation-and-draft-principles-on-surveillance-of-communications/)**, created on 18 August 2026 – A 31 January 2013 CIS post by Elonnai Hickok comparing Indian surveillance legislation, including the Indian Telegraph Act and Information Technology Act rules, against the Draft International Principles on Surveillance of Communications developed under the SAFEGUARDS project.
* **[2012: Privacy Highlights in India](/elonnai/2012-privacy-highlights-in-india/)**, created on 19 August 2026 – A February 2013 CIS post by Elonnai Hickok summarising the major privacy developments of 2012 in India, including the Report of Group of Experts on Privacy, the RIM standoff, the Nira Radia controversy, the Centralised Monitoring System, and the UID project.
* **[Surveillance Camp IV: Disproportionate State Surveillance — A Violation of Privacy](/elonnai/disproportionate-state-surveillance-a-violation-of-privacy/)**, created on 20 August 2026 – A February 2013 EFF Deeplinks post co-written by Katitza Rodriguez and Elonnai Hickok, the fourth in a series mapping global surveillance challenges discussed at EFF's State Surveillance and Human Rights Camp in Rio de Janeiro, examining state-mandated identity verification, encryption restrictions, and blanket interception mandates.
* **[Unique Identification Scheme (UID) & National Population Register (NPR), and Governance](/elonnai/uid-and-npr-a-background-note/)**, created on 22 August 2026 – A March 2013 CIS background note by Elonnai Hickok examining the UID and NPR schemes in India, their legal grounding, enrolment processes, adoption by different states, and the differences and controversies between the two projects, prepared under the SAFEGUARDS project.
* **[Draft Human DNA Profiling Bill (April 2012): High Level Concerns](/elonnai/draft-human-dna-profiling-bill-april-2012/)**, created on 22 August 2026 – A March 2013 CIS post by Elonnai Hickok outlining high-level concerns with the April 2012 working draft of the Human DNA Profiling Bill, examining overreaching offence categories, weak access controls, inadequate consent provisions, and missing privacy safeguards, prepared under the SAFEGUARDS project.

* **Time and Date Converter** We created a [Time & Date Converter tool](/tools/timeanddate). We needed such a tool for our meetings and events a few times, so we built an in-house, customised tool. One can also generate a shareable link that carries the date, time, timezone and an optional event name/location, so anyone who opens it immediately sees the time converted into their own timezone. 

**Git activity:** 58 commits.

**GitHub issues created:** 1.
* #28 [Standardise category permalinks to /categories/](https://github.com/sunilabrahamindia/sunilabraham/issues/28), created on 20 August 2026

## Version 2.3.1
From Sunday 23 August 2026 to Saturday 29 August 2026, 18 pages were created.

* **[Open Letter to "Not" Recognize India as Data Secure Nation till Enactment of Privacy Legislation](/elonnai/open-letter-to-not-recognize-india-as-data-secure-nation/)**, created on 23 August 2026 – A June 2013 CIS open letter by Elonnai Hickok urging European Data Protection Commissioners not to recognise India as a data secure nation until it enacts comprehensive privacy legislation, prepared under the SAFEGUARDS project.
* **[More than a Hundred Global Groups Make a Principled Stand against Surveillance](/elonnai/more-than-hundred-global-groups-make-principled-stand-against-surveillance/)**, created on 23 August 2026 – A July 2013 CIS post by Elonnai Hickok announcing the formal launch of the International Principles on the Application of Human Rights to Communications Surveillance, co-signed by over a hundred global organisations and led by Privacy International, Access, and the Electronic Frontier Foundation.
* **[Versions Helper Tool](/versions/helper/)**, created on 24 August 2026 – A helper tool for generating version reports for The Sunil Abraham Project from any selected date range.
* **[Does TSAP Use a Wiki Engine?](/tsap/wiki-engine/)**, created on 24 August 2026 – An explanation of how TSAP is built without a conventional wiki engine, and how Jekyll, Markdown, YAML, Git, GitHub, and custom TSAP scripts provide many wiki-like capabilities.
* **[An Interview with Suresh Ramasubramanian](/elonnai/interview-with-suresh-ramasubramanian/)**, created on 24 August 2026 – A September 2013 CIS interview conducted by Elonnai Hickok with Suresh Ramasubramanian, ICS Quality Representative for IBM SmartCloud, covering cybersecurity, cloud data jurisdiction, encryption, spam regulation, and state-sponsored surveillance malware, prepared under the SAFEGUARDS project.
* **[22 August 2026 Meeting: Methodology and Vision for the Unfinished Manuscript](/amaa/unfinished-manuscript-meeting-2026-08-22/)**, created on 24 August 2026 – Documentation of the 22 August 2026 meeting in which Sunil Abraham discussed the methodology, reconstruction process and broader vision for the unfinished manuscript of A. M. A. Ayrookuzhiel.
* **[A Privacy Meeting with the Federal Trade Commission in New Delhi](/elonnai/privacy-meeting-with-ftc-new-delhi/)**, created on 25 August 2026 – A September 2013 CIS post by Elonnai Hickok recounting a roundtable meeting between the Centre for Internet and Society and Federal Trade Commission officials Betsy Broder and Sarah Schroeder in New Delhi, comparing the US sectoral approach to privacy regulation with emerging frameworks and challenges in India.
* **[Open Letter to Members of the European Parliament of the Civil Liberties, Justice and Home Affairs Committee](/elonnai/open-letter-members-european-parliament-civil-liberties-justice-home-affairs-committee/)**, created on 25 August 2026 – An October 2013 CIS open letter by Elonnai Hickok expressing support for the EU's proposed General Data Protection Regulation, while raising four concerns around purpose limitation, interpretation of broad terms, jurisdictional scope, and foreign intelligence access, sent as part of a joint initiative with Privacy International and other NGOs.
* **[CIS and International Coalition Calls upon Governments to Protect Privacy](/elonnai/cis-and-international-coalition-calls-upon-governments-to-protect-privacy/)**, created on 25 August 2026 – A September 2013 CIS post by Elonnai Hickok reporting on the Centre for Internet and Society's participation in an international coalition presenting the 13 International Principles on the Application of Human Rights to Communications Surveillance at the UN Human Rights Council in Geneva.
* **[An Interview with Jacob Kohnstamm, Dutch Data Protection Authority and Chairman of the Article 29 Working Party](/elonnai/interview-with-jacob-kohnstamm/)**, created on 26 August 2026 – An October 2013 CIS interview with Jacob Kohnstamm, then head of the Dutch Data Protection Authority and Chairman of the Article 29 Working Party, covering the DPA's supervisory powers, funding, organisational structure, and his views on possible privacy legislation and regulatory structures for India.
* **[A. M. A. Ayrookuzhiel — Knowledge Engine](/amaa/search/)**, created on 26 August 2026 – Explore and interact with the writings, research, and archival material of A. M. A. Ayrookuzhiel.
* **[What India Can Learn from the Snowden Revelations](/elonnai/yahoo-october-23-2013-what-india-can-learn-from-snowden-revelations/)**, created on 27 August 2026 – An October 2013 Yahoo op-ed by Elonnai Hickok examining India's legal gaps in surveillance oversight, its response to the Snowden and PRISM revelations, and the case for domestic servers and stronger privacy safeguards.
* **[Seventh Privacy Round-table](/elonnai/report-of-seventh-privacy-round-table/)**, created on 28 August 2026 – A November 2013 CIS report by Elonnai Hickok on the seventh and final Privacy Round-table held in New Delhi, featuring presentations by Jacob Kohnstamm, Chantal Bernier, and Christopher Graham on privacy frameworks in the EU, Canada, and the UK, and discussions on India's Privacy Protection Bill, 2013.
* **[Internet Privacy in India](/elonnai/internet-privacy-in-india/)**, created on 28 August 2026 – A January 2013 CIS knowledge repository article by Elonnai Hickok examining internet privacy in India, covering the changing nature of online personal data, jurisdictional complications, current legal provisions under the IT Act, cyber café surveillance rules, the Report of the Group of Experts on Privacy's nine national privacy principles, and the state of privacy legislation in Indiao.
* **[CIS Supports the UN Resolution on "The Right to Privacy in the Digital Age"](/elonnai/cis-supports-the-un-resolution-on-the-right-to-privacy-in-the-digital-age/)**, created on 28 August 2026 – A November 2013 CIS post by Elonnai Hickok welcoming the UN General Assembly's non-binding resolution on the Right to Privacy in the Digital Age, drafted by Brazil and Germany, and situating it alongside the Necessary and Proportionate principles as a framework for evaluating India's surveillance regime.
* **[UIDAI Practices and the Information Technology Act, Section 43A and Subsequent Rules](/elonnai/uidai-practices-and-the-information-technology-act-section-43a-and-subsequent-rules/)**, created on 29 August 2026 – A February 2014 CIS post by Elonnai Hickok examining UIDAI practices against Section 43A of the Information Technology Act and the Information Technology Reasonable Security Practices and Procedures and Sensitive Personal Data or Information Rules, 2011, using publicly available UIDAI documents and the Aadhaar enrolment form.
* **[GNI Assessment Finds ICT Companies Protect User Privacy and Freedom of Expression](/elonnai/gni-assessment-finds-ict-companies-protect-user-privacy-and-freedom-of-expression/)**, created on 29 August 2026 – A January 2014 CIS post by Elonnai Hickok analysing the Global Network Initiative's Public Report on the Independent Assessment Process for Google, Microsoft, and Yahoo, which found the three companies in compliance with GNI principles on privacy and freedom of expression.
* **[Comparison of Section 35(1) of the Draft Human DNA Profiling Bill and Section 4 of the Identification Act Revised Statute of Canada](/elonnai/comparison-of-section-35-1-of-draft-human-dna-profiling-bill-and-section-4-of-identification-act-revised-statute-of-canada/)**, created on 29 August 2026 – A March 2014 CIS post by Elonnai Hickok comparing section 35(1) of India's Draft Human DNA Profiling Bill with section 4 of Canada's Identification Act, Revised Statute of Canada, and examining best practices for communicating DNA profile information to law enforcement, DNA laboratories, courts, and tribunals.

**Git activity:** 87 commits.

**GitHub issues created:** 6.
* #29 [Status Monitoring System v2](https://github.com/sunilabrahamindia/sunilabraham/issues/29), created on 26 August 2026
* #30 [Implement "main article" links across applicable category pages](https://github.com/sunilabrahamindia/sunilabraham/issues/30), created on 26 August 2026
* #31 [Broken links cleanup — August 2026](https://github.com/sunilabrahamindia/sunilabraham/issues/31), created on 26 August 2026
* #32 [Automate regular Software Heritage archival](https://github.com/sunilabrahamindia/sunilabraham/issues/32), created on 29 August 2026
* #33 [Create short URLs for important content](https://github.com/sunilabrahamindia/sunilabraham/issues/33), created on 29 August 2026
* #34 [Add Alt + Shift + H keyboard shortcut for Home](https://github.com/sunilabrahamindia/sunilabraham/issues/34), created on 29 August 2026

## Version 2.3.2
From Sunday 30 August 2026 to Saturday 5 September 2026, 11 pages were created.

* **[Leaked Privacy Bill: 2014 vs. 2011](/elonnai/leaked-privacy-bill-2014-vs-2011/)**, created on 30 August 2026 – A March 2014 CIS post by Elonnai Hickok comparing the leaked draft Privacy Bill 2014, prepared by the Department of Personnel and Training, against the previously leaked September 2011 Privacy Bill, covering changes to scope, definitions, exceptions, privacy principles, and enforcement mechanisms.
* **[Intermediary Liability Resources](/elonnai/intermediary-liability-resources-2014/)**, created on 30 August 2026 – A CIS resource roundup by Elonnai Hickok collecting reports, papers, and interviews on internet intermediary liability from organisations including CDT, Article 19, WIPO, EFF, the European Commission, GNI, and the Association for Progressive Communications.
* **[Report of the Group of Experts on Privacy vs. The Leaked 2014 Privacy Bill](/elonnai/report-of-group-of-experts-on-privacy-vs-leaked-2014-privacy-bill/)**, created on 31 August 2026 – An April 2014 CIS post by Elonnai Hickok comparing the recommendations of the Justice AP Shah Committee's Report of the Group of Experts on Privacy against the text of the leaked 2014 Privacy Bill, identifying where the Bill incorporates the Report's recommendations and where it departs from them.
* **[Security, Governments, and Data: Technology and Policy](/elonnai/security-governments-and-data-technology-and-policy/)**, created on 1 September 2026 – A January 2015 CIS and Observer Research Foundation conference in New Delhi, with the event post written by Elonnai Hickok, examining the technologies, policies, and practices around cyber security and surveillance in India.
* **[Dalit Kavithakal: Oru Padanam](/amaa/dalit-kavithakal/)**, created on 2 September 2026 – A Malayalam-language book by Paul Chirakkarodu, M. Sathyaprakasham and Athanasius Mathen Abraham Ayrookuzhiel, published by Christian Literature Society in Tiruvalla in 1992.
* **[Authority Control: Elonnai Hickok](/elonnai/authority-control/)**, created on 3 September 2026 – Authority control identifiers, bibliographic records, scholarly profiles, archival references, and related metadata associated with Elonnai Hickok.
* **[Dalit Sahityam](/amaa/dalit-sahityam/)**, created on 3 September 2026 – A Malayalam-language book by Paul Chirakkarod and Athanasius Mathen Abraham Ayrookuzhiel, published in Tiruvalla in 1995.
* **[Religion, Culture and Power (Editorial)](/amaa/religion-culture-and-power-editorial-1985-03/)**, created on 4 September 2026 – An editorial by A. M. Abraham Ayrookuzhiel on religion, culture and power, published in Religion and Society, Vol. 32, No. 1, March 1985.
* **[The Witness](/tito/witness/)**, created on 5 September 2026 – A visual meditation on the Witness — awareness that remains still while the cosmos moves.
* **[Category:TSAP Exhibition](/categories/tsap-exhibition/)**, created on 5 September 2026 – Visual, artistic, and contemplative works presented as part of The Sunil Abraham Project's exhibition space.
* **[Category:Tito Dutta](/categories/tito-dutta/)**, created on 5 September 2026 – Content related to Tito Dutta (Zone) on The Sunil Abraham Project, including ideas, plans, analysis, commentaries, and other related work.

**Git activity:** 81 commits.

**GitHub issues created:** 5.
* #35 [Bulletin 5.1 — Preparatory Bulletin](https://github.com/sunilabrahamindia/sunilabraham/issues/35), created on 2 September 2026
* #36 [Create Dalit Kavithakal: Oru Padanam (Dalit Poems: A Study) article](https://github.com/sunilabrahamindia/sunilabraham/issues/36), created on 2 September 2026
* #37 [Create Dalit Sahityam (Dalit Literature) book article](https://github.com/sunilabrahamindia/sunilabraham/issues/37), created on 3 September 2026
* #38 [Mapping and Documentation of Recently Scanned Essays of A. M. A. Ayrookuzhiel](https://github.com/sunilabrahamindia/sunilabraham/issues/38), created on 4 September 2026
* #39 [Create Google Apps Script to monitor repository size](https://github.com/sunilabrahamindia/sunilabraham/issues/39), created on 4 September 2026

## Version 2.4

From Sunday 6 September 2026 to Saturday 12 September 2026, 25 pages were created.

* **[Simulation #1](/tito/s1/)**, created on 6 September 2026 – An artificial-life experiment exploring autonomous organisms, ecology, evolution, resource competition, and emergent behaviour.
* **[TSPA](/tspa/)**, created on 7 September 2026 – An original comic strip on The Sunil Abraham Project, started by Tito Dutta.
* **[TSPA #0003](/tspa/0003/)**, created on 8 September 2026 – TSPA #0003, the third comic strip in the TSPA series.
* **[TSPA #0002](/tspa/0002/)**, created on 8 September 2026 – TSPA #0002, the second comic strip in the TSPA series.
* **[TSPA #0001](/tspa/0001/)**, created on 8 September 2026 – TSPA #0001, the first comic strip in the TSPA series.
* **[Featured Cartoon (Documentation)](/tsap/featured-cartoon-documentation/)**, created on 8 September 2026 – A permanent record of cartoons featured in the 'Featured cartoon' section on the TSAP home page, with the dates they were displayed.
* **[Category:TSPA](/categories/tspa/)**, created on 8 September 2026 – Original comic strips published as TSPA, a rearrangement of TSAP, the short form of The Sunil Abraham Project.
* **[Template:TSPA](/tspa/template/)**, created on 9 September 2026 – Navigational template linking the TSPA comic strips.
* **[TSPA #0009](/tspa/0009/)**, created on 9 September 2026 – TSPA #0009, a Bangla comic strip about food, gifts and choosing what to accept.
* **[TSPA #0008](/tspa/0008/)**, created on 9 September 2026 – TSPA #0008, a comic strip about the limitations of sound-based communication.
* **[TSPA #0007](/tspa/0007/)**, created on 9 September 2026 – TSPA #0007, a comic strip about staying up late after taking a phone to set an alarm.
* **[TSPA #0006](/tspa/0006/)**, created on 9 September 2026 – TSPA #0006, a Bangla comic strip about overthinking.
* **[TSPA #0005](/tspa/0005/)**, created on 9 September 2026 – TSPA #0005, the fifth comic strip in the TSPA series.
* **[TSPA #0004](/tspa/0004/)**, created on 9 September 2026 – TSPA #0004, the fourth comic strip in the TSPA series.
* **[TSPA #0010](/tspa/0010/)**, created on 10 September 2026 – TSPA #0010, a Hindi comic strip about Ti replacing solitude with Cha.
* **[Category:TSPA Hindi](/categories/tspa-hi/)**, created on 10 September 2026 – Hindi-language comic strips published as TSPA.
* **[Category:TSPA English](/categories/tspa-en/)**, created on 10 September 2026 – English-language comic strips published as TSPA.
* **[Category:TSPA Bengali](/categories/tspa-bn/)**, created on 10 September 2026 – Bengali-language comic strips published as TSPA.
* **[TSPA #0011](/tspa/0011/)**, created on 11 September 2026 – TSPA #0011, a Bangla comic strip about singing, AI tools and learning.
* **[Template:TSAP](/tsap/template/)**, created on 11 September 2026 – Navigational template linking the documentation, policies, systems, and other core pages of The Sunil Abraham Project.
* **[TSAP Priorities](/tsap/priorities/)**, created on 11 September 2026 – The current priorities of The Sunil Abraham Project and the areas that guide its development and work.
* **[Why We May Need to Anthropomorphise Artificial Intelligence — A Viewpoint](/tito/anthropomorphisation-of-artificial-intelligence/)**, created on 11 September 2026 – A personal viewpoint on anthropomorphisation as a cognitive interface for humans working with artificial intelligence.
* **[Category:Essays by Tito Dutta](/categories/essays-by-tito-dutta/)**, created on 11 September 2026 – Essays written by Tito Dutta, documented under The Sunil Abraham Project.
* **[TSPA #0013](/tspa/0013/)**, created on 12 September 2026 – TSPA #0013, a comic strip introducing To and Mo as alter egos of Ti and Mi.
* **[TSPA #0012](/tspa/0012/)**, created on 12 September 2026 – TSPA #0012, a comic strip about preaching open source while using proprietary technology.

**Git activity:** 218 commits.

**GitHub issues created:** 2.
* #40 [TSPA (Comic) — media storage management and future migration](https://github.com/sunilabrahamindia/sunilabraham/issues/40), created on 8 September 2026
* #41 [Check discrepancy between Jekyll page count and pages.json](https://github.com/sunilabrahamindia/sunilabraham/issues/41), created on 9 September 2026

## Version 2.4.1

From Sunday 13 September 2026 to Saturday 19 September 2026, 10 pages were created.

* **[New Words](/tito/new-words/)**, created on 13 September 2026 – New words and phrases coined by Tito Dutta to describe ideas, behaviours, relationships, and experiences that may benefit from having a name.
* **[No Shouting](/tito/noshout/)**, created on 14 September 2026 – A proposed No Shouting Zone for The Sunil Abraham Project (TSAP).
* **[Security and Surveillance – Optimizing Security while Safeguarding Human Rights](/elonnai/security-and-surveillance-optimizing-security-while-safeguarding-human-rights/)**, created on 14 September 2026 – A January 2015 CIS blog post by Elonnai Hickok recapping a talk held by the Centre for Internet and Society on 19 December 2014, discussing surveillance, interception, security, oversight, and regulation in India as part of a joint CIS and Privacy International research project.
* **[The Centre for Internet and Society joins Worldwide Campaign to Discover Depth of GCHQ's Illegal Spying](/elonnai/cis-joins-worldwide-campaign-to-discover-depth-of-gchq-illegal-spying/)**, created on 15 September 2026 – A February 2015 CIS blog post by Elonnai Hickok announcing CIS's participation in an international Privacy International campaign allowing people around the world to ask whether their communications were unlawfully shared from the NSA with GCHQ before December 2014.
* **[TSPA #0014](/tspa/0014/)**, created on 16 September 2026 – TSPA #0014, a comic strip about UPI payments and Merchant Discount Rates.
* **[Aadhaar Number vs the Social Security Number](/elonnai/aadhaar-number-vs-social-security-number/)**, created on 16 September 2026 – A July 2015 CIS blog post by Elonnai Hickok comparing India's Aadhaar number with the United States Social Security Number across governance, purpose, applicability, storage, verification, and enrolment, prompted by reports of a pilot to enrol children for Aadhaar numbers at birth.
* **[Comparison of the Human DNA Profiling Bill 2012 with: CIS Recommendations, Sub-Committee Recommendations, Expert Committee Recommendations, and the Human DNA Profiling Bill 2015](/elonnai/comparison-of-human-dna-profiling-bill-2012-vs-recommendations-and-2015-bill/)**, created on 17 September 2026 – An August 2015 CIS blog post by Elonnai Hickok comparing the Human DNA Profiling Bill 2012 against the 2015 Bill, CIS's own recommendations, the Sub-Committee's recommendations, and the Expert Committee's recommendations, chapter by chapter.
* **[Forum For Protection and Promotion of Lawful Unsafety](/ffpplu/)**, created on 18 September 2026 – A proposed forum conceived by Sunil Abraham to explore lawful unsafety and critique the emerging human right to safety.
* **[Talking to an AI: Guide to Voice-Based Information Processing](/tsap/talking-to-an-ai/)**, created on 19 September 2026 – Guidance on communicating with AI and large language models through voice for information recording and processing, including clarity, structure, context, and human verification.
* **[On Equity (Social)](/tito/on-equity/)**, created on 19 September 2026 – A personal reflection on Social equity, its practice, and the gap between preaching equity and actually practising it.

**Git activity:** 64 commits.

**GitHub issues created:** 1.
* #43 [Separate subcategories from pages in category listings](https://github.com/sunilabrahamindia/sunilabraham/issues/43), created on 14 September 2026


## Version 2.4.2

From Saturday 19 September 2026 to Saturday 26 September 2026, 9 pages were created.

* **[Talking to an AI: Guide to Voice-Based Information Processing](/tsap/talking-to-an-ai/)**, created on 19 September 2026 – Guidance on communicating with AI and large language models through voice for information recording and processing, including clarity, structure, context, and human verification.
* **[On Equity (Social)](/tito/on-equity/)**, created on 19 September 2026 – A personal reflection on Social equity, its practice, and the gap between preaching equity and actually practising it.
* **[A Review of the Policy Debate around Big Data and Internet of Things](/elonnai/review-of-policy-debate-around-big-data-and-internet-of-things/)**, created on 20 September 2026 – An August 2015 CIS blog post by Elonnai Hickok reviewing how regulators and experts across jurisdictions, including the US FTC, the Article 29 Working Party, the European Commission, and the European Data Protection Supervisor, are responding to Big Data and the Internet of Things from a policy perspective.
* **[Big Data and the Information Technology (Reasonable Security Practices and Procedures and Sensitive Personal Data or Information) Rules 2011](/elonnai/big-data-and-information-technology-rules-2011/)**, created on 21 September 2026 – An August 2015 CIS blog post by Elonnai Hickok examining how Big Data practices strain the provisions of India's 2011 IT Rules on reasonable security practices and sensitive personal data, covering scope, consent, notice, access, purpose limitation, security, and remedy.
* **[High Level Comparison and Analysis of the Use and Regulation of DNA Based Technology Bill 2017](/elonnai/high-level-comparison-dna-based-technology-bill-2017/)**, created on 22 September 2026 – An August 2017 CIS blog post by Elonnai Hickok comparing the Law Commission's Use and Regulation of DNA Based Technology Bill 2017 against the 2015 DNA Profiling Bill, calling out positive changes, remaining issues, and missing safeguards, and tracking incorporation of CIS's Expert Committee recommendations.
* **[Religion and Society](/articles/religion-and-society/)**, created on 23 September 2026 – An encyclopaedic overview of Religion and Society, the journal associated with the Christian Institute for the Study of Religion and Society (CISRS), its history, themes, contributors and significance in Indian religious and social studies.
* **[Category:Christian Institute for the Study of Religion and Society](/categories/cisrs/)**, created on 24 September 2026 – Articles related to the Christian Institute for the Study of Religion and Society (CISRS), including its history, research, publications, intellectual contributions, and associated people and institutions.
* **[Asian Trading Corporation](/articles/asian-trading-corporation/)**, created on 25 September 2026 – An overview of Asian Trading Corporation, an Indian publishing organisation established in Bombay in 1946 and later based in Bengaluru.
* **[Indian Society for Promoting Christian Knowledge](/articles/ispck/)**, created on 26 September 2026 – An overview of the Indian Society for Promoting Christian Knowledge (ISPCK), an Indian publishing and communications organisation whose history dates to 1710.

**Git activity:** 80 commits.

**GitHub issues created:** 6.
* #44 [ISBN Registration for Essays on Dalits, Religion and Liberation II](https://github.com/sunilabrahamindia/sunilabraham/issues/44), created on 21 September 2026
* #45 [Expand and improve the CISRS article](https://github.com/sunilabrahamindia/sunilabraham/issues/45), created on 21 September 2026
* #46 [Create Religion and Society journal article](https://github.com/sunilabrahamindia/sunilabraham/issues/46), created on 22 September 2026
* #47 [Create Authority Control page for Dr. Y. T. Vinayaraj](https://github.com/sunilabrahamindia/sunilabraham/issues/47), created on 22 September 2026
* #48 [Create invitation poster for A. M. A. Ayrookuzhiel 30th Death Anniversary Commemoration](https://github.com/sunilabrahamindia/sunilabraham/issues/48), created on 25 September 2026
* #49 [Create "Religion and Society: The First Twenty-Five Years, 1953–1978" article](https://github.com/sunilabrahamindia/sunilabraham/issues/49), created on 25 September 2026



## Version 2.5

From Sunday 27 September 2026 to Saturday 3 October 2026, 7 pages were created.

**TSAP Year One**
- On 2 October 2026, The Sunil Abraham Project completed its first year. The project began on 2 October 2025, marking the completion of its first full year of development, documentation, preservation, and publication.
- Published the [TSAP Year One GitHub Release](https://github.com/sunilabrahamindia/sunilabraham/releases/tag/year-one), marking the completion of the first year of the project.
- The Year One release records the project as having grown from an initial documentation effort into a substantial, continuously maintained digital archive covering publications, media, people, organisations, projects, events, and related material.
- During its first year, TSAP published more than 1,300 pages, established structured categories, clusters, portals, templates, and navigation systems, reached Version 1.0 and Version 2.0, introduced permanent Page IDs and the generated `pages.json` index, developed retrieval and maintenance tools, strengthened digital preservation, improved accessibility and mobile presentation, and expanded its original creative work through TSPA comics.

**A. M. A. Ayrookuzhiel**
- Created the [Invitation: A. M. A. Ayrookuzhiel: 30th Death Anniversary Commemoration](/amaa/30-invitation/) page on 27 September 2026, documenting the invitation for the 30th Death Anniversary Commemoration to be held on 29 November 2026 in Bengaluru.

**TSPA**
- Created [TSPA #0015](/tspa/0015/) on 28 September 2026, a Bangla comic strip about unwanted phone calls and social expectations.

**Religion and Society**
- Created [Religion and Society: The First Twenty-Five Years, 1953–1978](/articles/religion-and-society-first-twenty-five-years/) on 29 September 2026, an overview of the 1982 retrospective volume edited by Richard W. Taylor.

**Y. T. Vinayaraj**
- Created [Passion for the Real: Political Theology and the Postsecular](/articles/passion-for-the-real/) on 30 September 2026, documenting the 2025 book by Y. T. Vinayaraj.
- Created [Category:Y. T. Vinayaraj](/categories/vinayaraj/) on 1 October 2026 for articles and books related to Rev. Dr. Y. T. Vinayaraj, including his biography, writings, and editorial work.

**Open Letters**
- Created [Category:Open Letters](/categories/open-letters/) on 2 October 2026 for open letters and public letters preserved in The Sunil Abraham Project.

**Internet and Free Knowledge in India**
- Created [Internet and Free Knowledge in India](/ifki/) on 3 October 2026 as a new TSAP project documenting books, publications, people, organisations, projects, and developments relating to the history of the Internet and free knowledge in India.

**Git activity:** 83 commits.

**GitHub issues created:** 1.
* #50 [Create IFKI project page](https://github.com/sunilabrahamindia/sunilabraham/issues/50), created on 3 October 2026
**Status** ✅ Done  
Completion date: 3 October 2026



## Version 2.5.1

From Sunday 4 October 2026 to Saturday 10 October 2026, 16 pages were created.

* **[TSPA #0017](/tspa/0017/)**, created on 4 October 2026 – TSPA #0017, a wordless TSPA comic showing Ti's increasingly focused gaze as the moonlit night changes dramatically.
* **[TSPA #0016](/tspa/0016/)**, created on 4 October 2026 – TSPA #0016, a wordless TSPA comic built around Ti's changing expressions and a central moonlit scene.
* **[Sunil Abraham's Reddit Ask Me Anything (2013)](/sunil/reddit-ama-2013/)**, created on 4 October 2026 – A topic-wise account of a Reddit AMA held on 2 January 2013 covering Aadhaar, privacy, Internet governance, censorship, free and open-source software, accessibility, open data, and the work of the Centre for Internet and Society.
* **[Category:TSPA Silent](/categories/tspa-silent/)**, created on 4 October 2026 – Wordless comic strips published as TSPA.
* **[TSPA #0018](/tspa/0018/)**, created on 5 October 2026 – TSPA #0018, a wordless TSPA comic contrasting construction and destruction through Ti and To.
* **[TSPA #0019](/tspa/0019/)**, created on 6 October 2026 – TSPA #0019, a wordless TSPA comic about releasing the chatter of the mind into the stillness of a lakeside.
* **[Images of People](/tsap/images-of-people/)**, created on 6 October 2026 – An editorial approach to the use of AI-generated and AI-altered images of people in The Sunil Abraham Project (TSAP).
* **[Authority Control: Y. T. Vinayaraj](/authority-control/vinayaraj/)**, created on 6 October 2026 – Authority control identifiers, bibliographic records, scholarly profiles, institutional references, and related metadata associated with Rev. Dr. Y. T. Vinayaraj.
* **[Year One Lookback](/versions/year-one/)**, created on 7 October 2026 – A look back at the first year of The Sunil Abraham Project, from 2 October 2025 to 2 October 2026.
* **[Category:Pages with references](/categories/pages-with-references/)**, created on 8 October 2026 – Maintenance category for pages containing a References or Reference section.
* **[Religion and Justice](/articles/religion-and-justice/)**, created on 8 October 2026 – A 2022 edited volume by Y. T. Vinayaraj, published by the Christian Institute for the Study of Religion and Society (CISRS), examining religion and justice in relation to theology, ethics and public life.
* **[TSPA #0021](/tspa/0021/)**, created on 9 October 2026 – TSPA #0021, a comic about a team discovering the value of deliberate silence before a meeting begins.
* **[TSPA #0020](/tspa/0020/)**, created on 9 October 2026 – TSPA #0020, a comic strip about planning to read many books but never quite getting around to reading them.
* **[Template:Y. T. Vinayaraj](/articles/vinayaraj-template/)**, created on 9 October 2026 – Navigational template linking books and other works by Y. T. Vinayaraj.
* **[Dalit Theology after Continental Philosophy](/articles/dalit-theology-after-continental-philosophy/)**, created on 9 October 2026 – A 2016 book by Y. T. Vinayaraj examining Dalit theology through postcolonial theory and Continental philosophy.
* **[A Radical Theology for the Present: The New Materialist Turn](/articles/a-radical-theology-for-the-present/)**, created on 10 October 2026 – A 2026 book by Y. T. Vinayaraj on theology and the new materialist turn.

**Git activity:** 123 commits.

**GitHub issues created:** 1.
* #51 [Audit and refine 'Pages with references' maintenance category](https://github.com/sunilabrahamindia/sunilabraham/issues/51), created on 8 October 2026

**Status** ✅ Done  
Completion date: 10 October 2026



## Version 2.6

From Sunday 11 October 2026 to Saturday 17 October 2026, 19 pages were created.

* **[TSPA #0023](/tspa/0023/)**, created on 11 October 2026 – TSPA #0023, a conversation between Ti and Mi about silence, the weight of thoughts, and a day spent thinking.
* **[TSPA #0022](/tspa/0022/)**, created on 11 October 2026 – TSPA #0022, a wordless comic about the mental weight of thoughts and the lightness that comes with letting them go.
* **[Currently Reading (Tito Dutta)](/tito/reading/)**, created on 11 October 2026 – A personal reading log documenting books being read and books completed.
* **[TSPA #0025](/tspa/0025/)**, created on 12 October 2026 – TSPA #0025 is a wordless comic of Ti counting on his fingers while holding a mala, evoking rhythmic repetition and focused attention.
* **[TSPA #0024](/tspa/0024/)**, created on 12 October 2026 – TSPA #0024, a comic about receiving gratitude for helping others and discovering that thanks cannot pay for life's necessities.
* **[The Mind](/tito/mind/)**, created on 12 October 2026 – A visual exploration of the human mind through anatomical imagery and artistic representations of thoughts.
* **[Category:Pages needing regular archiving](/categories/pages-needing-regular-archiving/)**, created on 12 October 2026 – Pages that should be archived periodically to preserve changing content or material that may become unavailable.
* **[Hidden Categories and Maintenance Categories](/tsap/hidden-categories/)**, created on 13 October 2026 – Documentation of hidden category assignments and automatically populated maintenance categories in The Sunil Abraham Project.
* **[E-book Export: A. M. A. Ayrookuzhiel](/amaa/30-ebook-export/)**, created on 14 October 2026 – Documentation of the process for creating EPUB and PDF e-books from selected pages of The Sunil Abraham Project using Pandoc.
* **[TSPA #0028](/tspa/0028/)**, created on 15 October 2026 – TSPA #0028, a comic about a farmer praying for rain while Cha asks for water to cool its data centre.
* **[TSPA #0027](/tspa/0027/)**, created on 15 October 2026 – A wordless TSPA comic showing Ti standing in a lush forest and gradually transforming into a tree, as his expression brightens and sunlight and cosmic light fill the scene.
* **[TSPA #0026](/tspa/0026/)**, created on 15 October 2026 – A wordless TSPA comic following Ti and Cha through an abstract, colourful journey of companionship, discovery and shared progress.
* **[Page ID Sequence Gap and Correction (15 October 2026)](/tsap/page-id-sequence-correction/)**, created on 15 October 2026 – Documentation of the missing TSAP-1321 identifier, the investigation into the Page ID sequence, the correction of five existing pages, and the assignment of IDs to ten new pages.
* **[Template:Tito Dutta](/tito/template/)**, created on 15 October 2026 – Navigational template linking Tito Dutta's visual explorations, essays, project initiatives, comics, and logs.
* **[Attendance](/tito/attendance/)**, created on 15 October 2026 – A personal daily attendance record for Tito Dutta, with a calendar showing the days marked present.
* **[Intercessions: Theology, Liturgy, and Politics](/articles/intercessions-theology-liturgy-and-politics/)**, created on 15 October 2026 – A 2015 book by Y. T. Vinayaraj on theology, liturgy and politics.
* **[Church and Empire: Detailing Theological Musings](/articles/church-and-empire-detailing-theological-musings/)**, created on 15 October 2026 – A 2019 book by Y. T. Vinayaraj on church, theology and empire.
* **[Theology after Spivak](/articles/theology-after-spivak/)**, created on 16 October 2026 – A 2016 book by Y. T. Vinayaraj on Spivak and Indian theological discourse.
* **[TSPA #0029](/tspa/0029/)**, created on 17 October 2026 – TSPA #0029, a Bengali comic strip about Ti and Mi arguing before choosing to sit quietly together.

**Git activity:** 220 commits.

**GitHub issues created:** 4.
* #52 [Recent Changes page improvement](https://github.com/sunilabrahamindia/sunilabraham/issues/52), created on 11 October 2026
* #53 [Create maintenance categories for archiving, generated content, and similar page types](https://github.com/sunilabrahamindia/sunilabraham/issues/53), created on 12 October 2026
* #54 [Fix inconsistent image enlargement and GLightbox behaviour across the site](https://github.com/sunilabrahamindia/sunilabraham/issues/54), created on 15 October 2026
* #55 [Add Alt + Shift + R keyboard shortcut for Recent Changes](https://github.com/sunilabrahamindia/sunilabraham/issues/55), created on 15 October 2026

## Version 2.7

From Sunday 18 October 2026 to Saturday 24 October 2026, 14 pages were created.

* **[Simulation #2: Ant Mill](/tito/s2/)**, created on 18 October 2026 – An interactive agent-based experiment exploring ant trail-following, pheromone feedback, food sources and the emergence of circular movement.
* **[Political Theology in Transition](/articles/political-theology-in-transition/)**, created on 18 October 2026 – A 2020 book by Y. T. Vinayaraj on political theology, sovereignty, liberation theology and new materialism.
* **[Simulation (Documentation)](/tsap/simulation-documentation/)**, created on 19 October 2026 – Documentation of the background, design, development history, revisions, and future possibilities of the three simulations in The Sunil Abraham Project.
* **[FOSS and Internet Openness: Jobs and Opportunities](/tsap/foss-opportunities-guide/)**, created on 19 October 2026 – A focused guide to selected job, fellowship, mentorship and paid contribution sources in free and open-source software, open knowledge, Internet freedom and public-interest technology.
* **[Simulation #3: Internet Governance in a Crisis](/tito/s3/)**, created on 19 October 2026 – An interactive, fictional internet governance negotiation about a government content restriction request, platform response, rights, technical risks and accountability.
* **[Research Funding and Grants: Open Technology and Public-Interest Work](/tsap/research-funding-guide/)**, created on 20 October 2026 – A selective guide to research grants, open-source funding, digital-rights support, Wikimedia funding and relevant fellowships for open technology and public-interest work.
* **[Category:Books by Y. T. Vinayaraj](/categories/books-by-y-t-vinayaraj/)**, created on 21 October 2026 – Books authored, co-authored, and edited by Rev. Dr. Y. T. Vinayaraj, documented under The Sunil Abraham Project.
* **[Reclaiming Manyness: Re-reading M.M. Thomas in the Light of Indian Christian Theologies](/articles/reclaiming-manyness/)**, created on 21 October 2026 – A 2015 edited volume on M. M. Thomas and Indian Christian theologies, edited by P. G. George and Y. T. Vinayaraj.
* **[Faith in the Age of Empire: Christian Doctrines in a Postcolonial Sensibility](/articles/faith-in-the-age-of-empire/)**, created on 21 October 2026 – A 2020 book by Y. T. Vinayaraj reconsidering Christian doctrines through postcolonial sensibility.
* **[Known Issues](/tsap/known-issues/)**, created on 22 October 2026 – A record of known issues, limitations, improvements and modifications requiring attention on The Sunil Abraham Project (TSAP).
* **[The Tragedy of the Cognitive Commons: How AI Could Disrupt the Regeneration of Professional Expertise](/tito/tragedy-of-the-cognitive-commons/)**, created on 23 October 2026 – An overview of Nolan Lovett's conceptual paper on artificial intelligence, professional expertise and the renewal of professional knowledge.
* **[Vibodh Parthasarathi](/vibodh/)**, created on 24 October 2026 – Biography of Vibodh Parthasarathi, Indian academic and researcher in media policy, media governance, communication studies and the digital media economy.
* **[Indian Website Certificate Expiry Monitor](/tools/india-certificate-expiry/)**, created on 24 October 2026 – An independent public dashboard tracking TLS certificate expiry for selected important Indian websites.
* **[Empire, Multitude and the Church: Theology after Hardt and Negri](/articles/empire-multitude-and-the-church/)**, created on 24 October 2026 – A 2017 book by Y. T. Vinayaraj on political theology, empire, the church and the idea of the multitude.

**Git activity:** 188 commits.

**GitHub issues created:** 1.
* #56 [Exclude the Categories index from its own category list](https://github.com/sunilabrahamindia/sunilabraham/issues/56), created on 21 October 2026



## Version 2.8

From Sunday 25 October 2026 to Saturday 31 October 2026, 14 pages were created.

* **[Re-imagining Reformation: Essays in Honor of P. G. George](/articles/re-imagining-reformation/)**, created on 25 October 2026 – A collected volume honouring P. G. George, co-edited by Y. T. Vinayaraj, Dexter Maben and Woba James.
* **[Re-visiting the Other: Discourses on Postmodern Theology](/articles/re-visiting-the-other/)**, created on 26 October 2026 – A book by Y. T. Vinayaraj exploring postmodern theology, the Other and Christian mission.
* **[Saral Kumar Chatterji](/saral/)**, created on 27 October 2026 – A biography of Saral Kumar Chatterji, theologian and social thinker who directed the Christian Institute for the Study of Religion and Society from 1976 to 2002.
* **[K. C. Abraham](/kcabraham/)**, created on 27 October 2026 – A biography of Rev. Dr. Kuruvilla Cherukara Abraham, an Indian theologian, educator and ecumenical leader known for his contributions to liberation theology, mission and social justice.
* **[Religion: A Way of Salvation or an Ideology of Oppression?](/amaa/religion-way-salvation-ideology-oppression/)**, created on 27 October 2026 – An empirical study by A. M. A. Ayrookuzhiel of Hindu village religion in Sarjapura Hobli, examining how land, caste, worship, festivals and rites of passage reproduce social power and exclusion.
* **[Full Text: Religion: A Way of Salvation or an Ideology of Oppression?](/amaa/religion-way-salvation-ideology-oppression-full-text/)**, created on 27 October 2026 – A full-text transcription of A. M. Abraham Ayrookuzhiel's 'Religion: A Way of Salvation or an Ideology of Oppression? The Power Dimensions of Hindu Village Religion - An Empirical Study', published in *Religion and Society*, Vol. XXXII, No. 1, March 1985.
* **[The Living Hindu Popular Religious Consciousness and Some Reflections on It in the Context of Hindu-Christian Dialogue](/amaa/living-hindu-popular-religious-consciousness/)**, created on 27 October 2026 – A. M. A. Ayrookuzhiel's study of popular Hindu religious consciousness in Chirakkal, Kerala, reflecting on Hindu-Christian dialogue, religious experience, moral values, ritual and changing understandings of the sacred.
* **[Full Text: The Living Hindu Popular Religious Consciousness and Some Reflections on It in the Context of Hindu-Christian Dialogue](/amaa/living-hindu-popular-religious-consciousness-full-text/)**, created on 27 October 2026 – A full-text transcription of A. M. Abraham Ayrookuzhiel's essay on popular Hindu religious consciousness and Hindu-Christian dialogue, published in *Religion and Society*, Vol. XXVI, No. 1, March 1979.
* **[TSAP Plan 2027](/tsap/2027/)**, created on 28 October 2026 – The Sunil Abraham Project's development priorities and planned work for 2027.
* **[Artificial Intelligence as Aid or Appliance](/ai/appliance/)**, created on 28 October 2026 – An examination of artificial intelligence as assistive technology and its role in preserving productive friction.
* **[Re-imagining Dalit Theology: Postmodern Readings](/articles/re-imagining-dalit-theology/)**, created on 29 October 2026 – Y. T. Vinayaraj's 2008 book on Dalit theology and postmodern thought, considered through academic citations and related scholarship.
* **[Currently Watching (Tito Dutta)](/tito/watching/)**, created on 30 October 2026 – A personal viewing log recording films and series watched or currently being watched.
* **[Towards a Dalit Theology](/articles/towards-a-dalit-theology/)**, created on 30 October 2026 – An overview of the 1988 edited volume *Towards a Dalit Theology*, its origins in a 1986 all-India consultation, its contributors and its place in the emergence of Dalit theology.
* **[Cloudflare Services (Documentation)](/tsap/cloudflare/)**, created on 31 October 2026 – Documentation of the Cloudflare services used by The Sunil Abraham Project (TSAP), including their purposes, implementation and reasons for selection.

**Git activity:** 143 commits.

**GitHub issues created:** 1.
* #57 [Investigate jekyll-redirect-from behaviour on Cloudflare Pages](https://github.com/sunilabrahamindia/sunilabraham/issues/57), created on 31 October 2026




## Version 2.8.1

From Sunday 1 November 2026 to Saturday 7 November 2026, 8 pages were created.

* **[Useful Websites](/tsap/useful-websites/)**, created on 1 November 2026 – An expanding alphabetical directory of useful websites and online tools explored in the course of The Sunil Abraham Project (TSAP).
* **[Repository Size History](/tsap/repository-size/)**, created on 2 November 2026 – A record of daily GitHub repository size measurements, showing changes over time and the latest available figure.
* **[Continuity](/tito/continuity/)**, created on 3 November 2026 – A practical guide to sustaining continuity in The Sunil Abraham Project by locating its records, understanding its workflows and identifying work that remains unfinished.
* **[Platform Capitalism in India](/vibodh/platform-capitalism-in-india/)**, created on 4 November 2026 – A 2020 edited volume exploring platform capitalism in India through digital businesses, media industries, labour, politics and culture.
* **[Local Development Environment Crash During Wayback Archiving (5 November 2026)](/tsap/local-development-crash-wayback-archiving/)**, created on 5 November 2026 – An account of the local development environment crash during a TSAP Wayback Machine archiving session, the repository checks carried out afterwards and the findings that remain unconfirmed.
* **[Print Book Production: Essays on Dalits, Religion and Liberation II](/amaa/30-print-book-production/)**, created on 6 November 2026 – Documentation of the production of the A5 paperback edition of *Essays on Dalits, Religion and Liberation II*, covering Typst typesetting, the print-ready interior PDF and the full-wrap cover.
* **[Category:Vibodh Parthasarathi](/categories/vibodh-parthasarathi/)**, created on 7 November 2026 – A category for articles, publications and notes concerning Vibodh Parthasarathi and his work on media policy, media governance, communication studies, media industries and digital platforms.
* **[Invitation: A. M. Abraham Ayrookuzhiel 30th Death Anniversary Commemoration](/amaa/invitation.svg)**, created on 7 November 2026 – The invitation and programme for the 30th Death Anniversary Commemoration of Rev. A. M. Abraham Ayrookuzhiel, scheduled for 29 November 2026 in Bengaluru.

**Git activity:** 263 commits.

**GitHub issues created:** 1.
* #59 [Align last_modified.yml page selection with pages.json](https://github.com/sunilabrahamindia/sunilabraham/issues/59), created on 5 November 2026


## Version 2.9

From Sunday 8 November 2026 to Saturday 14 November 2026, 7 pages were created.

* **[Template:Vibodh Parthasarathi](/vibodh/template/)**, created on 8 November 2026 – A navigation template connecting the biography and publications of Vibodh Parthasarathi.
* **[OmEconomy](/tito/omeconomy/)**, created on 9 November 2026 – An ongoing mind-mapping exercise exploring an imagined economy where contemplative japa is the only source of income.
* **[TSPA #0030](/tspa/0030/)**, created on 10 November 2026 – A Bengali TSPA comic strip in which Mi looks for Ti in a cluttered study room.
* **[File Extension Coverage Gap in Page Indexing and Page ID Assignment (11 November 2026)](/tsap/file-extension-coverage-page-index-page-ids/)**, created on 11 November 2026 – Documentation of the file-extension coverage gap in the TSAP Pages Index and Page ID assignment scripts, the addition of SVG pages and the introduction of a repository-wide Page ID audit.
* **[Here's Why We Need a Lot More Discussion on India's New DNA Profiling Bill](/elonnai/heres-why-we-need-a-lot-more-discussion-on-indias-new-dna-profiling-bill/)**, created on 12 November 2026 – An August 2017 *Hindustan Times* article by Elonnai Hickok reviewing the proposed DNA Profiling Bill 2017, the improvements it made over earlier drafts and the further safeguards required to protect individual rights and privacy.
* **[Word Frequency Analysis and Subject Index Research: Essays on Dalits, Religion and Liberation II](/amaa/30-print-book-production-index-research/)**, created on 13 November 2026 – Research using word-frequency analysis and manual identification of candidate subjects for the scholarly index of A. M. Abraham Ayrookuzhiel's *Essays on Dalits, Religion and Liberation II*.
* **[Another Step Towards Privacy Law](/elonnai/another-step-towards-privacy-law/)**, created on 14 November 2026 – A *Governance Now* column by Elonnai Hickok comparing the 2012 Group of Experts' report with the 2017 White Paper on an Indian data protection framework.

**Git activity:** 300 commits.

**GitHub issues created:** 2.
* #60 [Add and maintain site-wide LaTeX support with MathJax](https://github.com/sunilabrahamindia/sunilabraham/issues/60), created on 9 November 2026
* #61 [Create TSAP documentation: Displaying a formula](https://github.com/sunilabrahamindia/sunilabraham/issues/61), created on 9 November 2026




## Version 2.9.1

From Sunday 15 November 2026 to Saturday 21 November 2026, 8 pages were created.

* **[GNI-Industry Dialogue Learning Session: Human Rights Impact Assessments and Due Diligence in the ICT Sector](/elonnai/gni-industry-dialogue-learning-session-human-rights-impact-assessments/)**, created on 15 November 2026 – A record of Elonnai Hickok's participation in the Global Network Initiative learning session on human rights impact assessments and due diligence in the ICT sector, held in Washington, D.C., in March 2016.
* **[Editorial Source Audit: Capitalisation and Italicisation of Indic Words in Essays on Dalits, Religion and Liberation II](/amaa/30-editorial-source-audit/)**, created on 15 November 2026 – An essay-by-essay source audit examining the capitalisation and italicisation of Indic words and terms across all nine essays in *Essays on Dalits, Religion and Liberation II*.
* **[Editorial Source Audit: Second Stage — Source Verification for Essays on Dalits, Religion and Liberation II](/amaa/30-editorial-source-audit-second-stage/)**, created on 16 November 2026 – The second stage of the editorial source audit, documenting additional source checks and verification findings, corrections, and the temporary suspension of automatic print builds when essays are edited.
* **[Editorial Source Audit: Third Stage — Heading Consistency and Manual of Style](/amaa/30-editorial-source-audit-third-stage/)**, created on 17 November 2026 – The third stage of the editorial source audit, concentrating on consistent headings, the preparation and application of a manual of style, and associated source-verification work.
* **[Editorial Source Audit: Fourth Stage — Source Editing, Final Checks and Style Review](/amaa/30-editorial-source-audit-fourth-stage/)**, created on 18 November 2026 – The fourth stage of the editorial source audit, documenting pending source editing, checks and balances, style review, and related production tasks.
* **[Editorial Source Audit: Fifth Stage — Remaining Checks and Work Log](/amaa/30-editorial-source-audit-fifth-stage/)**, created on 19 November 2026 – The fifth stage of the editorial source audit, recording outstanding checks, corrections, print-proof reviews, and production verification.
* **[Editorial Source Audit: Sixth Stage — Print Proof and Pagination Review](/amaa/30-editorial-source-audit-sixth-stage/)**, created on 20 November 2026 – The sixth stage of the editorial source audit, covering pagination in the print proof, paragraph and poem leading, and specific production corrections.
* **[Editorial Source Audit: Seventh Stage — Chapter Title and Publication-Note Layout](/amaa/30-editorial-source-audit-seventh-stage/)**, created on 21 November 2026 – The seventh stage of the editorial source audit, documenting chapter-title line balancing, the layout of original-publication labels, and print-build verification.

**Git activity:** 300 commits.

**GitHub issues created:** 2.
* #62 [Set up an Amazon Kindle Direct Publishing (KDP) account for EDRL II](https://github.com/sunilabrahamindia/sunilabraham/issues/62), created on 15 November 2026
* #63 [EDRL-II Print edition: heading hierarchy remains inconsistent](https://github.com/sunilabrahamindia/sunilabraham/issues/63), created on 16 November 2026

**Looking ahead**

Version 3.0 is scheduled for completion on Sunday, 29 November 2026. This is also the date of the [30th Death Anniversary Commemoration of Rev. A. M. A. Ayrookuzhiel](/amaa/30/). The next report, marking the completion of Version 3.0, is expected before Wednesday, 2 December 2026.

{% include versions.html %}