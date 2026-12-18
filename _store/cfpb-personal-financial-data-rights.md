---
standards:
- title: FDX
  url: https://standards.apievangelist.com/store/fdx/
  note: The Financial Data Exchange standard the rule leans on as the recognized interface for compliant
    data sharing.
name: CFPB Personal Financial Data Rights Rule
kind: regulator-guidance
status: enacted
status_as_of: "2026-12-18"
status_basis: "final rule issued, but a federal court stayed its compliance dates on 2025-10-29 and the CFPB is reconsidering the rule; no compliance date applies"
jurisdiction: United States
scope: sectoral
countries:
- united-states
regions:
- north-america
industries:
- banking
- financial-services
- financial-technology
- payments
slug: cfpb-personal-financial-data-rights
title: CFPB Personal Financial Data Rights Rule (1033 Rule)
description: The Consumer Financial Protection Bureau's Personal Financial Data Rights Rule, finalized
  in 2024 under Dodd-Frank Section 1033, requires covered financial institutions to make consumer financial
  data available through a developer interface and points the market toward the FDX standard. It is the
  US's mandated open-banking rule — and, as of writing, the subject of active legal challenge that leaves
  its future uncertain.
tags:
- Finance
- Open Banking
- Data Portability
- Consent
- United States
- Regulation
- FDX
common:
- type: Rule
  url: https://www.consumerfinance.gov/rules-policy/final-rules/required-rulemaking-on-personal-financial-data-rights/
- type: Regulator
  url: https://www.consumerfinance.gov/
- type: Programme
  url: https://www.consumerfinance.gov/personal-financial-data-rights/
url: https://www.consumerfinance.gov/rules-policy/final-rules/required-rulemaking-on-personal-financial-data-rights/
yearCreated: 2024
alternativeNames:
- 1033 Rule
- Personal Financial Data Rights Rule
- CFPB Open Banking Rule
companyCount: 0
companyCountQuarter: q4-2026
companyCountBasis: uncapped full-corpus read of qualified job corpora, hardened word-boundary matcher,
  needles screened and confirmed against sampled matched text
companyCountSource: insights jobs corpus, via the insights-work regulations vocabulary
precision: 100
precisionGrade: high
precisionBasis:
- 'no penalty: an unambiguous, sufficiently long name'
---

The **CFPB Personal Financial Data Rights Rule** is the regulation that finally tried to turn Dodd-Frank §1033 from a dormant right into an operating mandate. Finalized in 2024, it requires covered institutions to make a consumer's financial data available to authorized third parties through a *developer interface*, and it recognizes industry standards — principally FDX — as the way to do it.

  * **A developer interface, not screen-scraping** - The rule pushes the market off credential-sharing and onto authorized, consented API access, the same move PSD2 made in Europe years earlier.
  * **Standard-setting by reference** - Rather than write a spec, the CFPB points to recognized industry standards (FDX) as qualified interfaces — a lighter touch than the UK's OBIE or Australia's DSB.
  * **Contested, and consequential** - The rule is under active legal and political challenge; its survival is the single biggest open question in US open banking.

I have called this rule the US market's coin-flip. If it survives and is enforced, it drags the long, human-only tail of US banks toward a standard and commoditizes the consumer-data surface the aggregators currently rent out. If it dies, the fragmentation persists and the rails stay privately held. Either way, the finding holds: a rule that merely *points at* a standard, in a market with no delivery body, will struggle to reach past existence to usefulness.
