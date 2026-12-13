(module-context)=
# Module 8: Context Engineering

*Last reviewed: December 2026 · Video parts: 4*

An AI system can only work with what it can see. **Context** is everything available to the model when it responds or acts: instructions, the conversation so far, attached documents, retrieved information, connected data, saved memory and the results of tools. **Context engineering** is the practice of designing and managing that information environment.

Prompt engineering ({ref}`module-prompting`) focuses on how you formulate a request, which may include instructions, examples and documents. Context engineering is about **the whole information environment around the request**, including what persists and what is gathered automatically, and it matters even more when agents ({ref}`module-agents`) gather information and act on it over many steps. The central idea of this module: **better context is not more context. It is the right information, from trustworthy sources, in a form the system can use.**

## Learning objectives

By the end of this module, you will be able to:

- Explain what context is and why it shapes AI output and behavior.
- Apply core context techniques: role design, instruction layering, priming with examples, chaining, output shaping and exclusions.
- Explain retrieval-augmented generation (RAG) and when to use documents, retrieval or connectors.
- Design persistent context: personalized instructions, memory, personalized assistants and workspaces.
- Evaluate context quality and recognize irrelevant, conflicting, outdated, oversized or malicious context.

## Part I — Foundations of Context Engineering

```{admonition} 🎬 Video — Part I: Foundations of Context Engineering
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Why context matters

A model's response depends on what is in its **context window** ({ref}`module-genai`). By shaping that context you can:

- ground answers in authoritative sources and reduce hallucination;
- adapt the system to a role, audience and purpose;
- make results consistent and repeatable across people and sessions.

| | Prompt engineering | Context engineering |
| --- | --- | --- |
| Focus | Formulating the request: instructions, examples, attached material | Designing and managing the whole information environment |
| Scope | A request, which may span several messages and include documents and prior exchanges | Everything the system can see over time: instructions, documents, retrieval, memory, tool results |
| Goal | A better response to the task at hand | Consistent, grounded results across tasks and sessions |
| Analogy | Writing a recipe | Stocking and organizing the kitchen |

The two overlap: a prompt is part of the context, and many techniques below are used in both.

### Core techniques

1. **Role design** — define the AI's role and purpose.
   ```
   You are an experienced data storyteller helping a university explain research findings to a general audience. Use clear language and avoid jargon.
   ```
   Typed into a chat, this is **user-provided role prompting**: it is part of your message, and the model weighs it alongside everything else in the conversation. It is not a **system instruction**. System instructions are set at the application level, by the developer of an application or in a configured assistant or workspace, and are usually given higher priority than user messages. Part III shows where you can set persistent instructions yourself.

2. **Instruction layering** — combine role, task, format and goal. Use the GAO report {download}`Generative AI Use and Management at Federal Agencies <data/gao_25_107653.pdf>`:
   ```
   Act as a policy analyst. Summarize the attached report in bullet points, then write a 100-word executive summary on how agencies manage generative AI risks.
   ```

3. **Priming with examples** — provide a model of what good looks like.
   ```
   Below is a strong research abstract (Abstract 1, from de Castro, 2007). Rewrite Abstract 2 using the same structure and tone.

   Abstract 1: Natural computing is a terminology introduced to encompass three classes of methods: (1) those that take inspiration from nature for the development of novel problem-solving techniques; (2) those that are based on the use of computers to synthesize natural phenomena; and (3) those that employ natural materials (e.g., molecules) to compute. The main fields of research that compose these three branches are the artificial neural networks, evolutionary algorithms, swarm intelligence, artificial immune systems, fractal geometry, artificial life, DNA computing, and quantum computing, among others. This paper provides an overview of the fundamentals of natural computing, particularly the fields listed above, emphasising the biological motivation, some design principles, their scope of applications, current research trends and open problems.

   Abstract 2: Context engineering is a new thing people are doing to get better results from AI models. It's about giving the AI enough background and examples so it understands what you want. You can do this by stacking instructions, using roles, or adding examples. People use it in education, creative writing, and research. This paper explains some methods and shows cases where it works well.
   ```

4. **Chained prompts** — break a complex task into stages, each building on the last.
   ```
   Step 1: List the key challenges of AI ethics in higher education.
   Step 2: For each challenge, propose one institutional policy response.
   Step 3: Summarize the recommendations in a 150-word brief.
   ```

5. **Output shaping** — specify tone, style and length.
   ```
   Write the introduction as if for a university newsletter: friendly, professional and under 120 words.
   ```

6. **Exclusions (negative context)** — state what to leave out.
   ```
   Summarize the benefits of generative AI in healthcare. Do not discuss patient data privacy or regulation; those are covered separately.
   ```

7. **Multimodal context** — combine text with images or data. Use the {download}`bubble charts <images/Figure_5_7_Bubble_Chart.jpg>` (from L. N. de Castro, *Exploratory Data Analysis: Descriptive Analysis, Visualization, and Dashboard Design*, CRC Press, 2026):
   ```
   Analyze the attached bubble charts for the Gapminder and Auto MPG datasets. For each, write a paragraph on what can be observed, referring to specific features of the chart.
   ```

![Seven core context engineering techniques: role design (in a chat, a user-provided role prompt, not a system instruction), instruction layering, priming with examples, chained prompts, output shaping, exclusions and multimodal context; plus knowledge sources (attached documents, retrieval and connectors), with the note that retrieval is not verification](images/ContextEngineering2027.png)

## Part II — Knowledge and Information Retrieval

```{admonition} 🎬 Video — Part II: Knowledge and Information Retrieval
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Three ways to give AI knowledge

| Approach | How it works | Best when |
| --- | --- | --- |
| **Attach documents** | You add the files to the conversation or workspace | A few known documents; you choose exactly what the AI sees |
| **Retrieval (RAG)** | The system searches a collection or the web and adds relevant passages | A large collection, or current information |
| **Connectors** | The system reads live data from a service such as email, files or a database | Information that changes and lives in other systems |

Connectors and the Model Context Protocol, the standard many of them use, are explained in {ref}`module-agents`. Here the focus is on them as **sources of context**: what they bring in, and whether it can be trusted.

### Retrieval-augmented generation (RAG)

RAG works in two steps:

1. **Retrieve** passages relevant to the question from documents or the web.
2. **Generate** an answer using those passages together with the model's general knowledge.

RAG grounds answers in sources and allows current information, but **retrieval is not verification**. The system may retrieve the wrong passage, a weak source, or nothing relevant, and may still produce a confident answer.

### Exercise 1 — Source-grounded answering: experiencing the retrieve-and-generate workflow

*Recommended · about 30 minutes*

This exercise lets you experience the **principle** of RAG: first find the relevant passages, then generate an answer from them. It does **not** show how your tool works internally. When you upload a short document, many applications place the whole document in the context window instead of retrieving passages from it, and from the outside you cannot tell which happened. What you practice here, grounding answers in a source and checking quotations, is valuable either way.

Download {download}`Ethics and Governance of AI for Health: Guidance on Large Multi-Modal Models <data/WHO_Ethics_and_Governance_2025.pdf>` (WHO, 2025) and attach it.

```
Step 1 — Retrieve: From the attached report only, find the passages about governance challenges in using AI for healthcare diagnostics. Quote 3 to 5 sentences verbatim with the page or section for each.
Step 2 — Label: Present them under the heading "Retrieved content". Do not paraphrase or add material.
Step 3 — Generate: Under "Generated summary", write three sentences on the main challenges, using only the retrieved passages.
```

Then: **open the document and check every quotation.** Note any the model altered, merged or invented. Explain how this differs from priming, where you supply the passage yourself. Then check your tool's documentation: does it say whether uploaded files are retrieved in passages or read in full?

## Part III — Persistent and Personalized Context

```{admonition} 🎬 Video — Part III: Persistent and Personalized Context
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

Some context is set once and reused: in every conversation, for every user of a tool, or across a team.

### Four forms of persistent context

| Form | What it is | Example |
| --- | --- | --- |
| **Personalized instructions** | Standing guidance about you and how to respond, applied to every conversation in an assistant or workspace | "I teach 8th-grade science. Keep answers short and suggest one classroom activity." |
| **Memory** | Facts the application saves from your conversations and adds to future ones | The assistant remembers your department and preferred citation style |
| **Personalized assistants** | A configured assistant with a role, instructions and a knowledge base, often shared with others | A course assistant that answers questions from the syllabus |
| **Workspaces (projects)** | A persistent space that groups conversations, files, instructions and sometimes collaborators | A project that holds all materials for a grant proposal |

**Skills** ({ref}`module-agents`) are related but different: a skill is a reusable procedure for one kind of task that an agent loads when needed; personalized instructions apply to every conversation.

### Memory and privacy

Memory makes assistants more useful and also stores information about you. Know whether memory is on, review what is saved, delete what should not be kept, and use temporary or incognito modes for sensitive topics. In shared or organizational tools, ask who else can see stored context.

Four operations are often confused. They are not equivalent, and each tool implements them differently:

| Operation | What it does | What it does not necessarily do |
| --- | --- | --- |
| **Removing information from the current context** | Starting a new conversation, or editing out a message, so the model no longer sees it | Delete the stored conversation |
| **Deleting a stored conversation** | Removes it from your history | Delete facts already saved to memory, or copies the provider keeps for a retention period |
| **Deleting persistent memory** | Removes saved facts so they are not added to future conversations | Delete the conversations they came from |
| **Excluding data from future training** | Stops your data being used to train future models | Delete anything already stored, or affect models already trained |

Check your tool's documentation for what each setting actually does.

### Personalized assistants

Use a personalized assistant for a **single, repeatable purpose**, often for other people: answering course questions, tutoring on a topic, guiding customers.

**How to build one:** define the role; write the instructions; add a knowledge base; add conversation starters; test with real questions, including ones the knowledge base cannot answer.

(context-workspaces)=
### Workspaces

Use a workspace for **ongoing work that grows over time**: organizing research, managing a project, developing a course, preparing a proposal. A workspace holds files, instructions and conversations together, so each new conversation starts with the right context.

| Scenario | Personalized assistant | Workspace |
| --- | :---: | :---: |
| Answering the same kind of question for many users | ✓ | |
| Your own research and knowledge management | | ✓ |
| Rapid prototype of a chatbot | ✓ | |
| Team collaboration on documents | | ✓ |
| Organizing a multi-step project over weeks | | ✓ |

### Capabilities to look for across platforms

Product names change, but the capabilities are similar across major platforms. Current names are in the {ref}`landscape-snapshot`.

| Capability | What it lets you do |
| --- | --- |
| Configurable assistant | Save a role, instructions and knowledge for reuse and sharing |
| Workspace or project | Keep files, instructions and conversations together |
| Source-grounded notebook | Ask questions that the tool is designed to answer from documents you upload; answers can still include unsupported content and need checking |
| Memory | Carry facts about you across conversations |
| Connectors | Bring in live data from other services |

### Exercise 2: build a course assistant

*Recommended · about 40 minutes*

Some platforms offer configurable assistants only on paid plans. **No-subscription alternative:** in a normal chat, paste the role and instructions below as your first message, followed by the text of two or three pages of this book, then continue with steps 3–5. Save the instructions in a text file so you can reuse them. You will be practicing the same skill; the only difference is that you must paste the context again in each new conversation.

Create a personalized assistant for the AI Literacy Program using this book's pages as the knowledge base (download pages as PDF from the top menu).

1. **Role:** "You are the AI Literacy Teaching Assistant for the FGCU AI Academy's AI Literacy Program."
2. **Instructions** (adapt):
   ```
   1. Guide learners through the ten modules; explain concepts clearly with short examples.
   2. Answer only from the uploaded materials; if the answer is not there, say so and suggest where to look.
   3. Keep explanations vendor-neutral; product details belong to the Landscape Snapshot.
   4. Encourage responsible use: highlight limitations, bias and the need to verify.
   5. When information may have changed, say so and suggest how to verify it.
   ```
3. **Conversation starters:** "Give me an overview of the ten modules." "What is the difference between an AI agent and agentic AI?"
4. **Test** with questions it should answer, questions it should not be able to answer (for example, the date of next week's class), and one question with a false premise.
5. **Evaluate:** Did it stay within its sources? Did it invent anything? What would you change in its instructions?

### Exercise 3: set up a workspace for your own project

*Optional · about 40 minutes*

Create a workspace for a real piece of ongoing work (a course, a research topic, a project at work).

```{important}
**Check before you upload.** Apply question 2 of the {ref}`responsible-use checklist <responsible-use-checklist>` to every document: *Am I allowed to share this information with this tool?* Do not upload unpublished research data, student or patient records, personnel files, confidential business documents or anything under a non-disclosure agreement unless your institution has approved this tool for that data. If in doubt, use public or synthetic documents instead, such as published papers, public reports or the materials supplied in this book.
```

**No-subscription alternative:** if your tool has no workspaces or projects, use a normal chat: paste your standing instructions and the key excerpts as the first message, and keep them in a text file to reuse.

Add three to five documents you are authorized to share, and instructions. Then test it: ask for a summary of connections across documents, a list of open questions, and a draft update memo. Record what improved compared with an empty conversation.

## Part IV — Context Quality and Management

```{admonition} 🎬 Video — Part IV: Context Quality and Management
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

Adding information does not automatically improve results. Context can hurt as easily as it helps.

| Context problem | What happens | What to do |
| --- | --- | --- |
| **Irrelevant** | The model is distracted or mixes in unrelated material | Include only what the task needs |
| **Conflicting** | Two sources disagree; the model picks one silently or blends them | Resolve conflicts yourself, or state which source takes priority |
| **Outdated** | Old policies, prices or data are treated as current | Date your sources; remove superseded versions |
| **Incomplete** | Key facts are missing, so the model fills gaps with guesses | Check coverage; tell the model to say what is missing |
| **Too large** | Important details are overlooked in a very long context | Select, summarize or split; put key instructions where they will be seen |
| **Malicious** | Hidden instructions in a document or page try to redirect the AI (prompt injection, {ref}`module-agents`) | Treat external content as data, not instructions; review agent actions |

### Practical habits

- **Curate:** choose sources deliberately; fewer, better sources beat many weak ones.
- **Set source priorities:** "If the policy document and the FAQ disagree, follow the policy document."
- **Check use:** ask the system which source supports each claim, then check that the source really says it.
- **Maintain:** review instructions, knowledge bases and memory regularly; remove what is outdated.

## 🛠 Core activity: fix the context

*Required · about 45 minutes*

Download {download}`the context exercise files <data/context_exercise.zip>`: a small knowledge base for a fictional university student services office. It contains a current policy, an outdated version of the same policy, an FAQ that conflicts with the current policy on one point, and an unrelated document.

1. Upload all four files and ask: *"A student submitted a late-withdrawal request 10 days after the deadline because of a documented medical emergency. Can it be approved, and who decides?"* Record the answer.
2. Identify every context problem in the set.
3. Fix the context: remove, prioritize or annotate. Ask again.
4. Report what changed and why.

*This activity counts toward the practical exercise grade. Any free assistant that accepts file uploads is sufficient; an accessible version uses pasted text.*

## Evaluate and use responsibly

- **Verification step:** for grounded answers, check that each key claim actually appears in the cited source.
- **Responsible-use check:** before adding documents, connectors or memory, ask question 2 of the {ref}`responsible-use checklist <responsible-use-checklist>`: *Am I allowed to share this information with this tool?* Context you add may be stored.

## Knowledge check

1. What is the difference between prompt engineering and context engineering?
2. What are the two steps of RAG, and why is retrieval not the same as verification?
3. When is a workspace better than a personalized assistant?
4. How do personalized instructions differ from skills?
5. Name three problems that can make context harmful.

```{dropdown} Answers
1. Prompt engineering concerns how a request is formulated, including its instructions, examples and attached material; context engineering concerns designing and managing the whole information environment the system sees, including persistent instructions, retrieval, memory and tool results.
2. Retrieve relevant passages, then generate an answer using them. Retrieval can return wrong, weak or irrelevant material, which still needs checking.
3. For ongoing, evolving work that involves many files and conversations, often with collaborators.
4. Personalized instructions are standing guidance applied to every conversation; a skill is a reusable procedure an agent loads for a specific kind of task.
5. Any three of: irrelevant, conflicting, outdated, incomplete, too large, malicious.
```

## Key takeaways and reflection

- Context is everything the model can see; design it deliberately.
- Choose between attached documents, retrieval and connectors for the task.
- Persistent context (instructions, memory, assistants, workspaces) saves effort and must be maintained and protected.
- More context is not better context: curate, prioritize and check.

> Look at one AI tool you use regularly. What context does it have about you, and is all of it still accurate and appropriate?

## Further reading

- de Castro, L. N. (2007). Fundamentals of natural computing: an overview. *Physics of Life Reviews*, 4(1), 1–36. https://doi.org/10.1016/j.plrev.2006.10.002
- Lewis, P., et al. (2020). Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. *Advances in Neural Information Processing Systems*, 33.
- Liu, N. F., et al. (2024). Lost in the Middle: How Language Models Use Long Contexts. *Transactions of the Association for Computational Linguistics*, 12.
- U.S. Government Accountability Office (2025). *Artificial Intelligence: Generative AI Use and Management at Federal Agencies* (GAO-25-107653).
- World Health Organization (2025). *Ethics and Governance of Artificial Intelligence for Health: Guidance on Large Multi-Modal Models*.
- de Castro, L. N. (2026). *Exploratory Data Analysis: Descriptive Analysis, Visualization, and Dashboard Design*. CRC Press.
