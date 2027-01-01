---
name: China Measures for Labeling AI-Generated Synthetic Content
kind: regulation
status: in-force
status_as_of: "2027-01-01"
effective: "2025-09-01"
status_basis: "cac.gov.cn: notice issued 2025-03-14, Art. 14 in force 2025-09-01 (c_1743654684782215)"
last_action: "2025-09-01: in force"
jurisdiction: China
scope: sectoral
countries:
- china
regions:
- greater-china
industries:
- artificial-intelligence
slug: china-ai-content-labeling-measures
title: Measures for Labeling Artificial Intelligence-Generated Synthetic Content
description: From 1 September 2025, Chinese AI services must label what they generate. Visible
  labels go on the text, audio, images, video or virtual scenes themselves. Machine-readable labels
  go in the file metadata and carry the content type, the provider, and a content ID. Platforms
  must check that metadata and label what they distribute, and app stores check AI apps before
  listing them.
tags:
- Artificial Intelligence
- AI Labeling
- Content Provenance
- Metadata
- China
- Regulation
common:
- type: Regulation
  url: https://www.cac.gov.cn/2025-03/14/c_1743654684782215.htm
url: https://www.cac.gov.cn/2025-03/14/c_1743654684782215.htm
yearCreated: 2025
alternativeNames:
- 人工智能生成合成内容标识办法
- AI Labeling Measures
---

The **Measures for Labeling AI-Generated Synthetic Content** (《人工智能生成合成内容标识办法》) were issued by the CAC, the Ministry of Industry and Information Technology, the Ministry of Public Security and the National Radio and Television Administration on 14 March 2025, and took effect on 1 September 2025. They apply to any service already covered by the algorithm, deep synthesis or generative AI rules.

There are two kinds of label (Art. 3, my translation):

  * **Explicit labels** (显式标识) - Visible to users: text prompts or symbols in text, spoken or rhythmic cues in audio, prominent marks on images, on video (at the start and around playback) and on virtual scenes. Downloaded, copied or exported files must still carry them (Art. 4).
  * **Implicit labels** (隐式标识) - Added to the *file metadata*: the content's synthetic attribute, the provider's name or code, and a content number. Digital watermarks are encouraged (Art. 5).

Then the chain of custody:

  * **Distribution platforms** - Check the metadata for implicit labels. If the metadata says the content is synthetic, or the user declares it, or the platform detects signs of synthesis, the platform labels it as synthetic, possibly synthetic, or suspected synthetic. It also adds its own name and a content number to the metadata (Art. 6).
  * **App stores** - Ask apps whether they provide AI generation, and check their labeling materials (Art. 7).
  * **Terms of service** - Must explain the labeling method. Content can be delivered without a visible label only if the user takes on the labeling duty by agreement, and the provider keeps logs for at least six months (Arts. 8-9).
  * **No stripping labels** - No one may remove, alter, forge or hide labels, or supply tools that do (Art. 10).

This is the most API-shaped rule in China's AI stack. The metadata fields are a data contract: any generation API serving China must write them, and any platform must read them. It is China's version of C2PA content credentials, made mandatory.
