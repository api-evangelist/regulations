---
headers:
- name: tpp-signature-certificate
  basis: mandated
  observable: credentialed
  standard: berlin-group-nextgenpsd2
  note: The certificate in this header is a QWAC issued under eIDAS. One header carrying the join between
    a payments regime and an identity regime.
standards:
- title: Dynamic Client Registration
  url: https://standards.apievangelist.com/store/dynamic-client-registration/
  note: Open-banking DCR requests carry eIDAS software statements/certificates to bind a registration
    to an accredited identity.
- title: Mutual TLS
  url: https://standards.apievangelist.com/store/mtls/
  note: eIDAS QWAC certificates are what mutual-TLS presents to prove which licensed third party is connecting.
name: eIDAS
kind: statute
status: in-force
status_as_of: "2026-12-18"
status_basis: "EUR-Lex Cellar, CELEX 32014R0910: dates of effect"
effective: "2014-09-17"
phases:
- date: "2014-09-17"
  what: "Regulation (EU) 910/2014 entered into force (date from recall, EUR-Lex page did not render)"
- date: "2016-07-01"
  what: "Trust services provisions apply"
jurisdiction: European Union
scope: horizontal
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
- cybersecurity
- government
- banking
- legal-compliance
slug: eidas
title: eIDAS Regulation (Electronic Identification and Trust Services)
description: eIDAS is the EU regulation governing electronic identification and trust services — including
  the qualified website (QWAC) and seal (QSEAL) certificates that identify regulated third parties in
  open banking. It provides the pan-European identity and certificate framework that PSD2's access-to-account
  model relies on, so a bank can cryptographically verify which licensed provider is calling its APIs.
tags:
- Identity
- Security
- Trust Services
- Certificates
- Europe
- Regulation
common:
- type: Legislation
  url: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32014R0910
- type: Regulator
  url: https://digital-strategy.ec.europa.eu/en/policies/eidas-regulation
url: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32014R0910
yearCreated: 2014
alternativeNames:
- eIDAS
- Regulation (EU) 910/2014
- QWAC
- QSEAL
- eIDAS 2.0
companyCount: 1
companyCountQuarter: q4-2026
companyCountBasis: uncapped full-corpus read of qualified job corpora, hardened word-boundary matcher,
  needles screened and confirmed against sampled matched text
companyCountSource: insights jobs corpus, via the insights-work regulations vocabulary
precision: 90
precisionGrade: high
precisionBasis:
- 'acronym-shape -10: shortest bare needle is 4 characters, halved — it neither collides nor appears in
  the corpus frequency table'
---

**eIDAS** — the EU's Electronic Identification, Authentication and Trust Services regulation — is the identity layer that European open banking quietly runs on. When a third party calls a bank's PSD2 API, the bank has to know *which* licensed provider is on the other end; eIDAS provides the qualified certificates (QWAC for the transport, QSEAL for the seals) that answer that question cryptographically.

  * **Qualified certificates** - eIDAS defines the trust services that issue the website-authentication and electronic-seal certificates open-banking providers present.
  * **The identity behind the auth stack** - Where FAPI and mTLS are the *mechanism*, eIDAS certificates are the *identity* they carry — the difference between an anonymous TLS client and an accredited AISP or PISP.
  * **Being modernized (eIDAS 2.0)** - The regulation is evolving toward EU Digital Identity Wallets, extending the same trust model to individuals.

eIDAS is a good reminder that open banking is as much an identity problem as an API problem. A machine-readable contract and a bank-grade auth handshake mean little if you cannot prove who is calling; eIDAS is the regulation that makes third-party identity a verifiable fact rather than a claim, and it is the trust anchor the European standards in my catalog lean on.
