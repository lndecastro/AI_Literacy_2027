(module-prompting)=
# Module 6: Fundamentals of Prompt Engineering

*Last reviewed: December 2026 · Video parts: 4*

A prompt is what you ask an AI system to do. Prompt engineering is the practice of asking well: stating what you need clearly enough that the system can produce a useful, reliable result, and checking whether it did. As models have improved, clever wording tricks matter less. What matters more is the same thing that makes a good brief for a human colleague: a clear goal, the right context, examples where useful, and a way to tell whether the result is good.

This module is judged by **results, not by how elaborate the prompt is**. A short prompt that reliably produces what you need is better than a long one that does not.

## Learning objectives

By the end of this module, you will be able to:

- Write a clear prompt brief with goal, audience, context, constraints, output format and success criteria.
- Choose among prompting techniques (zero-shot, few-shot, role, decomposition and reasoning) for a task.
- Iterate on a prompt and troubleshoot poor outputs.
- Distinguish **reverse prompting** from **meta-prompting**, and use both.
- Prompt with images, voice and other media.
- Evaluate prompt-output pairs for relevance, completeness, accuracy and reproducibility.

```{admonition} A first word about context
:class: tip
Everything the model can see when it answers is called its **context**: your prompt, the conversation so far, any files you attach and any instructions saved in the tool. This module focuses on the prompt itself. {ref}`module-context` shows how to design and manage the rest of the context.
```

## Part I — Communicating with AI

```{admonition} 🎬 Video — Part I: Communicating with AI
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Anatomy of a prompt

A good prompt typically contains:

1. **Instruction** — what you want done. *"Summarize the text below in three bullet points."*
2. **Context** — background or framing. *"The summary is for parents of first-year students."*
3. **Input data** — the material to work on. *"Text: …"*
4. **Output format** — the shape of the answer. *"Bullet points, under 60 words in total."*

![Anatomy of a prompt in four numbered parts: 1 instruction (the task), 2 context (background information), 3 input data (the material to process), 4 output format (the desired structure)](images/PromptAnatomy.png)

### From prompt to brief

For anything beyond a quick question, write a **brief**. It adds what a capable colleague would need to do the task well without asking you questions:

| Element | Question it answers | Example |
| --- | --- | --- |
| **Goal** | What is this for? | "So that parents understand the new AI policy" |
| **Audience** | Who will read it? | "Parents with no technical background" |
| **Context** | What does the AI need to know? | "The policy is attached; parents worry about cheating" |
| **Constraints** | What must it do or avoid? | "Do not add rules that are not in the policy" |
| **Format** | What shape should the answer take? | "A 150-word email with a subject line" |
| **Examples** | What does good look like? | "Here is last year's parent email" |
| **Success criteria** | How will we judge it? | "Every rule matches the policy; reading level grade 8" |
| **Verification** | How will we check it? | "Quote the policy section for each rule" |

### Exercise 1: deconstruct and improve this prompt

*Recommended · about 15 minutes*

```
You are a legal assistant. Given the client's message, extract the key legal issue and relevant date in bullet points.

Message:
I was evicted without notice on June 3rd even though I paid rent until July...
```

1. Identify the instruction, context, input data and output format.
2. Rewrite it as a brief: add the goal, audience, constraints and success criteria.
3. Run both versions and compare.

## Part II — Prompting Techniques

```{admonition} 🎬 Video — Part II: Prompting Techniques
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Common techniques

**Zero-shot** — the instruction and input only, with no examples.
```
Translate the following sentence into Portuguese: "How are you?"
```

**Few-shot** — include examples of the input and output you want.
```
Translate the following:
English: Good morning → Portuguese: Bom dia
English: See you tomorrow → Portuguese: Até amanhã
English: Good night → Portuguese:
```

**Role** — assign a perspective to guide tone and focus.
```
You are a career coach. Give me advice on how to negotiate a salary raise.
```

**Decomposition** — break a complex task into explicit steps.
```
1. List the three countries with the highest total sales.
2. For each, identify the product that contributes most.
3. Suggest one action for the sales team, based only on steps 1 and 2.
```

**Reasoning prompts** — ask the model to work through a problem step by step before answering (often called *chain-of-thought*).
```
What is the square root of 144? Explain the steps before giving the answer.
```

A prompt can use several techniques at once.

![Five prompt types: instructional (directly ask for a task), role-based (assign an identity or role), chain-of-thought (encourage step-by-step reasoning), zero-shot (instruction and input with no examples) and few-shot (include input–output examples)](images/PromptTypes.png)

| Technique | Good for | Example |
| --- | --- | --- |
| Zero-shot | Clear, common tasks | "Summarize this paragraph." |
| Few-shot | A specific format or style | "Here are two examples of our product descriptions…" |
| Role | Tone and perspective | "You are a financial advisor…" |
| Decomposition | Multi-step tasks | "First…, then…, finally…" |
| Reasoning | Problems with several steps | "Work through this before answering." |

### Reasoning: what has changed

When the technique was introduced, asking a model to "think step by step" often improved accuracy noticeably. Research by the Wharton Generative AI Labs (2025) found that the value now **depends on the model**:

- For models without built-in reasoning, it still tends to help on average, but can make answers more variable.
- For **reasoning models**, which already work through problems before answering, explicitly requesting step-by-step thinking adds little accuracy and costs noticeably more time.

**Practical rule:** with a reasoning model, do not ask for a long chain of thought for its own sake. Ask for what *you* need in order to check the answer: the calculation, the assumptions, the evidence and the verification steps.

### Exercise 2: reasoning on or off

*Optional · about 20 minutes*

1. Choose a multi-step problem with a checkable answer (for example, a percentage calculation from a small table, or a scheduling puzzle).
2. Choose **one** of these two comparisons. They test different things, so do not mix them:
   - **Version A — the model's reasoning mode.** Use exactly the same prompt with reasoning (or "thinking") mode **on**, then **off**. Only the mode changes. Use this version if your tool offers both modes.
   - **Version B — the wording of the prompt.** With the mode unchanged, compare a direct prompt with the same prompt plus "work through this step by step before answering". Only the wording changes. Use this version if your tool has no reasoning mode.
3. Run each condition **three times** in new conversations.
4. Record for each run: Was the answer correct? How long did it take? Was the explanation useful for checking it? State which version you ran, because the conclusions are not interchangeable.

### Exercise 3: prompt patterns on a dataset

*Recommended · about 45 minutes*

Use {download}`FinancialSample.xlsx <data/FinancialSample.xlsx>` (Microsoft's public Power BI sample of sales by product, country, segment and month). Upload it to an assistant that can analyze files, and run each prompt in a new conversation.

To compare **techniques** fairly, the analytical task must stay the same. Every prompt below asks for the same four things; only the prompting technique changes:

- the three countries with the highest total sales;
- the total sales for each;
- which customer segment contributes most to sales in each of those three countries;
- a method for verifying the totals.

```{tip}
In this spreadsheet the sales column is named ` Sales`, with a **leading space**. If an assistant's code fails with a "column not found" error, this is the likely reason.
```

**1. Instructional**
```
Using the attached dataset, list the three countries with the highest total sales
and give the total sales for each. For each of those countries, state which customer
segment contributes most to its sales. Then tell me how I can verify the totals myself.
```
**2. Role and audience**
```
You are a financial analyst preparing a short executive summary.
Using the attached dataset, identify the three countries with the highest total sales
and give the total sales for each. For each of those countries, state which customer
segment contributes most to its sales. Tell me how I can verify the totals myself.
Write bullet points suitable for a management report.
```
**3. Decomposition with verification**
```
1. Compute total sales per country from the attached dataset, using code if you can.
2. Rank the countries in descending order and give the totals for the top three.
3. For each of those three countries, identify the customer segment that contributes most to its sales.
4. Tell me how I can verify the totals myself.
```
**4. Few-shot**
```
Example of the structure I want, for a different dataset:
- 1. Country A: $1,234,567. Largest segment: Retail.
- 2. Country B: $1,100,200. Largest segment: Wholesale.
- 3. Country C: $998,450. Largest segment: Retail.
- How to verify: sum the Sales column for each country with a pivot table.
Now apply the same structure to the attached dataset.
```

Then **check the top-three totals yourself** in a spreadsheet, and complete:

| Prompt | Correct totals? | Depth of insight | Fit to the task | Notable difference |
| --- | --- | --- | --- | --- |
| Instructional | | | | |
| Role and audience | | | | |
| Decomposition with verification | | | | |
| Few-shot | | | | |

## Part III — Iterative and Multimodal Prompting

```{admonition} 🎬 Video — Part III: Iterative and Multimodal Prompting
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Iteration

Prompting is rarely one-shot. Draft, review the output, refine and test again.

![The iterative prompting process as a four-step cycle: 1 draft an initial prompt, 2 review the output for accuracy, detail, tone and format, 3 refine the prompt, 4 test again and compare, then repeat if needed](images/IterativePrompt.png)

| Version | Prompt |
| --- | --- |
| Poor | Explain the stock market. |
| Iteration 1 | Explain the stock market in simple terms for a high school student, using three key points. |
| Iteration 2 | Explain the stock market in simple terms for a high school student. Use three bullet points and one everyday analogy. Avoid jargon; if you must use a term, define it. |

### Troubleshooting

| Problem | Try |
| --- | --- |
| Too generic | Add audience, purpose and an example |
| Invents facts | "Use only the attached document; say 'not stated' if it is not there"; ask for quotations you can check |
| Misses parts of the task | Number the requirements; ask it to confirm each one at the end |
| Inconsistent across runs | Fix the format; give an example; lower the variety (if the tool allows) |
| Agrees with whatever you say | Ask for the strongest counterargument, or ask the question neutrally |

**Citations can be invented.** A model may produce references that look real but do not exist, or attribute claims to sources that do not contain them. Always open the source and find the claim.

(reverse-prompting)=
### Reverse prompting: from output back to prompt

**Reverse prompting** starts from an output and asks: *what prompt would produce this?* It is an **analysis technique**: you study the structure of a result to learn which prompt elements shape it.

```
Here is an AI-generated output:

[PASTE OUTPUT HERE]

Propose one or more prompts that could have generated it.
Explain your reasoning and how different phrasings would change the response.
```

(meta-prompting)=
### Meta-prompting: asking AI to write the prompt

**Meta-prompting** asks the AI to **design a prompt for you** before you use it. It is a **generation technique**: useful when you know the goal but not the best way to ask.

```
I want to create a one-page study guide on photosynthesis for 9th-grade students.
Write the best prompt I could give an AI assistant to produce it.
Include a role, the audience, the required sections, constraints and success criteria.
Then list two questions you would need me to answer to make the prompt better.
```

| | Reverse prompting | Meta-prompting |
| --- | --- | --- |
| Starts from | An existing output | A goal |
| Produces | Likely prompts behind the output | A new prompt to use |
| Purpose | Analysis and learning | Generation and improvement |
| Main risk | Guesses presented as certain | A polished prompt that misses your real need |

### Exercise 4: reverse prompting, then meta-prompting

*Optional · about 20 minutes*

**Output to analyze:**
```
1. Identify a clear market pain point that your AI solution can address.
2. Build a prototype (MVP) to demonstrate feasibility.
3. Prepare a pitch deck that communicates your value proposition and business model.
```

1. **Reverse prompting:** propose two prompts that could have produced this output, then ask an AI to reverse prompt it and compare.
2. **Meta-prompting:** ask an AI to write the best prompt for "a five-step checklist for students launching an AI startup idea". Run that prompt and evaluate whether its output is better than the one above, and why.

### Prompting beyond text

Many assistants accept and produce images, audio and video.

- **Images as input:** attach a chart, photo or handwritten note and say exactly what to do with it: *"Describe the trend in this chart and state the value for 2024; if a value is unreadable, say so."*
- **Images as output:** describe subject, composition, style, colors and text to include; expect to iterate; check text in images carefully.
- **Voice:** spoken prompts tend to be looser; restate key constraints, and review transcripts of what the assistant heard.
- **Video and audio generation:** specify duration, scenes and style; check for rights and for realistic depictions of real people ({ref}`module-ethics`).

## Part IV — Evaluating Prompt Effectiveness

```{admonition} 🎬 Video — Part IV: Evaluating Prompt Effectiveness
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

Judge a prompt by what it produces.

| Criterion | Question |
| --- | --- |
| **Relevance** | Does the response address the goal? |
| **Completeness** | Does it cover every requirement? |
| **Accuracy** | Are the facts, numbers and citations correct and verifiable? |
| **Clarity and format** | Is it clear and in the requested form? |
| **Reproducibility** | Does the prompt give similarly good results when run again, or by a colleague? |

A simple **comparative test**: run two versions of a prompt three times each on the same task, score each output against your success criteria, and keep the version that scores better on average, not the one that produced the single best answer.

### Techniques to reduce and detect hallucinations

- Provide the source material and say "use only the provided material".
- Tell the model it may answer "I don't know" or "not stated".
- Ask for direct quotations with locations, then check them.
- Ask the model to separate what comes from the source from its own inferences.
- For numbers, ask it to compute with a code tool and show the calculation.

## 🛠 Core activity: write and test a brief

*Required · about 60 minutes*

Choose a real task from your work or studies. Use only material you are allowed to share with the tool.

1. Write a one-line prompt for it.
2. Rewrite it as a full brief using the table in Part I.
3. Run **each version three times**, each in a new conversation, as in the comparative test in Part IV.
4. Score every output against your success criteria, and average the scores for each version. Check at least one fact, number or citation in each output.
5. Submit both prompts, all six outputs (or excerpts), your scores and a three-sentence reflection.

Three runs show how consistent each version is, but they are still a small sample. Treat your conclusion as evidence for this task, not as proof that one prompt is always better.

*This activity counts toward the practical exercise grade. Any free assistant is sufficient.*

## Evaluate and use responsibly

- **Verification step:** for every output you use, check at least one fact, number or citation against its source, and record what you checked. One check is the minimum for these exercises; it does not show that the whole output is reliable. The more an output matters, and the more harm an error could cause, the more of it you should verify.
- **Responsible-use check:** before pasting material into a prompt, ask question 2 of the {ref}`responsible-use checklist <responsible-use-checklist>`: *Am I allowed to share this information with this tool?*

## Knowledge check

1. Name four elements of a prompt brief beyond the instruction.
2. What is the difference between zero-shot and few-shot prompting?
3. Why is asking a reasoning model to "think step by step" often unnecessary?
4. What is the difference between reverse prompting and meta-prompting?
5. What makes a prompt "better" in this module?

```{dropdown} Answers
1. Any four of: goal, audience, context, constraints, format, examples, success criteria, verification.
2. Zero-shot gives no examples; few-shot includes examples of the desired input and output.
3. Reasoning models already work through problems before answering; the explicit request adds little accuracy and costs time.
4. Reverse prompting infers the prompt behind an existing output (analysis); meta-prompting asks AI to write a new prompt for a goal (generation).
5. It reliably produces useful, accurate results for the task, not that it is longer or more elaborate.
```

## Key takeaways and reflection

- A good prompt is a good brief: goal, audience, context, constraints, format, examples and success criteria.
- Techniques are tools; choose them for the task and the model.
- Iterate, troubleshoot and verify; citations and numbers must be checked.
- Judge prompts by their results.

> How is writing a brief for AI similar to delegating a task to a person? Where is it different?

## Further reading

- Meincke, L., Mollick, E. R., Mollick, L., & Shapiro, D. (2025). *Prompting Science Report 2: The Decreasing Value of Chain of Thought in Prompting*. Wharton Generative AI Labs. arXiv:2506.07142.
- Wei, J., et al. (2022). Chain-of-thought prompting elicits reasoning in large language models. *Advances in Neural Information Processing Systems*, 35.
- White, J., et al. (2023). A Prompt Pattern Catalog to Enhance Prompt Engineering with ChatGPT. arXiv:2302.11382.
- Zhou, Y., et al. (2023). Large Language Models Are Human-Level Prompt Engineers. arXiv:2211.01910.
- Mollick, E. (2024). *Co-Intelligence: Living and Working with AI*. Portfolio.
- Prompt Engineering Guide. https://www.promptingguide.ai/
