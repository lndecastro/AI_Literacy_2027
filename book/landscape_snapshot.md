(landscape-snapshot)=
# Landscape Snapshot

*This page holds every fast-changing fact used in the program: products, model families, feature names, prices and legal deadlines. The modules link here and never repeat it. Each section shows the date it was last checked.*

```{admonition} How to read this page
:class: warning
Everything on this page is a **photograph of a moving subject**. Product names, features and limits change every few months. Before relying on any entry, check the provider's own current documentation. Each term, learners verify one section against live sources (optional activity C in {ref}`module-tools`), and their findings feed the next update.
```

**Review cadence:** at the start of every term, plus out-of-cycle corrections for factual errors or major regulatory changes.

**Maintenance rule:** a section's *last checked* date is changed only after every entry in that section has actually been checked against current official sources.

## Foundation models

*Section last checked: August 2026 · Next check: start of Spring 2027 term*

Open-weight availability is decided **model by model and release by release**, not by family. The column below describes the provider's general practice; check the license of the specific model before relying on it.

| Provider | Model family | Open-weight releases? | Notes | Documentation |
| --- | --- | --- | --- | --- |
| OpenAI | GPT family (several tiers, including reasoning models) | Mostly proprietary; some open-weight models released | Used in ChatGPT; also licensed to Microsoft | [OpenAI docs](https://platform.openai.com/docs/models) |
| Anthropic | Claude family (Opus, Sonnet and Haiku tiers) | No | Used in the Claude apps | [Claude docs](https://docs.claude.com) |
| Google DeepMind | Gemini family (multimodal, several tiers) | Gemini: no. Separate Gemma family: open-weight | Used in the Gemini app and Google Workspace features | [Gemini API docs](https://ai.google.dev/gemini-api/docs) |
| Meta | Llama family | Many releases open-weight, under a community license with use restrictions | Used in Meta AI | [Llama](https://www.llama.com) |
| xAI | Grok family | Some earlier models released | Used in the Grok app, integrated with X | [xAI docs](https://docs.x.ai) |
| DeepSeek | DeepSeek family, including reasoning models | Many releases open-weight | Open-weight reasoning model release in early 2025 | [DeepSeek API docs](https://api-docs.deepseek.com) |
| Alibaba | Qwen family | Many releases open-weight, in many sizes; some models proprietary | Widely used as a base for other models | [Qwen on GitHub](https://github.com/QwenLM) |
| Moonshot AI | Kimi family | Some releases open-weight | Long-context and agentic capabilities | [Moonshot AI on GitHub](https://github.com/MoonshotAI) |
| Mistral AI | Mistral family | Some releases open-weight; others commercial only | European provider | [Mistral docs](https://docs.mistral.ai) |

"Open-weight" is not the same as "open source". See {ref}`module-tools` and the Open Source AI Definition.

## Platforms and tools

*Section last checked: August 2026 · Next check: start of Spring 2027 term*

Every product in this table is an **application**. Several of their providers also develop the underlying models (see the table above), but the application and the model are different things.

| Application | Provider | Models used | Persistent context | Configurable assistant | Research and other notable features | Help |
| --- | --- | --- | --- | --- | --- | --- |
| ChatGPT | OpenAI | OpenAI's own GPT models | Projects; memory | Custom GPTs | Deep Research; agent mode; data analysis with code; image generation | [Help center](https://help.openai.com) |
| Claude.ai | Anthropic | Anthropic's own Claude models | Projects; memory | Project instructions; skills | Extended thinking; artifacts; analysis tool; web search; long context | [Help center](https://support.claude.com) |
| Gemini app | Google | Google's own Gemini models | Gems | Gems | Deep Research; Canvas; Workspace integration; image and video generation | [Help center](https://support.google.com/gemini) |
| NotebookLM | Google | Google's Gemini models | Notebooks of your sources (separate from the Gemini app) | — | Source grounding: designed to answer from uploaded sources, with citations to them; answers can still contain unsupported content and need checking. Audio overviews | [Help center](https://support.google.com/notebooklm) |
| Microsoft Copilot | Microsoft | OpenAI and in-house models | Copilot Pages; notebooks | Copilot agents | Microsoft 365 and GitHub integration | [Documentation](https://learn.microsoft.com/copilot/) |
| Perplexity | Perplexity AI | Routes to several providers' models | Spaces | Space instructions | Real-time web search with citations | [Help center](https://www.perplexity.ai/help-center) |
| Meta AI | Meta | Meta's own Llama models | — | AI Studio characters | Built into Facebook, Instagram, WhatsApp, Messenger | — |
| Grok | xAI | xAI's own Grok models | Projects | — | Real-time access to X posts | [xAI docs](https://docs.x.ai) |

**Access:** ChatGPT https://chatgpt.com · Claude https://claude.ai · Gemini https://gemini.google.com · Copilot https://copilot.microsoft.com · Perplexity https://www.perplexity.ai · Meta AI https://www.meta.ai · Grok https://grok.com · NotebookLM https://notebooklm.google.com

**Free and paid tiers:** all of the above offer a free tier with limits on the strongest models, usage, uploads and agent features. Check current limits on each provider's pricing page.

## Agents and integrations

*Section last checked: December 2026*

| Item | Status |
| --- | --- |
| **Model Context Protocol (MCP)** | Open standard that helps AI applications discover and access tools, resources and prompts from compatible servers; introduced by Anthropic in November 2024; placed under the Linux Foundation's Agentic AI Foundation in December 2025; supported across major AI platforms, though supported features vary by application. [Specification and documentation](https://modelcontextprotocol.io/) |
| **Agent-to-agent protocols** | Emerging standards for agents from different organizations to communicate, such as the [Agent2Agent (A2A) protocol](https://a2a-protocol.org/) |
| **Deep-research agents** | Offered by several general assistants, for example ChatGPT Deep Research and Gemini Deep Research (see Platforms and tools) |
| **Browser and computer-use agents** | Offered by several providers, usually on paid tiers; some built into AI-enabled web browsers |
| **Coding agents** | Offered by most major providers and many developer tools |
| **Skills and instruction files** | Reusable task instructions (skills) and project instruction files such as [`AGENTS.md`](https://agents.md/) are supported by several agent tools |

## Regulation and deadlines

*Section last checked: December 2026*

| Item | Status and dates | Source |
| --- | --- | --- |
| **EU AI Act** | Regulation (EU) 2024/1689. In force since August 1, 2024. Prohibitions apply since February 2025 and general-purpose AI model obligations since August 2025. | [Official Journal text (EUR-Lex)](https://eur-lex.europa.eu/eli/reg/2024/1689/oj); [European Commission](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai) |
| **EU AI Omnibus** | Regulation (EU) 2026/1744, signed July 8, 2026, published in the Official Journal on July 24, 2026 and in force since July 27, 2026. High-risk obligations now apply from **December 2, 2027** for stand-alone (Annex III) systems and **August 2, 2028** for systems built into products covered by EU product legislation (Annex I). | [Official Journal text (EUR-Lex)](https://eur-lex.europa.eu/eli/reg/2026/1744/oj); [European Parliament legislative summary](https://www.europarl.europa.eu/legislative-train/package-digital-package/file-digital-omnibus-on-ai); [Danish Standards summary](https://www.ds.dk/en/news/2026/digital-omnibus-for-ai-approved) |
| **US Executive Order 14365** | Signed December 11, 2025: *Ensuring a National Policy Framework for Artificial Intelligence*. Seeks a national framework that would preempt conflicting state AI laws; directs an AI Litigation Task Force and an evaluation of state laws. The extent of federal preemption remains contested. | [Federal Register](https://www.govinfo.gov/content/pkg/FR-2025-12-16/html/2025-23092.htm) |
| **US DOL AI Literacy Framework** | TEN 07-25, issued February 13, 2026: five foundational content areas, seven delivery principles. | [U.S. Department of Labor](https://www.dol.gov/agencies/eta/advisories/ten-07-25) |
| **EC/OECD AI Literacy Framework** | Final version published June 2026: 19 competences in four domains (Engage with, Create with, Manage and Shape AI), for primary and secondary education. | [AILit Framework](https://ailiteracyframework.org/) |
| **NIST AI Risk Management Framework** | AI RMF 1.0, January 2023; voluntary. | [NIST](https://www.nist.gov/itl/ai-risk-management-framework); [NIST AI 100-1](https://doi.org/10.6028/NIST.AI.100-1) |

## Change log

| Date | Section | Change |
| --- | --- | --- |
| December 2026 | Models; Platforms; Agents; Regulation | Corrections from the December 2026 audit: products listed as applications, open-weight status described per release, NotebookLM separated from the Gemini app, documentation links added, primary legal sources added. Section review dates unchanged. |
| December 2026 | All | Page created for the 2027 Edition. Product tables migrated from the 2025 edition's Module 7 snapshot (August 2026) and extended with open-weight families; regulation and agents sections added. |
