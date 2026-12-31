---
name: US Communications Act
kind: statute
status: in-force
status_as_of: "2026-12-18"
status_basis: "checked against https://www.govinfo.gov/content/pkg/STATUTE-48/pdf/STATUTE-48-Pg1064.pdf, https://www.fcc.gov/sites/default/files/communications-act-1934.pdf"
effective: "1934-06-19"
jurisdiction: United States
scope: sectoral
countries:
- united-states
regions:
- north-america
industries:
- telecommunications
- media
slug: us-communications-act
title: US Communications Act and FCC Authority
description: The Communications Act of 1934, as amended by the Telecommunications Act of 1996, is the
  statutory basis for US telecommunications regulation and the Federal Communications Commission's authority.
  It governs spectrum licensing, carrier obligations, interconnection, universal service and customer
  proprietary network information (CPNI) — and requires no carrier to expose a network API to anybody.
tags:
- Telecommunications
- United States
- Regulation
- Spectrum
- Privacy
common:
- type: Website
  url: https://www.fcc.gov/
- type: Regulator
  url: https://www.fcc.gov/general/rules-regulations-title-47
url: https://www.fcc.gov/
yearCreated: 1934
alternativeNames:
- Communications Act of 1934
- Telecommunications Act of 1996
- FCC
- Federal Communications Commission
- CPNI
companyCount: 92
companyCountQuarter: q4-2026
companyCountBasis: uncapped full-corpus read of qualified job corpora, hardened word-boundary matcher,
  needles screened and confirmed against sampled matched text
companyCountSource: insights jobs corpus, via the insights-work regulations vocabulary
precision: 66
precisionGrade: medium
precisionBasis:
- 'acronym-shape -15: shortest bare needle is 3 characters, halved — it neither collides nor appears in
  the corpus frequency table'
- 'bare-channel -19: 90% of matching companies were reached only on the bare word (84 bare vs 9 phrase)'
---

US telecom regulation is extensive and old, and none of it points at the thing this research measures.

  * **Spectrum and licensing** - The core of the regime: who may transmit, where, and on what terms.
  * **Interconnection** - Carrier-to-carrier obligations that shaped the wholesale market, and which have no
    developer-facing analogue.
  * **CPNI** - Customer proprietary network information rules restrict how carriers use and disclose subscriber
    data, which bears directly on the network APIs that expose exactly that data.
  * **No network-API mandate** - Nothing obliges an operator to publish SIM swap, number verification, device
    location or quality-on-demand as a callable contract.

CPNI is the part API practitioners should read closely. The CAMARA identity verbs — number verification, SIM swap,
device location — are built on precisely the subscriber information CPNI governs, which is why consent design is
the make-or-break element of network APIs rather than an afterthought. *The State of Telecom APIs* also recorded
the pattern this catalog keeps finding: the FCC's own public APIs are more usable than most of the carriers it
regulates.
