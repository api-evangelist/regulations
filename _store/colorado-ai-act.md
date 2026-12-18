---
name: Colorado AI Act
kind: statute
status: enacted
status_as_of: "2026-12-18"
effective: "2027-01-01"
status_basis: "leg.colorado.gov: SB 26-189 signed 2026-05-14 (Session Laws ch. 131), repeals and reenacts the SB 24-205 provisions, duties from 2027-01-01; Colorado SOS eDocket 2026-00360: AG rules 4 CCR 904-6 adopted 2026-11-19, effective 2027-01-14"
last_action: "2026-12-09: AG rules 4 CCR 904-6 filed with the Secretary of State (effective 2027-01-14)"
phases:
- date: "2024-05-17"
  what: "SB 24-205 signed (original Colorado AI Act)"
- date: "2026-05-14"
  what: "SB 26-189, the Automated Decision Making Technology Act, signed: repeals and reenacts the SB 24-205 provisions"
- date: "2027-01-01"
  what: "developer documentation, consumer notice, adverse-outcome explanation and human-review duties apply"
- date: "2027-01-14"
  what: "AG rules 4 CCR 904-6 (ADMT and Conversational AI Service Rules) take effect"
- date: "2030-01-01"
  what: "AG's 60-day notice-and-cure requirement before enforcement ends"
jurisdiction: United States (Colorado)
scope: horizontal
countries:
- united-states
regions:
- north-america
industries:
- artificial-intelligence
- human-capital-management
- banking
- insurance
- healthcare
- education
- real-estate
slug: colorado-ai-act
title: Colorado AI Act (SB 24-205, repealed and replaced by SB 189)
description: 'Colorado passed the first US comprehensive algorithmic-discrimination law, delayed it twice,
  then repealed and replaced it with a narrower automated-decision statute arriving 1 January 2027 — with
  the deployer risk-management and impact-assessment duties removed. It is the most instructive entry
  in this catalog''s AI section precisely because it failed: it is the clearest available evidence of
  which AI obligations survive contact with a legislature and which do not.'
tags:
- Artificial Intelligence
- Algorithmic Discrimination
- Automated Decisions
- Impact Assessment
- United States
- Regulation
common:
- type: Legislation
  url: https://leg.colorado.gov/bills/sb26-189
- type: Legislation
  url: https://leg.colorado.gov/bills/sb24-205
- type: Regulation
  url: https://www.coloradosos.gov/CCR/eDocketDetails.do?trackingNum=2026-00360
url: https://leg.colorado.gov/bills/sb26-189
yearCreated: 2024
alternativeNames:
- SB 24-205
- Colorado Artificial Intelligence Act
- CAIA
- SB 189
- SB 26-189
- Automated Decision Making Technology Act
- ADMT Act
companyCount: 3
companyCountQuarter: q4-2026
companyCountBasis: uncapped full-corpus read of qualified job corpora, hardened word-boundary matcher,
  needles screened and confirmed against sampled matched text
companyCountSource: insights jobs corpus, via the insights-work regulations vocabulary
precision: 100
precisionGrade: high
precisionBasis:
- 'no penalty: an unambiguous, sufficiently long name'
---

The **Colorado AI Act** was, when it passed in May 2024, the most ambitious AI statute in the United States and the closest anything in America had come to the EU AI Act's structure. It is now the most useful cautionary tale in this catalog, and I would rather carry the entry with its failure recorded than quietly drop it.

What it originally required, for "consequential decisions" in employment, lending, housing, education, healthcare, insurance and legal services:

  * **A duty of reasonable care against algorithmic discrimination** - On both developers and deployers, which was the structural innovation.
  * **Developer disclosures to deployers** - Known limitations, training-data summaries, evaluation results, intended uses. A documentation handoff, legally required, along a commercial supply chain.
  * **Deployer risk management and impact assessments** - Annual reviews, aligned to a recognised framework such as NIST AI RMF.
  * **Consumer notice and a right to appeal** - Told that an AI system was involved, and able to ask for human review.
  * **Attorney-General enforcement** - No private right of action.

Then it was delayed to 30 June 2026, delayed again to 1 January 2027, and in the same breath rewritten. SB 26-189, the Automated Decision Making Technology Act, signed on 14 May 2026, repeals and reenacts the original provisions. It stripped out the deployer risk-management and impact-assessment duties — the compliance machinery — and left a narrower automated-decision law. From 1 January 2027, for technology that materially influences a consequential decision (education, employment, housing, lending, insurance, health care, essential government services):

  * **Developer documentation to deployers** - Intended uses, categories of training data, known limitations, and instructions for appropriate use and human review, with notice of material updates.
  * **Consumer notice at the point of interaction** - Clear and conspicuous.
  * **An explanation after an adverse outcome** - A plain-language description of the technology's role within 30 days.
  * **Data access, correction, and human review** - Consumers can request the personal data used, correct it, and ask for meaningful human review and reconsideration.
  * **Three years of records**, for developers and deployers alike.
  * **Attorney-General enforcement** - As a deceptive trade practice, with a 60-day notice-and-cure period before 1 January 2030, and still no private right of action.

The Attorney General's rules, 4 CCR 904-6, were adopted on 19 November 2026 and take effect on 14 January 2027. They implement this act and HB 26-1263, the Chatbot Safety Act, which separately sets duties for operators of conversational AI services from 1 January 2027.

The lesson is in *which half* survived. Disclosure obligations survived. Notice-to-the-consumer survived. What did not survive was the continuing internal-process obligation: the annual assessment, the documented risk programme, the thing that costs money every year rather than once. That is the same split visible in the EU, where the Digital Omnibus deferred high-risk conformity assessment by sixteen months while leaving the Article 50 transparency duties untouched on their original date.

Two conclusions follow, and I hold both. First, **transparency obligations are the durable ones** — they are cheap to comply with, easy to enforce, and hard to argue against in public — so a company deciding where to invest ahead of certainty should invest in being able to say what a system is, what it was trained on, and when a human can intervene. Second, the durable obligations are exactly the ones an API contract can carry. A model card is a document. A training-data summary is a document. An appeal path is an endpoint. An "AI was involved in this decision" disclosure is a response field.

The part that was removed is also the part that was never going to be machine-readable, which is why its removal changes less about what I can score than the headlines suggest. Colorado did not stop requiring AI accountability. It stopped requiring the paperwork and kept requiring the disclosure — and disclosure is the half that shows up in a contract.
