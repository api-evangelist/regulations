---
name: New Jersey Data Broker Law
kind: bill
status: passed
status_as_of: "2026-12-30"
last_action: "2026-12-17: passed the Assembly (46-22) and the Senate (36-3), substituted for S5045; awaiting the Governor"
phases:
- date: "2026-12-03"
  what: "A5828 introduced"
- date: "2026-12-17"
  what: "passed both houses"
- date: "2027-07-01"
  what: "sensitive-data sale consent rule (section 7) becomes operative, if enacted"
source_ids:
- us-nj-222-a5828
- us-nj-222-s5045
status_basis: "Open States NJ 222 A5828 actions; bill text A5828 ACS (adopted 2026-12-14), pub.njleg.state.nj.us"
jurisdiction: United States (New Jersey)
scope: sectoral
countries:
- united-states
regions:
- north-america
industries:
- data-brokers
- advertising
slug: new-jersey-data-broker-law
title: New Jersey data broker and personal data bill (A5828)
description: New Jersey's A5828 rewrites the state's 2026 data broker law. Brokers and data
  collectors that sell New Jersey residents' data register every year for a flat $5,000. Selling
  sensitive data needs explicit opt-in consent from 1 July 2027. The state must build a free
  deletion and opt-out service, and registered companies must check it at least every 45 days. It
  passed both houses on 17 December 2026 and awaits the Governor.
tags:
- Privacy
- Data Brokers
- Consent
- Data Deletion
- United States
- Bill
common:
- type: Legislation
  url: https://pub.njleg.state.nj.us/Bills/2026/A6000/5828_U1.HTM
url: https://openstates.org/nj/bills/222/A5828/
yearCreated: 2026
alternativeNames:
- A5828
- S5045
- P.L.2026, c.25 amendments
---

**A5828** amends two New Jersey laws: the state's comprehensive privacy law (P.L.2023, c.266, covered under [US state comprehensive privacy laws](https://regulations.apievangelist.com/store/us-state-comprehensive-privacy-laws/)) and its data broker law (P.L.2026, c.25). It passed both houses on 17 December 2026. New Jersey's Governor has 45 days to act, so it is a bill until signed.

What it does:

  * **Registration for a flat fee** - Every data broker and *data collector* that sells or licenses New Jersey consumers' personal data registers each year with the Division of Consumer Affairs and pays $5,000. This replaces a fee that scaled with the number of consumers.
  * **Opt-in consent to sell sensitive data** - A data collector may not sell or license sensitive data without explicit prior consent, given by an affirmative act. Revoking consent must be as easy as giving it. This applies from 1 July 2027.
  * **A state deletion and opt-out mechanism** - Within two years the Division must run a free service. Consumers use it to ask every broker to delete their data, or every collector to stop selling it, and can exclude individual companies.
  * **A 45-day pull** - Registered companies must check that mechanism at least every 45 days. Brokers must delete within 45 days and pass the deletion on to their service providers. Collectors must stop selling.
  * **Tighter controller duties** - The privacy law's controller obligations (data minimization, security practices, consent for sensitive data, data protection assessments for heightened-risk processing) are restated. The Attorney General can ask to see an assessment.

The act takes effect immediately and applies retroactively to 30 June 2026, apart from the sensitive-data consent rule.

This is California's Delete Act model. A regulator runs one request channel, and every registered broker must poll it on a fixed schedule. For anyone building data APIs, the 45-day pull is the part to plan for. A broker needs an automated integration with a state system and a deletion pipeline that reaches its downstream processors, and that is an API obligation, not a policy page.
