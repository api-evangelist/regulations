---
headers:
- name: dpop
  basis: mandated
  observable: credentialed
  standard: dpop
  note: Forward-looking. Sender-constrained tokens arrive with FAPI 2.0 profiles; no provider in the catalog
    declares this header yet.
standards:
- title: UK Open Banking Standard
  url: https://standards.apievangelist.com/store/uk-open-banking-standard/
  note: The kind of conformance-tested standard PSD3/PSR aims to make the European norm rather than the
    exception.
name: PSD3 & PSR
kind: directive
status: passed-chamber
status_as_of: "2026-12-30"
status_basis: "EUR-Lex: Council first-reading positions adopted 2026-10-29 (Position (EU) No 13/2026, directive; No 14/2026, regulation); Commission communication 2026-11-03 (COM(2026) 609). Awaiting the European Parliament's second reading; nothing adopted"
last_action: "2026-11-25: Council statement of reasons on Position (EU) No 14/2026 (PSR) published"
jurisdiction: European Union
scope: sectoral
countries:
- austria
- belgium
- denmark
- estonia
- finland
- france
- germany
- ireland
- italy
- netherlands
- poland
- portugal
- spain
- sweden
regions:
- europe
- dach
- france-iberia
- nordics
- benelux
- italy-southern-europe
- cee
industries:
- banking
- payments
- financial-technology
- financial-services
slug: psd3-psr
title: PSD3 and the Payment Services Regulation (PSR)
description: PSD3 (the third Payment Services Directive) and the accompanying Payment Services Regulation
  (PSR) are the European Union's proposed successors to PSD2, intended to fix its uneven execution — tightening
  API performance and access requirements, curbing fraud, and moving core rules into a directly-applicable
  regulation to reduce national divergence. As proposed legislation they set the near-future direction
  of European open banking and open finance.
tags:
- Finance
- Open Banking
- Payments
- Consent
- Europe
- Regulation
common:
- type: Proposal
  url: https://finance.ec.europa.eu/publications/financial-data-access-and-payments-package_en
- type: Regulator
  url: https://finance.ec.europa.eu/
url: https://finance.ec.europa.eu/publications/financial-data-access-and-payments-package_en
yearCreated: 2023
alternativeNames:
- PSD3
- Payment Services Regulation
- PSR
- Financial Data Access (FiDA)
companyCount: 8
companyCountQuarter: q4-2026
companyCountBasis: uncapped full-corpus read of qualified job corpora, hardened word-boundary matcher,
  needles screened and confirmed against sampled matched text
companyCountSource: insights jobs corpus, via the insights-work regulations vocabulary
precision: 90
precisionGrade: high
precisionBasis:
- 'acronym-shape -10: shortest bare needle is 4 characters, halved — it neither collides nor appears in
  the corpus frequency table'
- 'note: 1 needle(s) dropped by the stoplist — precision gained, recall lost'
---

**PSD3** and the **Payment Services Regulation (PSR)** are the European Union's attempt to fix what PSD2 got wrong. PSD2 opened the accounts but left execution to national implementations, and the result multiplied into flavors — inconsistent API quality, uneven access, and fraud gaps. PSD3/PSR, still moving through the legislative process, are the response.

  * **A regulation, not just a directive** - Moving core rules into a directly-applicable *regulation* (the PSR) reduces the national-transposition divergence that fragmented PSD2.
  * **Better APIs by requirement** - The package tightens dedicated-interface performance, availability, and access obligations — aiming at the usefulness gap, not just existence.
  * **Part of a wider open-finance push** - It travels alongside the Financial Data Access (FiDA) framework that would extend data sharing beyond payment accounts.

PSD3/PSR is the regulation to watch if you want to know where European open banking is heading. Its whole premise is the lesson at the center of my banking research: a mandate that produces *existence* is not enough; the next iteration has to reach *usefulness*, and that means conformance, performance, and access written into law rather than left to each market.
