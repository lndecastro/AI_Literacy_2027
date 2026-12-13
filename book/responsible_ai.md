(module-ethics)=
# Module 5: Ethics and Responsible AI

*Last reviewed: December 2026 · Video parts: 4*

This module answers one question before all the practical modules that follow: **should I use AI for this task, and if so, how?** It comes before prompting, agents and tools on purpose. Understanding the responsibilities that come with AI before using its more powerful capabilities is part of using them well.

The module is organized around practical judgment. Laws and frameworks matter, and they are covered in Part IV, but the main outcome is your ability to decide whether a given use of AI is **appropriate**, **inappropriate**, or **appropriate only with safeguards**.

## Learning objectives

By the end of this module, you will be able to:

- Identify the main ethical risks of AI: errors, bias, opacity, privacy loss, manipulation and misuse.
- Apply the six-question responsible-use checklist to a real task.
- Decide whether a proposed use of AI is appropriate, inappropriate, or appropriate with safeguards, and justify the decision.
- Explain who is accountable when AI is used to produce work or make decisions.
- Distinguish laws, voluntary standards and institutional policies, and name the main frameworks that govern AI.

(responsible-use-checklist)=
## The responsible-use checklist

Use these six questions before any task that matters. Every later module, and the capstone, refers to them.

1. Is AI appropriate for this task?
2. Am I allowed to share this information with this tool?
3. What happens if the AI is wrong?
4. How will I verify the result?
5. Should I disclose that I used AI, and to whom?
6. Who is accountable for the final outcome?

## Part I — Trust, Truth and AI Limitations

```{admonition} 🎬 Video — Part I: Trust, Truth and AI Limitations
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Errors and hallucinations

Generative AI can produce content that is fluent, confident and wrong: invented facts, fabricated citations, statistics that appear in no source. Because the output reads well, errors are easy to miss. In education, journalism, healthcare, law and public policy the consequences can be serious.

**What to do:** treat AI output as a draft or a hypothesis; check facts, numbers and citations against original sources; ask the system to show its sources and then open them.

### Bias

Bias in AI comes from historical and social bias in training data, from under-representation of some groups, and from design choices such as proxy variables that stand in for sensitive attributes. It can lead to unfair outcomes in hiring, lending, healthcare, education and policing.

**What to do:** test outputs across different groups and cases; be most careful where decisions affect people's opportunities; keep a person responsible for the decision.

### Explainability

Many AI systems cannot give a reliable account of why they produced a given output. When an assistant explains its own reasoning, that explanation may not reflect what actually happened inside the model. Explainable AI methods help, but they are partial.

**What to do:** in high-stakes decisions, prefer systems whose results can be checked independently, and do not accept a model's self-explanation as evidence.

### Deepfakes and synthetic media

AI can generate realistic images, audio and video of real people saying or doing things they never did. Uses range from legitimate (film, accessibility, education) to harmful (fraud, harassment, political manipulation, non-consensual imagery).

**What to do:** verify surprising media through independent sources before sharing it; be alert to voice-cloning scams that impersonate family members or managers; never create synthetic media of a real person without their consent.

## Part II — Privacy, Security and Ownership

```{admonition} 🎬 Video — Part II: Privacy, Security and Ownership
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Data you share with AI tools

Five practical questions affect every user, and all five have answers you can look up:

1. **Cost and access.** Which capabilities are free and which are paid? When a course or workplace requires a paid tool, that is a question of **equity**, not just budget.
2. **Data retention and training.** Are your conversations stored, and can they be used to train future models? Consumer and enterprise plans often have opposite defaults. Find the opt-out setting before you paste anything. Opting out of training is **not** authorization to submit sensitive information: the provider may still retain or review data, and institutional approval and the applicable data-handling rules (FERPA, HIPAA, contracts, your employer's policy) still apply.
3. **What should never be pasted.** Student records, patient data, unpublished research, personnel matters, and anything under FERPA, HIPAA or a non-disclosure agreement. Institutional accounts may carry contractual protections that personal accounts do not.
4. **Memory.** Assistants that remember facts about you across conversations can be useful, and can also hold information you would not want stored. Know how to view and delete memory.
5. **Vendor lock-in.** Assistants, workspaces and instructions built on one platform rarely transfer to another, and models are retired with limited notice.

### Data quality and stewardship

AI systems are only as reliable as their data. Incomplete, outdated or unrepresentative data produces unreliable results. Responsible data practice means collecting only what is needed, obtaining consent where required, storing data securely and setting clear rules for access and retention.

### Copyright and ownership

- Generative models are trained on large amounts of existing work, and the legal status of that training is contested in courts in several countries.
- Outputs can resemble or reproduce protected material, such as a passage of text, an image or a recognizable character. In the United States, an artistic **style** is not ordinarily protected by copyright in itself, but specific expressive works are, and other rights, such as trademark or the right of publicity, may also apply.
- Who owns AI-generated content, and whether it can be protected, varies by jurisdiction and is still developing.

**What to do:** do not present AI output as your own original work where originality is expected; do not ask AI to reproduce protected works; follow your institution's and publisher's rules.

### Security: when AI can act

When AI systems can read documents, browse the web and take actions with your accounts, new risks appear. Text in a web page, email or file can contain hidden instructions that try to redirect the AI (**prompt injection**), and an AI with too many permissions can do too much (**excessive agency**). The principle is simple: **give AI systems only the access a task requires, and keep a person able to approve important actions.** {ref}`module-agents` explains how these attacks work and how to supervise agents safely.

## Part III — Human Responsibility and Society

```{admonition} 🎬 Video — Part III: Human Responsibility and Society
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Accountability

AI does not carry responsibility; people and organizations do. Responsibility is **shared according to role**:

- **Developers** are responsible for how a system is designed, trained, tested and documented.
- **Deployers**, the organizations that put AI into a service or decision process, are responsible for choosing it appropriately, configuring it, monitoring it and training the people who use it.
- **Users** are responsible for how they use it and for the work they produce and submit with its help.

The end user is not responsible for everything, and neither is the developer. Assign accountability **before** AI is used, not after something goes wrong.

### Augmentation, not replacement

Human-centered AI uses AI to support human judgment, keeps people as the final authority in consequential decisions, and maintains the ability to override or reverse what AI does. A human "in the loop" approves each consequential step; a human "on the loop" monitors and can intervene.

### Academic and professional integrity

- Disclosure norms differ by course, journal and employer. The useful question is not only "is this allowed?" but "what am I expected to disclose, and to whom?"
- **AI-text detectors are unreliable** as evidence of misconduct. They produce false positives, and studies have found them more likely to flag writing by non-native English speakers. A detector score alone should never decide an academic integrity case; conversation, drafts and process evidence matter more.

### AI companions and emotional reliance

Some people use AI as a companion or confidant. AI can offer comfort and practice in conversation, but it can also encourage dependence, give poor advice on serious personal matters, or replace human relationships. Be cautious with children and vulnerable people, and treat AI as no substitute for professional help or human connection.

### Work, society and education

- How AI affects jobs is an open empirical question. Evidence so far suggests that it changes the tasks within many jobs, while the extent of job losses and gains varies by sector, region and time. Reskilling and continuous learning matter either way.
- AI can widen or narrow inequality, depending on who has access, skills and a voice in how it is used.
- In education, AI offers personalized support and raises integrity challenges; critical AI literacy is the response.

### Energy and environmental footprint

Training and operating AI systems requires electricity, computing hardware and, in some deployments, water for cooling. The environmental footprint varies by model, workload, infrastructure and energy source: a short text request to a small model and a long video generation or an extended agent session can differ by orders of magnitude. Using an appropriately sized system and avoiding unnecessary computation are practical ways to reduce resource consumption. Include environmental cost in decisions about deploying AI at scale.

## Part IV — AI Governance and Responsible Practice

```{admonition} 🎬 Video — Part IV: AI Governance and Responsible Practice
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Law, standards and policy are different things

| Type | Binding? | Examples |
| --- | --- | --- |
| **Law and regulation** | Yes, within a jurisdiction | EU AI Act; state and federal laws |
| **Voluntary standards and frameworks** | No, adopted by choice | NIST AI Risk Management Framework; DOL and EC/OECD AI literacy frameworks |
| **Institutional policy** | Yes, for members of the institution | A university's academic integrity and AI-use policy; an employer's data rules |
| **Ethical principles** | Guide judgment | Fairness, transparency, accountability, safety, human autonomy |

### Key frameworks

```{note}
These are short educational overviews, not legal advice. Follow the links to the primary sources, and check the {ref}`landscape-snapshot` for current dates.
```

- **[EU AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)**, Regulation (EU) 2024/1689 (in force since August 2024). Takes a risk-based approach: some uses are banned, "high-risk" systems face strict requirements, others face transparency duties. In 2026 the EU adopted amendments (the "AI Omnibus") that postponed many high-risk obligations. Current application dates are on the {ref}`landscape-snapshot`.
- **United States.** There is no comprehensive federal AI law. The [U.S. Copyright Office](https://www.copyright.gov/ai/) has published a series of reports on copyright and AI. Executive Order 14365 (December 11, 2025) seeks a national policy framework that would preempt conflicting state AI laws; how far federal action can override state laws remains contested. Several states have their own AI laws.
- **[NIST AI Risk Management Framework](https://doi.org/10.6028/NIST.AI.100-1)** (January 2023). A voluntary US framework for identifying and managing AI risks: govern, map, measure, manage.
- **[US Department of Labor AI Literacy Framework](https://www.dol.gov/agencies/eta/advisories/ten-07-25)** (February 2026). Defines five content areas and seven delivery principles for workforce AI literacy. This program is aligned to it.
- **[EC/OECD AI Literacy Framework](https://ailiteracyframework.org/)** (June 2026). Describes AI literacy competences for primary and secondary education in four domains: engage with, create with, manage and shape AI.

### Responsible practice in organizations

- An AI-use policy that people know and can apply.
- Risk assessment before deploying AI in consequential decisions.
- Documentation of data sources, models and decisions, and audit trails for AI actions.
- A clear owner for each AI system and each decision it supports.
- Training: AI literacy for everyone who uses or oversees AI.

## 🛠 Core activity: appropriate, inappropriate, or with safeguards?

*Required · about 40 minutes*

For each scenario, apply the six-question checklist and decide: **appropriate**, **inappropriate**, or **appropriate with safeguards** (name them).

1. A teacher uses a public AI assistant to draft feedback, pasting in students' names and grades.
2. A small business owner asks AI to draft replies to online customer reviews, which she edits before posting.
3. A hiring manager asks AI to rank 200 job applicants and interviews only the top ten.
4. A graduate student uses AI to check the grammar of a thesis chapter in a program that permits it with disclosure.
5. A nurse asks a public AI assistant to suggest a medication dose for a specific patient.
6. A city office uses an AI agent with access to its email to schedule meetings automatically.

**Deliverable:** a table with your decision, the checklist questions that decided it, and the safeguards. *This activity counts toward the practical exercise grade.*

*Accessible path: no AI tool is needed.*

## Evaluate and use responsibly

- **Verification step:** before accepting any claim about what a law requires, check the date and the official source; legal status changes.
- **Responsible-use check:** you are now using the six-question checklist itself. Keep it beside you for every later module.

## Knowledge check

1. Name the three possible decisions about a proposed AI use.
2. Why should an AI-text detector score not decide an academic integrity case?
3. What is the difference between a law and a voluntary framework? Give an example of each.
4. Who is accountable for work produced with AI help?
5. What is the basic principle for AI systems that can take actions with your accounts?

```{dropdown} Answers
1. Appropriate, inappropriate, or appropriate with safeguards.
2. Detectors are unreliable, produce false positives and can be biased against some writers, such as non-native English speakers.
3. A law is binding within its jurisdiction (the EU AI Act); a voluntary framework is adopted by choice (the NIST AI RMF).
4. Responsibility is shared according to role: the person who uses AI is responsible for the work they submit, the organization that deploys AI is responsible for how it is used in its decisions, and developers are responsible for the system's design and documentation.
5. Give only the access the task needs, and keep a person able to approve important actions.
```

## Key takeaways and reflection

- Responsible use starts with the question of whether to use AI at all.
- Errors, bias, privacy, ownership and security each call for specific safeguards.
- Accountability stays with people, shared among developers, deployers and users according to their roles.
- Know the difference between law, standards and policy, and check legal facts against dated sources.

> Think of an AI use in your field that you consider clearly appropriate, and one you consider clearly inappropriate. What is the difference between them?

## Further reading

- National Institute of Standards and Technology (2023). *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*. NIST AI 100-1.
- U.S. Department of Labor (2026). *Training and Employment Notice 07-25: Artificial Intelligence Literacy Framework*.
- European Commission & OECD (2026). *Empowering Learners for the Age of AI: An AI Literacy Framework for Primary and Secondary Education*.
- World Health Organization (2025). *Ethics and Governance of Artificial Intelligence for Health: Guidance on Large Multi-Modal Models*. {download}`Download <data/WHO_Ethics_and_Governance_2025.pdf>`
- U.S. Copyright Office (2025). *Copyright and Artificial Intelligence, Part 2: Copyrightability*. https://www.copyright.gov/ai/
- Liang, W., et al. (2023). GPT detectors are biased against non-native English writers. *Patterns*, 4(7).
- Capraro, V., et al. (2024). The impact of generative artificial intelligence on socioeconomic inequalities and policy making. *PNAS Nexus*, 3(6).
