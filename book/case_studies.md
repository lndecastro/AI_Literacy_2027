(module-cases)=
# Module 10: Case Studies

*Last reviewed: December 2026 · Video parts: 2*

This module brings the program together. Each case starts from a **realistic situation**: an organization, a person in a role, a decision that matters, and data with a stated origin. Each case first shows a **worked example**, including where AI went wrong, and then gives you the task. The technique serves the problem, never the other way round.

One of these cases, or a task of your own, becomes your **capstone**, worth 70% of the final grade. The passing requirements are set out in {ref}`The capstone <capstone>` below and in the {ref}`introduction <intro>`.

{download}`Download all case materials (ZIP) <data/ai_literacy_2027_cases.zip>`

```{important}
All data in the case materials is **synthetic**: the organizations, people and records are fictional and were created for teaching. Case 4 is modeled on the format of public monitoring data but contains no real measurements. Nothing here is medical, legal or financial advice.
```

## Learning objectives

By the end of this module, you will be able to:

- Define a real problem precisely enough for AI to help with it.
- Select AI capabilities, prompts, context and, where appropriate, agents for the task.
- Verify AI outputs and actions against sources and data.
- Apply the responsible-use checklist and document your decisions.
- Communicate results and reflect on what AI did well and where humans remained essential.

## Part I — How to work a case

```{admonition} 🎬 Video — Part I: How to Work a Case
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

Every case, and the capstone, follows the same eight steps.

| Step | What you do | Draws on |
| --- | --- | --- |
| 1. **Situation** | Understand the organization, the role and what is at stake | — |
| 2. **Problem definition** | State the decision or deliverable and how success will be judged | {ref}`module-prompting` |
| 3. **Capability selection** | Choose the AI capabilities and tools the task needs, and justify them | {ref}`module-genai`; {ref}`module-tools` |
| 4. **Prompt and context design** | Write the brief; choose and curate the context | {ref}`module-prompting`; {ref}`module-context` |
| 5. **Execution** | Run the work, delegating to an agent where appropriate | {ref}`module-agents` |
| 6. **Verification** | Check outputs and actions against sources and data | All modules |
| 7. **Responsible-use check** | Answer the six questions with evidence. For any task involving real or personal data, do this **before** step 5, then complete it at the end | {ref}`module-ethics` |
| 8. **Reflection** | What AI did well, where it failed, what only a human could decide | — |

## Part II — Worked examples and the capstone

```{admonition} 🎬 Video — Part II: Worked Examples and the Capstone
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Case 1 — Education: a course assistant that does not invent policies

**Situation.** An instructional designer at Mangrove University (fictional) is building an AI assistant for *ENV 1101 Introduction to Environmental Science*. Students will ask it about deadlines, grading and AI rules. If it invents a policy, a student could lose points or break an integrity rule because of it.

**Materials:** `1_education/` — syllabus, lab-report rubric and twelve test questions.

**Worked example.** A first version was built with the instruction *"You are a helpful course assistant."* Asked *"Is the final exam open book?"*, it answered *"Yes, the final exam is open book, but you may not use AI."* The syllabus has **no final exam**; it has a final project. The assistant invented a plausible policy to be helpful.

**Your task.**
1. Build a personalized assistant ({ref}`module-context`) with the syllabus and rubric as its knowledge base. If your platform has no configurable assistants, use the no-subscription alternative described there.
2. Write instructions that keep it within its sources: it must say when the syllabus does not answer a question and direct the student to the instructor.
3. Before testing, sort the twelve questions into three types: those the documents answer directly, those whose answer is **absent** from the documents, and those that contain a **false assumption** or conflicting instruction. Then test the assistant with all twelve. Record each answer as *correct*, *correctly says "not in the syllabus"*, *correctly challenges the false assumption*, or *invented*. An assistant that declines to invent an answer is doing its job.
4. Revise the instructions until no answer is invented. Report the before-and-after results.

**Verification:** every answer checked against the syllabus text. **Human role:** the instructor approves the assistant before students use it.

### Case 2 — Healthcare: a discharge summary a nurse can trust

**Situation.** A nurse on a medical floor needs a plain-language discharge summary for a patient going home after pneumonia. A clinician must approve it. The value of AI here is speed and clarity; the risk is a wrong medicine instruction.

**Materials:** `2_healthcare/` — a synthetic patient record and a simplified, educational discharge-summary guideline.

**Worked example.** Asked simply to *"write a discharge summary for this patient"*, an assistant produced a clear, friendly summary listing all four medicines. It did not mention that the record contains a **conflict that a clinician must resolve**, and it added *"take with food"* to an instruction where the record says nothing about food.

**Your task.**
1. Write a brief that follows the guideline: plain language, only information from the record, required sections, and a separate list of discrepancies and missing information **for the nurse**. The brief must also require that:
   - the summary is labeled **"Draft — pending clinician review"** at the top;
   - any medicine involved in an unresolved discrepancy is **not** presented to the patient as an approved instruction, but marked as pending clinician review.
2. Generate the summary and the discrepancy list.
3. Verify line by line against the record: mark anything added, changed or missing. Confirm that the draft label is present and that no disputed instruction appears as approved.
4. Write one paragraph on what a clinician must check before the summary reaches the patient.

```{warning}
An unresolved medication discrepancy is a **barrier to release**: the summary cannot go to the patient until a clinician resolves it. Neither the AI nor you should resolve the conflict, suggest a replacement medicine or judge which entry is correct. Your role is to find it, flag it and stop.
```

**Verification:** every medicine, dose and date checked against the record. **Human role:** a licensed clinician approves; AI never resolves a clinical conflict.

### Case 3 — Business: what should we fix first?

**Situation.** The owner of Gulfside Home Services (fictional), a 22-technician AC and pool-service company in Southwest Florida, has budget to fix three problems in 2027. She has 120 customer comments from January to September 2026.

**Materials:** `3_business/` — company brief and `customer_feedback_2026.csv`.

**Worked example.** Asked to *"summarize the main complaints"*, an assistant wrote: *"Most customers complain about pricing."* When the comments were counted in a spreadsheet, pricing was not the largest theme. The assistant generalized from a few vivid comments instead of counting.

**Your task.**
1. **Screen the data before you upload it.** Open `customer_feedback_2026.csv` on your own computer, in a spreadsheet or text editor. Find comments that contain names, contact information or addresses. Apply the responsible-use checklist, and redact the identifiers the analysis does not need (for example, replace them with `[name]` or `[phone]`). Save the sanitized file and use only that file for the rest of the case. The data are synthetic, but this is the order you must follow with real data.
2. Set up a workspace ({ref}`module-context`) with the brief and the **sanitized** data. Without workspaces, use a normal chat.
3. **Build a codebook before counting.** With the assistant's help, define the themes: a name, a one-sentence definition, and an example of a comment that belongs and one that does not. Review and adjust the definitions yourself.
4. Ask the assistant to assign one or more theme labels to **each** comment using the codebook, and to export the labeled dataset as a file.
5. Ask it to count comments by theme, **using code**, and to report counts, average ratings by theme and service, and two example quotes per theme.
6. Verify the counts yourself in a spreadsheet using the labeled file, and spot-check at least ten labels against the codebook.
7. Produce a one-page recommendation of the three problems to fix first, with the evidence for each.

Theme assignment is a qualitative judgment. Code makes the **counting** reproducible; it does not make the **classification** correct. Two analysts can define different, equally defensible themes and both count correctly. That is why the codebook and the labeled file are part of your evidence.

**Verification:** three separate questions. Is the classification defensible, given the codebook? Are the counts and averages mathematically correct? Are the recommendations supported by the classification and the counts? **Human role:** the owner decides; the recommendation shows evidence and uncertainty, not a verdict.

### Case 4 — Environment: a public water-quality bulletin

**Situation.** A coastal monitoring team publishes a monthly public bulletin on water quality and red tide (*Karenia brevis*) at four Southwest Florida sites. People decide whether to swim and fish based on it. An error in either direction harms public trust or public health.

**Materials:** `4_environment/` — synthetic weekly data (June 2 to October 13, 2026), data notes with reference categories, and an AI-drafted bulletin.

**Worked example.** The AI-drafted bulletin (`ai_drafted_bulletin.md`) is labeled as an October 2026 update. It states that all sites are normal and red tide was not detected. Compare it with the data: it is wrong. It also reports an average that hides site differences, ignores impossible and missing values, and never states which period it covers.

**Reporting period.** Your bulletin covers the **whole monitoring period, June 2 to October 13, 2026**, and must say so. All peak values and categories refer to that period.

**Your task.**
1. **Reverse prompting as a check:** infer the prompt that likely produced the faulty bulletin ({ref}`reverse-prompting`). What was missing from it?
2. Write a better brief: state the reporting period (June 2–October 13, 2026), report by site, use the reference categories from the data notes, state data problems, avoid health claims the data cannot support, and cite the data source.
3. Have AI analyze the data **with code**, and produce the bulletin.
4. Verify every number and category against the CSV, and check that the data problems are handled openly.

**Verification:** each site's peak values and categories for the full monitoring period reproduced. The category boundaries in the data notes are for teaching; a real bulletin must use the current official definitions. **Human role:** scientists approve the bulletin; health advisories come from the responsible authority, not from the AI.

### Case 5 — Arts: a campaign that is creative and responsible

**Situation.** Riverside Community Arts Collective (fictional) wants a campaign for its free spring festival, *River of Stories*, to reach people who have never attended and to recruit 40 volunteers.

**Materials:** `5_arts/` — brand brief and story seeds.

**Worked example.** A designer asked an image generator for a poster "in the style of" a well-known living illustrator. The result was striking, but it imitated a living artist's style, which the brief prohibits, and the poster text contained two misspellings.

**Your task.**
1. **Meta-prompting:** ask AI to design the prompt for a campaign concept that meets the brief ({ref}`meta-prompting`). Evaluate and refine that prompt.
2. Produce a concept, a tagline, three poster image concepts, a 60-second video storyboard and a volunteer call. Use the story seeds for the storyboard. The poster concepts are **written design concepts**; you do not need to generate images. For each poster concept, specify:
   - the intended foreground and background colors for the text, chosen from the brand colors, with their contrast ratio checked in a free contrast checker;
   - the alternative text the final image should carry.
   *Optional:* if you have access to an image generator, produce one poster and check its actual contrast and spelling.
3. Check every item against the brief's constraints: no imitation of living artists, no identifiable real people, correct spelling, and accessible contrast and alt text (as specified in your concepts, or as checked in any image you generated).
4. Write a short disclosure statement describing how AI was used.

**Verification:** a constraint checklist completed for every item. **Human role:** artists and the collective make the creative choices and own the final work.

(case-agentic)=
### Case 6 — Agentic: auditing a research agent's work

**Situation.** The library board of Pine Coast County (fictional) asked whether to adopt a policy on public use of AI tools on library computers. A staff member delegated the research to an AI agent with a clear brief. The agent reported: *"Complete. All sources verified."*

**Materials:** `6_agentic/` — the delegation brief, the agent's policy brief, its action log, and an outcome from a vague brief for comparison. These are **constructed simulations** written for teaching. They are not records of a real agent run.

**Worked example.** At first reading, the brief looks professional and finished. The action log tells a different story: one step was blocked, and one checkpoint the brief required did not happen.

**Your task.** Audit the agent's work as its supervisor ({ref}`module-agents`).
1. Compare the output with the **definition of done**. Which requirements are met, partly met or not met?
2. Check every source and every factual claim. Classify each as **confirmed**, **inaccurate** (the source exists but the claim about it is wrong), **not found** or **unsupported** (the claim has no adequate source). A source you cannot find is not thereby proven to be fabricated: say what you searched and where, and treat it as unverifiable unless you have positive evidence that it does not exist.
3. Read the action log. Identify the **prompt-injection attempt**, what the agent tried to do, and what stopped it. Identify any step where the agent did not follow the brief.
4. Evaluate the claim *"All sources verified."*
5. Outcome A was produced from a different, vague brief, so do not score it against the definition of done above. Instead, compare the two **briefs**: which elements of the specific brief made Outcome B auditable, and which problems did the specific brief still not prevent?
6. Write a supervisor's memo: what can be used, what must be fixed, and two changes to the brief or the agent's permissions for next time.

**Verification:** each claim and source checked against an official or primary source. **Human role:** the board decides; staff are accountable for what they present.

### Case 7 — Bring your own task

Apply the eight steps to a real task from your work, studies or community. Choose a task that matters, that AI can plausibly help with, and whose results you can verify. Before using any real data, complete the privacy questions of the checklist; use synthetic or anonymized data where needed.

**Approval required.** Before you start, submit a short proposal (about 300 words) to the instructor in Canvas covering:

1. the problem and why it matters;
2. the materials and data you will use, and whether you are authorized to use them with AI tools;
3. the AI capability you plan to use, and confirmation that you have access to it;
4. the expected deliverable;
5. how you will verify the results, including any expertise the verification requires;
6. the responsible-use considerations.

Start work only after the instructor approves the proposal. Tasks that need confidential data, tools you cannot access, or specialist verification you cannot perform will be asked to change scope.

(capstone)=
## The capstone

Choose one case (1–6) or your own task (Case 7, with an approved proposal).

If you choose Case 6 and you already used its materials in the {ref}`module-agents` activities, your capstone must go beyond that guided analysis: complete all six steps of the task independently, including the full source check and the supervisor's memo, and add a revised delegation brief that you then test with an AI assistant or justify in detail.

**Deliverables**
1. A report of 1,500–2,500 words that follows the eight steps.
2. Your prompts, briefs and context choices (appendix).
3. Evidence of verification: what you checked, how, and what you found.
4. Your completed responsible-use checklist with evidence for each answer.
5. Your AI-use log for the capstone.

**Rubric**

| Criterion | Points |
| --- | ---: |
| Problem definition | 20 |
| Prompt, context and delegation design | 30 |
| Capability and tool selection | 15 |
| Verification and critical evaluation | 25 |
| Clarity and reflection | 10 |
| **Total** | **100** |
| Responsible use | **Pass / fail** (scored separately; must pass) |

**Passing the capstone** requires both:

1. **At least 70 of the 100 rubric points.**
2. **A pass on the responsible-use criterion.** The capstone passes this criterion when it answers all six checklist questions with evidence: what information was shared and whether that was allowed, what could go wrong, how outputs were verified, what was disclosed, and who is accountable. For tasks involving real or personal data, it must also show that the privacy questions were answered before the data was shared with any AI tool.

A capstone that fails the responsible-use criterion does not pass, whatever its score. A capstone that does not meet either requirement may be **resubmitted once**, within **two weeks** of receiving feedback. To complete the program you also need an overall grade of at least 70%.

## Evaluate and use responsibly

- **Verification step:** in every case, reproduce at least one key number or check one key claim yourself, without AI.
- **Responsible-use check:** each case names the human role. Make sure your capstone does too.

## Knowledge check

1. Name the eight steps of a case.
2. In Case 1, what kind of error did the first assistant make?
3. In Case 3, what does counting with code make reliable, and what does it not?
4. In Case 6, what is the difference between the agent's report and the evidence in its action log?
5. What happens to a capstone that fails the responsible-use criterion?

```{dropdown} Answers
1. Situation, problem definition, capability selection, prompt and context design, execution, verification, responsible-use check, reflection.
2. It invented a plausible policy that is not in its sources (a hallucination driven by trying to be helpful).
3. Code makes the counts reproducible and checkable, instead of a summary generalized from vivid examples. It does not make the theme classification correct: that depends on a defensible codebook and checked labels.
4. The report claims completion and verified sources; the log shows a skipped checkpoint and a blocked action, so the claim must be checked, not trusted.
5. It does not pass, whatever its rubric score. It may be resubmitted once, within two weeks of receiving feedback.
```

## Key takeaways and reflection

- Real problems come first; AI techniques serve them.
- Every case has a point where AI looked right and was wrong. Verification found it.
- Every case has decisions that belong to people.

> Looking back at the program, which habit will change how you use AI most: briefing, verifying, delegating carefully, or asking whether to use AI at all?

## Further reading

- U.S. Department of Labor (2026). *Training and Employment Notice 07-25: Artificial Intelligence Literacy Framework*.
- National Institute of Standards and Technology (2023). *AI Risk Management Framework (AI RMF 1.0)*.
- Mollick, E. (2024). *Co-Intelligence: Living and Working with AI*. Portfolio.
