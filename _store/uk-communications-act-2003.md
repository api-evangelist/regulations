---
name: UK Communications Act 2003
kind: statute
status: in-force
status_as_of: "2026-12-18"
status_basis: "checked against https://www.legislation.gov.uk/uksi/2003/1900/data.html, https://legislation.gov.uk/ukpga/2003/21/part/6/crossheading/supplemental/2003-12-29"
effective: "2003-07-25"
jurisdiction: United Kingdom
scope: sectoral
countries:
- united-kingdom
regions:
- united-kingdom-ireland
industries:
- telecommunications
- media
slug: uk-communications-act-2003
title: UK Communications Act 2003 (Ofcom)
description: The Communications Act 2003 established Ofcom as the United Kingdom's converged regulator
  for telecommunications, broadcasting and spectrum. It governs licensing, competition, universal service
  and consumer protection across communications markets, and imposes no obligation on an operator to publish
  network APIs.
tags:
- Telecommunications
- United Kingdom
- Regulation
- Spectrum
common:
- type: Website
  url: https://www.ofcom.org.uk/
- type: Regulator
  url: https://www.legislation.gov.uk/ukpga/2003/21/contents
url: https://www.ofcom.org.uk/
yearCreated: 2003
alternativeNames:
- Communications Act 2003
- Ofcom
- Office of Communications
companyCount: 3
companyCountQuarter: q4-2026
companyCountBasis: uncapped full-corpus read of qualified job corpora, hardened word-boundary matcher,
  needles screened and confirmed against sampled matched text
companyCountSource: insights jobs corpus, via the insights-work regulations vocabulary
precision: 95
precisionGrade: high
precisionBasis:
- 'acronym-shape -5: shortest bare needle is 5 characters, halved — it neither collides nor appears in
  the corpus frequency table'
---

Ofcom's remit is broad and its API relevance is entirely indirect, which is itself the finding.

  * **Converged regulation** - Telecoms, broadcast, post and spectrum under a single regulator.
  * **Competition and access** - Significant market power remedies and wholesale access obligations shape
    carrier-to-carrier terms rather than developer-facing ones.
  * **Consumer protection** - Switching, contract terms and complaint handling.
  * **No API mandate** - Nothing requires network capability to be exposed as a contract.

*The State of Telecom APIs* found the UK the cleanest example of what voluntary standardisation produces: BT/EE,
Virgin Media O2, Three and Vodafone all launched CAMARA KYC Age Verification and Tenure commercially on the same
day in September 2025, reachable through Jersey Telecom and TMT ID — and not one of the four exposes an endpoint of
its own. Four regulated operators, one coordinated launch, zero first-party developer surfaces.
