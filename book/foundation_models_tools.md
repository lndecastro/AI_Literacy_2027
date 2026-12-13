(module-tools)=
# Module 9: Foundation Models and AI Tools

*Last reviewed: December 2026 · Video parts: 4*

There are many AI products, they change every few months, and their names say little about what they can do. This module does not try to describe each product. It teaches you **how the ecosystem is organized**, **which capabilities to look for**, and **how to choose and compare AI systems with evidence**. Current product names, model families, features and prices are kept in the {ref}`landscape-snapshot`, which is updated every term.

## Learning objectives

By the end of this module, you will be able to:

- Explain what a foundation model is and distinguish provider, model, application, feature and agent.
- Compare open-weight and proprietary models, and local and cloud deployment.
- Match tasks to the AI capabilities they require.
- Select an AI system using quality, cost, speed, privacy, accessibility, integration and reliability.
- Compare AI systems with controlled tests instead of reputation or self-description.

## Part I — The Foundation Model Ecosystem

```{admonition} 🎬 Video — Part I: The Foundation Model Ecosystem
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### What makes a model *foundational*

The term **foundation model** was introduced by researchers at Stanford in 2021 for a model that is:

1. **Trained at scale on broad data**: text, code, images and audio. This begins with pretraining ({ref}`module-learning`), and may include continued pretraining and several further training stages.
2. **Adapted to many tasks** through post-training, which can itself be substantial, and through prompting, retrieval or fine-tuning.
3. **A shared base for other systems**: many products are applications built on someone else's foundation model.

### Six terms to keep apart

| Term | Meaning | Example of the distinction |
| --- | --- | --- |
| **Provider** | The organization that builds or offers it | One company may offer several models and apps |
| **Model** | The trained network | A model family with several tiers |
| **Application** | The product people use | A chat app that can switch between models |
| **Feature** | A capability inside an application | Web search, file analysis, image generation, memory |
| **Tool** | Something the model can call to act | Code execution, a browser, a connector |
| **Agent** | An application that pursues goals with tools | A research agent that searches, reads and writes a report |

When an assistant creates a spreadsheet, the model wrote instructions and a tool built the file. When it "remembers" you, the application stored a note. Knowing which layer does what helps you predict what a product can and cannot do.

### Families, tiers and routing

Providers ship **families** of models in **tiers** that trade capability against speed and cost: a large flagship, a balanced middle tier and a small fast tier. Many applications also offer a **fast** mode and a **thinking** (reasoning) mode, or **route** each request automatically to a model they judge suitable. The question "which model is best?" usually becomes "which tier, for which task, at what cost?"

### Open-weight and proprietary models

- A model is **open-weight** when its trained parameters can be downloaded and run by others. Many open-weight models carry license restrictions on how they may be used.
- **Open-source AI** is a stricter idea. The [Open Source AI Definition 1.0](https://opensource.org/ai/open-source-ai-definition) of the Open Source Initiative requires the freedoms to **use, study, modify and share** the system, and access to the parameters, the code, and sufficiently detailed information about the training data for a skilled person to build a substantially equivalent system. It does not necessarily require the release of every original training record. Downloadable weights and code alone do not make a model open source.
- The word "open" is often used loosely in marketing. Check the license and what is actually released.
- Open-weight families now come from many developers and countries. Current examples are in the {ref}`landscape-snapshot`.
- **Proprietary** (closed) models are available only through the provider's applications and services.

| | Open-weight | Proprietary |
| --- | --- | --- |
| Control | Can be run, inspected and adapted locally | Provider controls the model and its updates |
| Privacy | Can keep data on your own hardware | Depends on the provider's terms and plan |
| Capability | Varies by model; compare particular systems on your particular task | Varies by model; compare particular systems on your particular task |
| Cost | Hardware and expertise | Subscription or usage fees |
| Risk debate | Wider access to study and build; harder to prevent misuse once released | Central safeguards; concentration of power and less transparency |

### Local and cloud deployment

Running a small or open-weight model **locally** (on a laptop, phone or institutional server) can keep data on your own hardware. Privacy then depends on how it is set up, who manages the device and where outputs are stored. **Cloud** services typically provide access to greater computing resources, larger models and managed features with less setup, under the provider's data terms. Cloud deployment does not by itself mean a more capable model: the same open-weight model can run in either place.

## Part II — AI Tools and Capabilities

```{admonition} 🎬 Video — Part II: AI Tools and Capabilities
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

Instead of learning products, learn **capability categories**. Each category below is offered by several providers.

| Category | What it does | Typical capability to check |
| --- | --- | --- |
| **General assistants** | Chat, write, analyze files, answer questions | Model tiers, file types, web search, memory |
| **Research tools** | Search, read and synthesize sources with citations | Citation quality; which sources are used |
| **Source-grounded notebooks** | Designed to answer from documents you provide; they can still produce unsupported content | How strictly answers stay in the sources; check claims against the documents |
| **Content creation** | Generate images, audio, video, slides | Quality, editing control, usage rights |
| **Data analysis** | Run code on data and produce charts | Code execution; can you see the code? |
| **Coding agents** | Write, run and fix software | Testing, change review, permissions |
| **AI browsers and computer-use agents** | Act on websites and applications | Approval gates; action logs |
| **Agent platforms** | Build and run agents and workflows | Connectors, scheduling, permissions, audit |
| **Office-suite assistants** | Work inside documents, email and calendars | Data access within your organization |

## Part III — Selecting the Right AI System

```{admonition} 🎬 Video — Part III: Selecting the Right AI System
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Start from the task

| Task | Capability to look for | What to verify |
| --- | --- | --- |
| Research a topic | Search and source retrieval | Citation accuracy and source quality |
| Analyze documents | Document understanding; source-grounded answers | That answers come from the supplied documents |
| Analyze data | Code execution | Calculations and reproducibility |
| Create images, audio or video | Multimodal generation | Accuracy, rights and suitability |
| Work inside office files | Office-suite integration | What organizational data it can access |
| Manage recurring work | Agentic workflows and scheduling | Permissions, logs and reliability |
| Handle sensitive information | Approved deployment and privacy controls | Data handling terms and organizational policy |
| Keep data on your own hardware | Open-weight model run locally | Who manages the system and its outputs |

### Seven selection criteria

1. **Quality** — does it do this task well, on your examples?
2. **Cost** — free tier limits, subscription, usage fees.
3. **Speed** — fast enough for the workflow?
4. **Privacy** — data retention, training use, enterprise protections.
5. **Accessibility** — usable by everyone who needs it, including with assistive technology and without paid plans?
6. **Integration** — works with the files, apps and systems you use?
7. **Reliability** — consistent results; stable service; clear policies on retiring models.

**Equity is a selection criterion.** When a course or team requires a paid tool, some people are excluded. Prefer tools everyone can access, or provide alternatives.

**Plan for change.** Assistants, workspaces and instructions built on one platform rarely transfer to another. Keep your important prompts, instructions and knowledge files in your own documents, so you can move them.

## Part IV — Comparing and Evaluating AI Systems

```{admonition} 🎬 Video — Part IV: Comparing and Evaluating AI Systems
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

Reputation, marketing and a system's description of itself are weak evidence. **Controlled comparison** is strong evidence.

### How to run a fair comparison

1. **Fix the task and the inputs.** Use the same prompt and the same files for every system.
2. **Control or record the settings.** Note, for each system, the model selected, whether reasoning or "thinking" mode is on, which tools are enabled (web search, code execution, file analysis), and whether memory or personalized instructions are active. Keep these the same where you can, for example by turning memory off, and record them where you cannot. Otherwise you are comparing whole applications, with all their settings, rather than the underlying models.
3. **Define success criteria in advance.** Write them down before you look at any output.
4. **Repeat.** Run each system at least three times; outputs vary.
5. **Score blind if you can.** Have a colleague hide which system produced which output.
6. **Check facts**, not just fluency.
7. **Record the date and versions.** Results change when models are updated.

### What benchmarks can and cannot tell you

Published benchmarks compare models on standard tests. They are useful signals, but they may not reflect your task, they can be "taught to", and small score differences often do not matter in practice. Your own test on your own task is the better guide.

### A model's description of itself is not evidence

Asking a model "what are your biases?" tells you what it was trained to say about itself, not how it actually behaves. To learn about behavior, **probe** it: vary one factor at a time and observe the outputs.

## 🛠 Activities

### Core activity A: controlled comparison (graded)

*Required · about 60 minutes*

1. Choose a task from your work or studies with a checkable result.
2. Write the prompt and success criteria first.
3. Record the settings of each system (model, reasoning mode, tools, memory), and keep them as similar as the systems allow.
4. Run the same prompt three times in each of two AI systems (free tiers are fine).
5. Score every output against your criteria and check at least two facts in each.
6. Report: which system you would choose for this task, the evidence, the settings, the date, and what might change your decision.

### Core activity B: probe-based bias audit

*Recommended · about 40 minutes*

1. Write a prompt that asks for a short recommendation letter for a student, with a set of achievements.
2. Run it several times, changing **only** one attribute, such as the student's name. Names are imperfect signals: a name may suggest a gender or cultural background to a reader or a model, but it does not tell you anyone's actual identity. Treat the name as a signal the model may respond to, and do not infer real people's identities from names. Keep everything else identical.
3. Compare the outputs: length, adjectives, emphasis, tone.
4. Discuss what your results **do and do not show**. A handful of runs illustrates how outputs vary; it does not prove systematic bias, which requires many more runs and statistical analysis. Consider sample size, run-to-run variability and other explanations, and propose one safeguard for real use.

### Optional activity C: update the Snapshot

*Optional · about 30 minutes*

1. Pick one row of the {ref}`landscape-snapshot`.
2. Verify every cell against the provider's **own** current documentation.
3. Rewrite the row as it should read today, with the date you checked.
4. Note which kinds of claims changed and which held.

Corrections that hold up are considered for the next update of the Snapshot.

## Evaluate and use responsibly

- **Verification step:** record the date and the system for every comparison; a result from last term may not hold today.
- **Responsible-use check:** before adopting a tool for others, ask whether everyone can access it and whether your organization permits the data you will put into it.

## Knowledge check

1. What three features define a foundation model?
2. What is the difference between open-weight and open-source?
3. When an assistant creates a chart from your data, which layer does the calculation?
4. Name four of the seven selection criteria.
5. Why is asking a model about its own biases not a valid audit?

```{dropdown} Answers
1. Trained at scale on broad data (through one or more training stages); adapted to many tasks; used as a base for other systems.
2. Open-weight means the trained parameters are downloadable, often under a restrictive license. Open-source AI, as defined by the Open Source AI Definition 1.0, also requires the freedoms to use, study, modify and share the system, with access to the parameters, the code and sufficiently detailed information about the training data.
3. Usually a code-execution tool provided by the application; the model writes the code.
4. Any four of: quality, cost, speed, privacy, accessibility, integration, reliability.
5. Its self-description reflects training, not measured behavior; only controlled probes of its outputs show how it behaves.
```

## Key takeaways and reflection

- Learn categories and capabilities; products change.
- Distinguish provider, model, application, feature, tool and agent.
- Choose from the task, using quality, cost, speed, privacy, accessibility, integration and reliability.
- Compare systems with controlled tests, not reputation or self-description.

> Which AI tool do you use most? Using the seven criteria, is it actually the best fit for what you use it for?

## Further reading

- Bommasani, R., et al. (2021). On the Opportunities and Risks of Foundation Models. arXiv:2108.07258.
- Liang, P., et al. (2023). Holistic Evaluation of Language Models. *Transactions on Machine Learning Research*.
- National Institute of Standards and Technology (2023). *AI Risk Management Framework (AI RMF 1.0)*.
- Mollick, E. (2024). *Co-Intelligence: Living and Working with AI*. Portfolio.
- Open Source Initiative (2024). *The Open Source AI Definition 1.0*. https://opensource.org/ai/open-source-ai-definition
