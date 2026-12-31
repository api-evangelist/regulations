---
headers:
- name: dpop
  basis: mandated
  observable: credentialed
  standard: dpop
standards:
- title: FAPI
  url: https://standards.apievangelist.com/store/fapi/
  note: The financial-grade API security profile that operationalizes SCA in open-banking APIs.
- title: UK Open Banking Standard
  url: https://standards.apievangelist.com/store/uk-open-banking-standard/
  note: The OBIE standard mandates SCA-compliant auth across its Read/Write APIs.
name: Strong Customer Authentication
kind: directive
status: in-force
status_as_of: "2026-12-18"
status_basis: "EUR-Lex Cellar, CELEX 32018R0389: dates of effect"
effective: "2018-03-14"
phases:
- date: "2018-03-14"
  what: "provisions apply (official date of effect)"
- date: "2019-03-14"
  what: "provisions apply (official date of effect)"
- date: "2019-09-14"
  what: "Applies (EU and UK); EU e-commerce enforcement migration to 2020-12-31; UK e-commerce 2022-03-14"
jurisdiction: European Union / United Kingdom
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
- united-kingdom
regions:
- europe
- dach
- france-iberia
- nordics
- benelux
- italy-southern-europe
- cee
- united-kingdom-ireland
industries:
- payments
- banking
- financial-technology
- e-commerce-platform
slug: strong-customer-authentication
title: Strong Customer Authentication (SCA)
description: Strong Customer Authentication (SCA) is the security requirement mandated by PSD2's Regulatory
  Technical Standards, requiring multi-factor authentication (two of knowledge, possession, and inherence)
  for electronic payments and account access in the EU and UK. It is the regulatory backbone of the FAPI-grade
  security stack that open-banking APIs implement, and the reason bank-grade auth is the floor in European
  open finance rather than a premium tier.
tags:
- Finance
- Open Banking
- Security
- Authentication
- Consent
- Europe
- United Kingdom
- Regulation
common:
- type: Regulation
  url: https://www.eba.europa.eu/regulation-and-policy/payment-services-and-electronic-money/regulatory-technical-standards-on-strong-customer-authentication-and-secure-communication-under-psd2
- type: Regulator
  url: https://www.eba.europa.eu/
url: https://www.eba.europa.eu/regulation-and-policy/payment-services-and-electronic-money/regulatory-technical-standards-on-strong-customer-authentication-and-secure-communication-under-psd2
yearCreated: 2019
alternativeNames:
- SCA
- PSD2 RTS
- RTS on SCA and CSC
companyCount: null
companyCountQuarter: q4-2026
companyCountBasis: uncapped full-corpus read of qualified job corpora, hardened word-boundary matcher,
  needles screened and confirmed against sampled matched text
companyCountSource: insights jobs corpus, via the insights-work regulations vocabulary
precision: 0
precisionGrade: unmeasurable
precisionBasis:
- 'human verdict: `sca` is Software Composition Analysis in every sampled security posting ("sast dast
  SCA tooling", "sast dast SCA secrets scanning or container scanning"). Stoplisted.'
---

**Strong Customer Authentication (SCA)** is the security requirement that sits under European open banking's reputation for rigor. Mandated by PSD2's Regulatory Technical Standards, it requires multi-factor authentication — two independent factors drawn from knowledge, possession, and inherence — for electronic payments and account access, with tightly scoped exemptions.

  * **Two factors, independent** - Something you know, something you have, something you are — at least two, engineered so that compromising one does not compromise the others.
  * **The reason bank-grade auth is the floor** - SCA is why FAPI, OAuth2/OIDC, mutual-TLS, and dynamic client registration show up as the *baseline* across open-banking APIs, not as a premium option.
  * **A regulation implemented by standards** - SCA is the legal requirement; FAPI and the OBIE security profile are how it is met in machine-readable practice.

SCA is the clearest case in banking of a regulation producing genuine technical rigor. When I score a European or UK bank and find the full FAPI stack — PAR, `private_key_jwt`, mTLS-bound tokens — that is SCA having forced bank-grade security as the floor. It is the one place the mandate reliably reached past existence to real quality.
