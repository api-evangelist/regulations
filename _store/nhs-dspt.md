---
headers:
- name: strict-transport-security
  basis: evidentiary
  observable: edge
name: NHS Data Security and Protection Toolkit
kind: regulator-guidance
status: in-force
status_as_of: "2026-12-18"
status_basis: "guidance or industry policy (no statutory commencement); effective = current version. checked against https://www.dsptoolkit.nhs.uk/News/161, https://dsptoolkit.nhs.uk/news"
effective: "2025"
jurisdiction: United Kingdom
scope: sectoral
countries:
- united-kingdom
regions:
- united-kingdom-ireland
industries:
- healthcare
- digital-health
- cybersecurity
slug: nhs-dspt
title: NHS Data Security and Protection Toolkit (DSPT)
description: The NHS Data Security and Protection Toolkit (DSPT) is an annual online self-assessment that
  organizations must complete to demonstrate they meet the National Data Guardian's data security standards
  and can be trusted to handle NHS patient data and access NHS systems. Operated by NHS England, it is
  effectively mandatory for any supplier, provider, or partner in the English health and care system,
  and is a prerequisite for connecting to national services such as the Spine and the FHIR-based APIs
  on the NHS API platform.
tags:
- Healthcare
- Security
- Data Protection
- United Kingdom
- NHS
- Regulation
common:
- type: Regulator
  url: https://www.dsptoolkit.nhs.uk/
url: https://www.dsptoolkit.nhs.uk/
yearCreated: 2018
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

**The NHS Data Security and Protection Toolkit** is the assurance gate every organization touching NHS patient data has to pass. It is an annual self-assessment against the National Data Guardian's standards, and it is effectively mandatory: without a satisfactory DSPT, a supplier cannot connect to national services like the Spine or the FHIR APIs on the NHS API platform.

  * **Annual self-assessment** - Organizations attest yearly against a defined set of data-security and information-governance standards.
  * **A connection prerequisite** - It gates access to NHS national systems and APIs, so it is a de-facto requirement, not a nicety.
  * **The NHS-specific layer** - Where SOC 2 and ISO 27001 are the commercial assurances, DSPT (with DTAC) is the NHS's own.

I catalogue DSPT because of a specific gap my UK healthcare scoring surfaced: every member of the cohort handles NHS clinical data, and none publishes its DSPT (or DTAC) status as a legible artifact. The assurance is real and mandatory; it simply lives in a portal rather than in anything an integrator or an agent can read at trust-time. In a single-payer system, publishing NHS-specific assurance as a machine-readable signal is one of the cheapest ways a supplier could differentiate — and, at present, none does.
