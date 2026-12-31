---
name: EASA U-space
kind: regulation
status: in-force
status_as_of: "2026-12-18"
status_basis: "EUR-Lex Cellar, CELEX 32021R0664: dates of effect"
effective: "2021-05-13"
phases:
- date: "2021-05-13"
  what: "provisions apply (official date of effect)"
- date: "2023-01-26"
  what: "Applies"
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
- aerospace
- air-traffic-airspace
- robotics
slug: easa-u-space
title: EASA U-space Regulatory Framework
description: U-space is the European framework for managing large numbers of drones in shared airspace.
  It defines mandatory services — network identification, geo-awareness, flight authorisation and traffic
  information — delivered by certified U-space service providers that operators must connect to in designated
  airspace.
tags:
- Drones
- UAV
- Airspace
- Aviation
- Europe
- Regulation
common:
- type: Regulator
  url: https://www.easa.europa.eu/en/domains/civil-drones-rpas/u-space
- type: Legislation
  url: https://eur-lex.europa.eu/eli/reg_impl/2021/664/oj
url: https://www.easa.europa.eu/en/domains/civil-drones-rpas/u-space
yearCreated: 2021
alternativeNames:
- U-space
- Regulation (EU) 2021/664
- UTM Europe
companyCount: 1
companyCountQuarter: q4-2026
companyCountBasis: uncapped full-corpus read of qualified job corpora, hardened word-boundary matcher,
  needles screened and confirmed against sampled matched text
companyCountSource: insights jobs corpus, via the insights-work regulations vocabulary
precision: 100
precisionGrade: high
precisionBasis:
- 'no penalty: an unambiguous, sufficiently long name'
---

**U-space** is unusual among regulations in that it does not merely permit or forbid: it **specifies services**. An operator in U-space airspace connects to providers for identification, authorisation and traffic information, which makes the regulation itself an integration requirement.

  * **Four mandatory services** - Network identification, geo-awareness, flight authorisation and traffic information.
  * **Certified service providers** - A supervised provider market, rather than a single state-run system.
  * **Designated airspace** - Member states decide where U-space applies, which paces the rollout.
  * **Interfaces by necessity** - Services delivered to operators at scale are, unavoidably, APIs.

U-space is the closest thing in robotics to the mandated-API pattern this research has documented in banking and health. It does not say publish an API; it defines services that cannot practically be delivered as anything else. *The State of Robotics & Autonomous Systems APIs* argues that where a rule demands machine-readable exchange, interfaces follow — and U-space is the European test of that proposition, still early enough to watch.
