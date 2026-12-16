---
name: TRACE Act (H.R. 11301)
kind: bill
status: introduced
status_as_of: "2026-12-16"
last_action: "2026-12-09 Referred to the House Committee on Energy and Commerce"
source_ids:
- us-119-hr-11301
status_basis: "Congress.gov API, H.R. 11301 (119th Congress)"
effective: "1 year after enactment, when Commerce issues the rules and the parameter threshold"
jurisdiction: United States (federal)
scope: sectoral
countries:
- united-states
regions:
- north-america
industries:
- artificial-intelligence
- developer-tools
- cloud-data-platform
slug: trace-act
title: TRACE Act (H.R. 11301)
description: Introduced 9 December 2026, the TRACE Act would require platforms that host AI models for
  download to collect registration information before a user uploads or downloads a covered model, a
  verified email and phone number for downloaders, and a government ID or business formation and beneficial-owner
  verification for uploaders. A covered model is one developed or provided by, or derived from a model of,
  a foreign entity of concern, above a parameter threshold Commerce would set. Downloads through an API
  count. It is a bill and binds no one yet.
tags:
- Artificial Intelligence
- Identity Verification
- Model Distribution
- Know Your Customer
- United States
- Bill
common:
- type: Legislation
  url: https://www.congress.gov/bill/119th-congress/house-bill/11301
- type: Bill Text
  url: https://www.congress.gov/119/bills/hr11301/BILLS-119hr11301ih.htm
url: https://www.congress.gov/bill/119th-congress/house-bill/11301
yearCreated: 2026
alternativeNames:
- TRACE Act
- H.R. 11301
# Which provider pages show the preview checks below (network build_regulations.py).
# TRACE reaches platforms that let users upload or download AI models, agents and tools.
applies_when_tags: [model deployment, model serving, model hosting, model registry, model marketplace,
  model hub, open source models, open models, ai models]
applies_to_providers: [hugging-face, replicate, together-ai]
preview_checks:
- check: model-provenance-machine-readable
  evidence: A base-model or lineage field in model cards or the model metadata API
  hook: "§2(d)(3)(C), §2(f)(8)"
- check: gated-download-via-api
  evidence: A gated-access flag or access-request endpoint documented for API and CLI downloads
  hook: "§2(a), §2(f)(9)"
- check: account-verification-state
  evidence: Verified email or phone state on user objects; formation and beneficial-owner verification state on organization objects
  hook: "§2(a)(1)-(2)"
- check: covered-model-reporting
  evidence: A documented report or flag endpoint or form for models
  hook: "§2(d)(3)(C)"
- check: registration-data-limits
  evidence: Terms that rule out ad targeting, profiling and model training on registration data, with deletion within two years of last access
  hook: "§2(b)(1)-(6)"
---

**The TRACE Act** has been described as "KYC for open-weight AI." The text is narrower than that, and the narrowness is the whole story.

What it would require, a year after enactment and through rules from Commerce's Office of Information and Communications Technology and Services:

  * **Downloaders register** - Name, country, affiliation, and a verified email and phone number, plus payment information where it applies, before downloading a covered model (§2(a)(1)).
  * **Uploaders identify themselves** - A government ID for an individual; formation documents, an EIN and verified beneficial owners for an organization (§2(a)(2)).
  * **The data is fenced** - Collected only for compliance, never sold, never used for ad targeting, profiling or training a model, deleted two years after the account was last used, and breaches reported within 30 days (§2(b)).
  * **Penalties** - Up to $50,000 per violation for a platform and $10,000 for a user who lies, with a safe harbor for a platform that keeps a compliance program and acts within ten business days of a report (§2(d)).

**Who it covers.** A covered model (§2(f)(5)) is a foundation model, agent or tool developed or provided by a foreign entity of concern, or derived from one. "Derived" includes fine-tuning, distilling, merging and quantizing (§2(f)(8)). A foundation model must also be over a parameter level Commerce sets, be designated by Commerce, or be declared for offensive cyber or weapons use. A Llama or Mistral fine-tune is not covered. A large Qwen or DeepSeek derivative would be. The bill says plainly that nothing else needs registration, and that no model needs approval before it is published (§2(e)).

**Where it touches an API.** A download is any transfer of the weights "through a website, command-line tool, or application programming interface" (§2(f)(9)), so hub APIs and CLIs are in scope, not just the web page. Each download record, with its date, time and IP address, is itself protected registration information (§2(f)(13)). The safe harbor depends on what a model card or repository description says about the model's origin, so machine-readable lineage is what makes it workable at scale. The preview checks above are what a platform would be able to show from the outside. They carry no weight until the bill is enacted.

It was referred to Energy and Commerce on 9 December 2026, there is organized opposition, and most bills die. I catalog it because identity verification is moving into AI infrastructure either way, and the API surface it would touch is already there.
