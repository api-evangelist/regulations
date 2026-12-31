---
name: Carbon Border Adjustment Mechanism
kind: regulation
status: partially-in-force
status_as_of: "2026-12-18"
status_basis: "EUR-Lex Cellar, CELEX 32023R0956: dates of effect; amended since 2025: 2025-10-08 Regulation (EU) 2025/2083 of the European Parliament and of the Council of 8 October 2025 amending Regulation "
effective: "2023-05-17"
phases:
- date: "2023-05-17"
  what: "provisions apply (official date of effect)"
- date: "2023-10-01"
  what: "Transitional reporting period begins"
- date: "2024-12-31"
  what: "provisions apply (official date of effect)"
- date: "2026-01-01"
  what: "Definitive period; 50 t/year de minimis threshold"
- date: "2027-01-01"
  what: "provisions apply (official date of effect)"
- date: "2027-02-01"
  what: "First sale of CBAM certificates (per 2025/2083 simplification)"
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
- industrial
- chemicals
- mining
- climate-sustainability
- supply-chain
slug: cbam
title: Carbon Border Adjustment Mechanism (CBAM)
description: Regulation (EU) 2023/956 puts a carbon price on imports of cement, iron and steel, aluminium,
  fertilisers, electricity and hydrogen, requiring importers to report the greenhouse gas emissions embedded
  in those goods and, in the definitive regime, to surrender CBAM certificates against them.
tags:
- Supply Chain
- Climate
- Emissions
- Customs
- European Union
- Regulation
common:
- type: Website
  url: https://taxation-customs.ec.europa.eu/carbon-border-adjustment-mechanism_en
url: https://taxation-customs.ec.europa.eu/carbon-border-adjustment-mechanism_en
yearCreated: 2023
alternativeNames:
- CBAM
- Regulation (EU) 2023/956
- EU carbon border tax
companyCount: 9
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

The **Carbon Border Adjustment Mechanism** prices the carbon embedded in imported goods so that EU
producers under the emissions trading system are not undercut by imports from jurisdictions without
one. Importers report embedded emissions per consignment and, in the definitive regime, surrender
certificates to match.

  * **Embedded emissions per good** - The reportable quantity is emissions attributable to production, which has to come from the producer, often outside the EU.
  * **Sectoral scope** - Cement, iron and steel, aluminium, fertilisers, electricity and hydrogen at the outset.
  * **CBAM Registry** - Reports are filed into an EU-operated registry rather than exchanged between companies.
  * **Transitional then definitive** - A reporting-only phase preceding the certificate-surrender regime.

CBAM belongs beside [EUDR](/store/eudr/) as the second regime pushing supply chain data *into* a
state system rather than *between* companies. Both require data that only an upstream producer holds,
both make an EU importer accountable for obtaining it, and neither specifies how the two should
exchange it. *The State of Supply Chain APIs* identifies this as the shape to watch: the government
becomes the API provider, the industry becomes a competent client, and the trading-partner interfaces
that would make the underlying data flow are still nobody's obligation.
