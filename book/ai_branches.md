(module-branches)=
# Module 2: AI and Its Many Branches

*Last reviewed: December 2026 · Video parts: 3*

Artificial intelligence is not one technology. It is a family of ideas, methods and disciplines aimed at making machines perceive, reason, learn and act. Generative AI is only the most visible member of that family today. This module maps the wider field, so that you can place any new AI system you meet, including the agents of {ref}`module-agents`, on that map.

## Learning objectives

By the end of this module, you will be able to:

- Define artificial intelligence and distinguish it from automation and conventional programming.
- Explain how AI, machine learning, neural networks and deep learning relate to each other.
- Describe computational intelligence, natural computing and soft computing.
- Explain the role of big data, data science, data mining and natural language processing in the AI ecosystem.
- Distinguish disciplines, problem-solving paradigms, data fields and application areas, and place agentic AI among them.

## A map before the details

The terms in this module are not all the same kind of thing. Mixing them up is the most common source of confusion about AI.

| Kind of term | What it describes | Examples |
| --- | --- | --- |
| **Field** | The overall discipline | Artificial intelligence |
| **Paradigms and methods** | Ways of building intelligent behavior | Symbolic AI (rules, logic, planning, search); machine learning; neural networks and deep learning; computational intelligence; natural computing; soft computing |
| **Data fields** | Disciplines that supply and analyze the data AI learns from | Big data, data science, knowledge discovery and data mining |
| **Application areas** | Problems AI is applied to | Natural language processing, computer vision, robotics, recommendation |
| **System designs** | Ways of assembling methods into a working system | Generative AI applications, **agentic AI** |

**Agentic AI is a system design rather than a distinct scientific branch.** Modern LLM-powered agents may combine learned models with planning, search, tools and memory. Other types of agents operate using rules, optimization methods or different computational approaches, and not every agent uses machine learning, explicit planning or persistent memory. Many of the ideas behind agents, such as planning, search and multi-agent systems, come from AI research of the 1970s–1990s.

## Part I — AI, Machine Learning, Neural Networks and Deep Learning

```{admonition} 🎬 Video — Part I: AI, ML, Neural Networks and Deep Learning
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Artificial intelligence

- The science and engineering of building systems that perform tasks that require intelligence when people do them: reasoning, learning, perception, language and decision-making.
- Includes **symbolic AI**, which represents knowledge explicitly as rules, logic and plans, and **sub-symbolic AI**, which learns patterns from data.
- *AI* is the umbrella term; the other branches fit under it, some only partly.

### Symbolic AI: knowledge, planning and search

- Represents knowledge in a form people can read: facts, rules, ontologies, plans.
- **Search** systematically explores a space of possibilities to find one that satisfies a goal or criterion. Those possibilities can be sequences of actions, but also solutions, configurations, assignments or classifications. **Planning** is a form of reasoning that builds sequences of actions in advance.
- Powers expert systems, route planners, scheduling and game playing, and returns today inside agentic systems that plan multi-step work.

### Machine learning

- A subset of AI in which algorithms **learn from data** instead of being explicitly programmed.
- Models discover patterns that let them predict, classify or group new cases.
- Examples: spam filtering, fraud detection, recommendation systems.

> Conventional programming: people write the rules. Machine learning: the system learns patterns, representations or behaviors from data and experience.

### Neural networks

- **Artificial neural networks** are inspired by biological neurons: interconnected units that pass weighted signals to each other.
- Early models such as the perceptron learned only simple relationships; multilayer networks learn much more complex ones.

### Deep learning

- A subset of machine learning that uses neural networks with many layers.
- Drove breakthroughs in image recognition, speech, translation and language generation.
- Large models are often trained on large datasets with specialized hardware such as GPUs, but these needs depend on the architecture, the task and the training strategy. Small networks, and models adapted from pretrained ones, can work with modest data and ordinary computers.

## Part II — Computational Intelligence, Natural Computing and Soft Computing

```{admonition} 🎬 Video — Part II: Computational Intelligence, Natural Computing and Soft Computing
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

While much of machine learning adapts to data, these paradigms draw on how **nature itself** solves problems: through evolution, adaptation and self-organization.

### Computational intelligence

A field that develops algorithms inspired by nature and human cognition to tackle complex problems. Its core approaches:

- **Evolutionary algorithms** use selection, variation and inheritance to search for good solutions.
- **Fuzzy systems** represent vagueness through degrees of membership and truth instead of strict true/false. A day can be "warm" to degree 0.7. This is different from probability, which describes how likely an uncertain event is.
- **Artificial neural networks** learn from examples, as above.

### Natural computing

A field that combines biology, computer science and engineering in three directions:

- **Computing inspired by nature:** evolutionary algorithms, artificial immune systems, neural networks, swarm intelligence.
- **Simulation and emulation of nature by computers:** artificial life, fractal geometry and other synthetic models of natural phenomena.
- **Computing with natural materials:** for example DNA computing and quantum computing.

### Soft computing

- Proposed by **Lotfi A. Zadeh** in the early 1990s as a paradigm that, like the human mind, tolerates imprecision, uncertainty and partial truth.
- Combines **fuzzy logic**, **neural networks** and **evolutionary computation**, often in **hybrid systems**: neuro-fuzzy systems that learn fuzzy rules, fuzzy-evolutionary systems that tune them, neuro-evolutionary systems that evolve network designs.
- Used where flexibility matters, such as control systems and decision support.

## Part III — Big Data, Data Science, Data Mining and NLP

```{admonition} 🎬 Video — Part III: Big Data, Data Science, Data Mining and NLP
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

Modern AI depends on large amounts of data and on the methods that turn data into knowledge.

### Big data

- Refers both to very large, fast or varied data (the classic **volume, velocity and variety**) and to the infrastructure that stores and processes it: distributed storage, cloud computing and parallel processing frameworks.
- Big data provides the fuel, and the infrastructure the engine, for large-scale learning.

### Data science

- Combines statistics, computing and domain knowledge to extract insight from data.
- Covers the whole pipeline: collecting, cleaning, exploring, modeling and communicating.

### Knowledge discovery and data mining

- **Knowledge discovery in databases (KDD)** is the overall process of finding useful, valid patterns in data.
- **Data mining** is the step that applies algorithms to extract those patterns.

> If data science is the process, data mining is a toolset within it.

### Natural language processing

- The application area that enables machines to understand and generate human language: classification, sentiment analysis, translation, summarization, dialogue.
- Modern NLP is powered by transformers and large language models, covered in {ref}`module-genai`.

## The AI ecosystem at a glance

| Area or approach | Focus | Inspiration | Example applications |
| :--- | :--- | :--- | :--- |
| Symbolic AI | Knowledge, logic, planning, search | Human reasoning | Expert systems, planning, scheduling |
| Machine learning | Learning from data | Statistics | Prediction, recommendation |
| Deep learning | Many-layered neural networks | The brain | Vision, speech, text generation |
| Computational intelligence | Adaptive, nature-inspired methods | Evolution, cognition | Optimization, robotics |
| Natural computing | Computing inspired by, simulating or using nature | Biological and physical processes | Bioinformatics, swarm robotics, molecular computing |
| Soft computing | Approximate reasoning and hybrids | Fuzzy reasoning | Control, decision support |
| Data science | Insight from data | Statistics and computing | Analytics, dashboards |
| NLP | Language understanding and generation | Human communication | Assistants, translation |

## 🛠 Hands-on activity: classify the systems around you

*Recommended · about 20 minutes*

1. List five AI-powered tools or features you used this week (for example, a map's route planner, a photo search, an email filter, a chatbot).
2. For each, guess which paradigms it uses (symbolic, machine learning, deep learning, nature-inspired) and which application area it belongs to.
3. Ask an AI assistant to classify the same five. Compare its answers with yours, and check one disagreement in a reliable source.

## Evaluate and use responsibly

- **Verification step:** AI assistants often describe every AI system as "deep learning" or "an LLM". When a product claims to use AI, ask what kind, and look for evidence.
- **Responsible-use check:** labels shape expectations. Calling a rule-based system "intelligent", or a simple workflow an "agent", can lead people to trust it more than they should.

## Knowledge check

1. How does machine learning differ from conventional programming?
2. Name the three directions of natural computing.
3. Who proposed soft computing, and which three approaches does it combine?
4. Is natural language processing a paradigm or an application area?
5. Why is agentic AI described as a system design rather than a new branch?

```{dropdown} Answers
1. In conventional programming people write the rules; in machine learning the system learns patterns, representations or behaviors from data and experience.
2. Computing inspired by nature; simulation and emulation of nature by computers; computing with natural materials.
3. Lotfi A. Zadeh; fuzzy logic, neural networks and evolutionary computation.
4. An application area.
5. It assembles existing methods into a working system. Modern LLM-based agents often combine learned models, planning, search, tool use and memory, while other agents use rules or optimization. It is not a new way of learning or reasoning by itself.
```

## Key takeaways and reflection

- AI is a broad field; generative AI is one part of it.
- Distinguish fields, methods, data disciplines, application areas and system designs.
- Modern LLM-based agents often bring older ideas, such as planning and search, together with learned models; agents in general can be built in many ways.

> Which branch of AI is closest to your own field? Which would you like to understand better?

## Further reading

- Russell, S., & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach* (4th ed.). Pearson.
- Zadeh, L. A. (1994). Fuzzy Logic, Neural Networks, and Soft Computing. *Communications of the ACM*, 37(3), 77–84.
- Engelbrecht, A. P. (2007). *Computational Intelligence: An Introduction* (2nd ed.). Wiley.
- Mitchell, T. M. (1997). *Machine Learning*. McGraw-Hill.
- de Castro, L. N. (2006). *Fundamentals of Natural Computing: Basic Concepts, Algorithms, and Applications*. CRC Press.
- de Castro, L. N., & Ferrari, D. G. (2016). *Introdução à Mineração de Dados: Conceitos Básicos, Algoritmos e Aplicações* [Introduction to Data Mining: Basic Concepts, Algorithms and Applications]. Saraiva.
