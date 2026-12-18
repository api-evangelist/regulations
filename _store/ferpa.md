---
name: FERPA
kind: regulation
status: in-force
status_as_of: "2026-12-18"
status_basis: "checked against https://studentprivacy.ed.gov/ferpa, https://www.ecfr.gov/current/title-34/subtitle-A/part-99"
effective: "1974-11-19"
jurisdiction: United States
scope: sectoral
countries:
- united-states
regions:
- north-america
industries:
- education
slug: ferpa
title: Family Educational Rights and Privacy Act (FERPA)
description: FERPA is the United States statute governing the privacy of student education records. It
  gives parents, and students once they turn eighteen, the right to inspect and seek correction of those
  records, and it restricts disclosure without consent — with exceptions for school officials with a legitimate
  educational interest, and for vendors operating under the school official exception.
tags:
- Privacy
- Education
- Student Data
- United States
- Regulation
common:
- type: Regulator
  url: https://studentprivacy.ed.gov/
- type: Legislation
  url: https://www.ecfr.gov/current/title-34/subtitle-A/part-99
url: https://studentprivacy.ed.gov/ferpa
yearCreated: 1974
alternativeNames:
- Family Educational Rights and Privacy Act
- 20 U.S.C. § 1232g
- Buckley Amendment
standards:
- title: WCAG
  url: https://standards.apievangelist.com/store/wcag/
  note: 'Unrelated in subject, related in pattern: both are obligations institutions meet without publishing
    a machine-readable artifact.'
companyCount: 9
companyCountQuarter: q4-2026
companyCountBasis: uncapped full-corpus read of qualified job corpora, hardened word-boundary matcher,
  needles screened and confirmed against sampled matched text
companyCountSource: insights jobs corpus, via the insights-work regulations vocabulary
precision: 87
precisionGrade: high
precisionBasis:
- 'acronym-shape -5: shortest bare needle is 5 characters, halved — it neither collides nor appears in
  the corpus frequency table'
- 'bare-channel -8: 73% of matching companies were reached only on the bare word (8 bare vs 3 phrase)'
---

**FERPA** is the statute every American EdTech contract is written against, and its central mechanism is consent and delegation rather than security. A school may share records with a vendor acting as a *school official*, under direct control, for a defined purpose — which is a delegation of authority, negotiated in a contract and described nowhere machine-readable.

  * **Inspection and correction** - Parents and eligible students may see the record and challenge what is in it.
  * **Consent before disclosure** - The default is no disclosure, with enumerated exceptions rather than a general permission.
  * **The school official exception** - How vendors lawfully hold student data: under the institution's direct control, for a defined purpose.
  * **Directory information** - A carve-out institutions define themselves, with an opt-out — one of the few places a student choice becomes data.
  * **Enforcement through funding** - The remedy is federal funding, not a private right of action, which shapes how seriously it is treated.

FERPA governs disclosure and asks nothing about interfaces, which is the pattern this research has recorded in every regulated market. Its distinctive feature is that the permission it turns on is **delegated** — a parent for a child, an institution for both, a vendor under the institution's control. *The State of Education & EdTech APIs* measures consent and delegated identity as a legible surface at 3.3% of the education market. In the sector where the data subject is most often a minor and the authority is always delegated, that surface is effectively absent.
