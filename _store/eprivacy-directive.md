---
headers:
- name: permissions-policy
  basis: evidentiary
  observable: edge
  note: Device access — camera, microphone, geolocation — is consent territory.
- name: set-cookie
  basis: evidentiary
  observable: edge
  note: Prior consent for non-essential storage. A non-essential cookie set on the first request, before
    any consent interaction, is the violation visible from outside.
standards:
- title: CAMARA
  url: https://standards.apievangelist.com/store/camara/
  note: CAMARA's location and network-data APIs operate on exactly the traffic and location data this
    Directive restricts.
- title: GSMA Open Gateway
  url: https://standards.apievangelist.com/store/gsma-open-gateway/
  note: The programme's consent design is a direct answer to regulators operating regimes like this one.
name: ePrivacy Directive
kind: directive
status: in-force
status_as_of: "2026-12-18"
status_basis: "EUR-Lex Cellar, CELEX 32002L0058: dates of effect"
effective: "2002-07-31"
phases:
- date: "2002-07-31"
  what: "Directive 2002/58/EC in force"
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
- marketing-advertising
- media
- e-commerce-platform
- data-analytics
slug: eprivacy-directive
title: ePrivacy Directive (2002/58/EC)
description: The ePrivacy Directive governs privacy in electronic communications across the European Union,
  regulating the confidentiality of communications, traffic data, and — most relevantly for network APIs
  — location data. It sits alongside the GDPR as the sector-specific regime for communications providers,
  and generally requires consent before location or traffic data may be processed for value-added services.
tags:
- Privacy
- Telecommunications
- European Union
- Regulation
- Consent
- Location Data
common:
- type: Website
  url: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32002L0058
url: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32002L0058
yearCreated: 2002
alternativeNames:
- Directive 2002/58/EC
- ePrivacy
- Cookie Law
- ePrivacy Regulation
companyCount: 9
companyCountQuarter: q4-2026
companyCountBasis: uncapped full-corpus read of qualified job corpora, hardened word-boundary matcher,
  needles screened and confirmed against sampled matched text
companyCountSource: insights jobs corpus, via the insights-work regulations vocabulary
precision: 100
precisionGrade: high
precisionBasis:
- 'no penalty: an unambiguous, sufficiently long name'
---

ePrivacy is the regulation most directly implicated by the network-API programme, and it is rarely named in
the industry's own marketing.

  * **Traffic and location data** - Processing beyond what is necessary for transmission or billing generally
    requires informed consent, and this is precisely the category CAMARA's Device Location, Geofencing and
    Population Density APIs operate on.
  * **Confidentiality of communications** - A baseline restriction independent of the GDPR's lawful-basis
    machinery.
  * **Applies to the operator** - The obligations fall on the provider of the electronic communications service —
    the carrier — rather than on the developer consuming an API.
  * **A long-delayed successor** - The proposed ePrivacy Regulation, intended to align the regime with the GDPR,
    has been stalled for years, leaving a directive implemented differently in each member state.

This is why the GSMA's consent model is the most thoughtful piece of policy engineering in *The State of Telecom
APIs*: consent recorded when it happens and interrogable afterward is an answer to a regulator asking, later, on
what basis a subscriber's location was disclosed — and under a directive implemented separately in each member
state, "later" and "in which country" are both hard questions.

**A note on provenance.** This entry is analytical rather than cited: the report documents the CAMARA location
APIs and the consent design in detail, and the connection to this Directive is drawn here rather than in the paper
itself.
