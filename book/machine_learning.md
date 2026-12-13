(module-learning)=
# Module 3: How Machines Learn

*Last reviewed: December 2026 · Video parts: 2*

A machine learns when its performance on a task improves with experience. This module explains the main ways that happens: the **learning paradigms**, which describe what information a system learns from, and the **learning strategies**, which describe how learning is organized, shared and combined. It ends with the life cycle of a modern AI model, and with a distinction many people get wrong: the difference between *training* a model and simply *giving it information*.

## Learning objectives

By the end of this module, you will be able to:

- Distinguish the five learning paradigms: supervised, unsupervised, semi-supervised, self-supervised and reinforcement learning.
- Describe the main learning strategies: transfer, federated, evolutionary, hybrid and multimodal learning.
- Explain the stages of building a modern model: pretraining, post-training and inference.
- Explain why a model can do well in testing and badly in real use.
- Distinguish training, fine-tuning, prompting, retrieval and memory.

## Part I — Learning Paradigms

```{admonition} 🎬 Video — Part I: Learning Paradigms
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

The way a machine learns depends on the **kind of information** available and the **goal** of learning.

![Five learning paradigms and what each learns from: supervised (labeled examples, such as spam filters); unsupervised (unlabeled data, finding structure such as customer segments); semi-supervised (a few labels plus many unlabeled examples, such as medical images); self-supervised (labels made from the data itself, used to pretrain language and image models); and reinforcement (rewards and penalties from acting, used in games, robotics and reasoning models)](images/LearningParadigms2027.png)

### Supervised learning

- The model learns from **labeled examples**: inputs paired with the correct output.
- Goal: learn a function from inputs to outputs that also works on new cases.
- Examples: predicting house prices (regression); classifying email as spam or not (classification).
- Common algorithms: linear regression, decision trees, random forests, support vector machines, neural networks.

> Supervised learning is learning by example.

### Unsupervised learning

- The model works with **unlabeled data** and finds structure on its own.
- Goal: discover groups, patterns or simpler representations.
- Examples: customer segmentation, topic discovery, dimensionality reduction for visualization.
- Common techniques: clustering (k-means, hierarchical, density-based), association rules, principal component analysis.

### Semi-supervised learning

- Combines a **small amount of labeled data** with a **large amount of unlabeled data**.
- Useful when labeling is expensive, as with medical images or legal documents.
- Methods include self-training, co-training and graph-based learning.

### Self-supervised learning

- The model creates its own training signal **from the data itself**, by hiding part of the input and learning to predict it.
- A language model learns by predicting the next word (token) in billions of sentences; an image model may learn by filling in masked parts of pictures.
- No human labeling is needed, so self-supervised learning can use enormous amounts of raw data.
- It is the paradigm behind the **pretraining** of large language models and other foundation models ({ref}`module-genai`).

> Self-supervised learning turns raw data into its own teacher.

### Reinforcement learning

- An **agent** acts in an **environment**, receives **rewards** or penalties, and learns a **policy** that maximizes long-term reward.
- Core elements: agent, environment, state, action, reward.
- Applications: game playing, robotics, resource management.
- Reinforcement learning has gained a new role in modern AI:
  - **Reinforcement learning from human feedback (RLHF):** people compare model answers, and the model is tuned toward the preferred ones. This shapes how assistants respond.
  - **Reinforcement learning from verifiable rewards:** the model is rewarded when its answer can be checked as correct, for example a math result or code that passes tests. This is a key ingredient of **reasoning models**.

The word *agent* here is the same idea you will meet again in {ref}`module-agents`: a system that acts toward a goal and adjusts to feedback.

## Part II — Learning Strategies

```{admonition} 🎬 Video — Part II: Learning Strategies
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

Paradigms describe *what information* a system learns from. **Strategies** describe *how* learning is organized: reused, shared, evolved or combined.

### Transfer learning

- Knowledge learned on one task or dataset is **reused** for another.
- The reuse can take several forms: **fine-tuning** some or all of the pretrained model, using the pretrained model as a **fixed feature extractor** and training only a small new component on top, or other reuse strategies.
- Example: a model pretrained on general images, adapted to identify findings in X-rays.
- Reduces the data and cost needed for specialized tasks.

### Federated learning

- Federated learning allows multiple devices or organizations to **train collaboratively without pooling their raw data**. Each trains locally and shares only model updates.
- This can reduce certain privacy risks in settings such as hospitals, banks and mobile phones. It does not guarantee privacy by itself: information can sometimes be inferred from the shared updates, so additional safeguards, such as secure aggregation or differential privacy, may be necessary.

### Evolutionary learning

- Uses selection, mutation and recombination to improve a **population** of candidate solutions over generations.
- Examples: genetic algorithms, evolution strategies, differential evolution, genetic programming.
- Can evolve network designs, tune settings or discover formulas.

### Hybrid learning

- Combines different **methods or representations** to use their strengths together: neuro-fuzzy systems join neural learning with fuzzy rules, fuzzy-evolutionary systems tune fuzzy rules by evolution, and neuro-symbolic systems join neural networks with symbolic, logical representations, often for better explainability. What is combined is usually methods and representations, not necessarily learning paradigms.

### Multimodal learning

- Learns from **several kinds of data at once**: text, images, audio, video, sensor readings.
- Today's leading assistants are multimodal: they can read a chart, listen to speech and answer in text.

| Strategy | Core idea | Main benefit | Example |
| :--- | :--- | :--- | :--- |
| Transfer | Reuse what was learned elsewhere | Less data and cost | Adapting a pretrained model to a specialty |
| Federated | Train together without pooling raw data | Reduced data centralization | Hospitals improving a shared model |
| Evolutionary | Evolve a population of solutions | Global search, creativity | Evolving network designs |
| Hybrid | Combine methods or representations | Interpretability and flexibility | Neuro-symbolic systems |
| Multimodal | Learn across data types | Richer understanding | Assistants that see and hear |

![Five learning strategies: transfer (reuse knowledge from one task in another, by fine-tuning or as a fixed feature extractor); federated (train collaboratively without pooling raw data, which reduces centralization but does not guarantee privacy on its own); evolutionary (improve a population of candidate solutions); hybrid (combine methods or representations); multimodal (learn from several kinds of data at once)](images/LearningStrategies2027.png)

## How a modern model is built

Large AI models are built in stages. Knowing them helps you understand what a model can and cannot know.

| Stage | What happens | Paradigm used |
| --- | --- | --- |
| **Pretraining** | The model learns general patterns from a very large dataset. It is usually the most compute-intensive single training stage. | Self-supervised |
| **Post-training** | The model is shaped to follow instructions, be helpful and avoid harm, and for reasoning models, to work through problems. | Supervised fine-tuning and reinforcement learning |
| **Inference** | The finished model answers your requests. Its parameters do not change while it does. | — |

Costs are spread across all three stages. Post-training can be substantial, especially for reasoning models, and the cumulative cost of inference for a widely used model can exceed its training cost over time.

After release, developers monitor the model and may train new versions. Your conversation does **not** retrain the model in real time.

### Training is not the same as giving information

| What happens | Does the model itself change? | Example |
| --- | --- | --- |
| **Training** | Yes, its parameters change | A lab pretrains a new model |
| **Fine-tuning** | Yes, a copy is adjusted for a task | A company adapts a model to its support tickets |
| **Prompting** | No; information is used for this conversation only | You paste a document and ask for a summary |
| **Retrieval** | No; the system looks up documents and adds them to the context | An assistant searches the web or your files before answering |
| **Memory** | No; the application stores notes and adds them to future conversations | An assistant remembers that you prefer short answers |

This distinction returns in {ref}`module-context`, which shows how to design the information a model receives.

## Generalization: why models fail in new situations

- Data are usually divided into three sets:
  - **Training data**, from which the model learns.
  - **Validation data**, used to compare versions of the model and tune its settings.
  - **Test data**, held back until the end and used once to estimate how the final model performs on data it has not seen.
- If the test set is used again and again to make design choices, it stops being an independent check, and the reported performance becomes too optimistic.
- Good test results mean the model **generalizes** to data *like* the test data, not to every situation.
- When real cases differ from the training data (a different population, a new type of document, a changed environment), performance can drop sharply. This is called **distribution shift**.
- **Overfitting** happens when a model memorizes its training data instead of learning patterns that transfer.

```{admonition} Going deeper: evaluation measures
:class: dropdown
Accuracy alone can mislead. In a dataset where 95% of emails are not spam, a model that always says "not spam" is 95% accurate, yet it is an inadequate spam detector because it never finds a single spam message. Precision (of the items flagged, how many were right), recall (of the true items, how many were found) and their combination, the F1 score, give a fuller picture. For generative models, evaluation also uses human ratings and benchmark tests, each with its own limits.
```

## From data to knowledge

The learning process is a cycle: collect data, prepare it, train, evaluate, deploy, monitor, and feed what you learn back in.

![The AI learning cycle as a loop of six stages: data collection, preprocessing, learning, evaluation, deployment, and a feedback loop of monitoring and retraining that leads back to data collection](images/LearningCycle.png)

## 🛠 Hands-on activity: does the model remember me?

*Recommended · about 20 minutes*

1. Ask an AI assistant: *"Do you learn from our conversation? Will my information change your model?"*
2. Compare its answer with the table *Training is not the same as giving information* and with the assistant's published privacy or data-use page.
3. Identify which rows apply to the assistant you use (memory, retrieval, use of conversations for future training).
4. Write three sentences explaining, in plain words, what happens to your information.

## Evaluate and use responsibly

- **Verification step:** a model's description of how it works can be wrong. Check claims about training and memory against the provider's documentation.
- **Responsible-use check:** a model trained on data unlike your situation may fail without warning. Before relying on AI for a decision, ask question 3 of the {ref}`responsible-use checklist <responsible-use-checklist-intro>`: *What happens if the AI is wrong?*

## Knowledge check

1. Which paradigm learns from labels created out of the data itself?
2. Which paradigm learns through rewards and penalties?
3. What is the difference between transfer learning and federated learning?
4. What is the difference between pretraining and post-training?
5. When you paste a document into a chat, is the model being trained?

```{dropdown} Answers
1. Self-supervised learning.
2. Reinforcement learning.
3. Transfer learning reuses a trained model for a new task; federated learning trains one model across many parties without pooling their data.
4. Pretraining teaches the model general patterns from a very large dataset, mostly through self-supervised learning. Post-training then shapes the pretrained model to follow instructions, be helpful, avoid harm and, for reasoning models, work through problems, using supervised fine-tuning and reinforcement learning.
5. No. The document is used as context for that conversation; the model's parameters do not change.
```

## Key takeaways and reflection

- Five paradigms describe what a system learns from; self-supervised learning is the basis of foundation models.
- Strategies describe how learning is reused, shared, evolved and combined.
- Models are pretrained, post-trained, then used; using a model does not retrain it.
- Good test results do not guarantee good results in a new situation.

> Think of a decision in your field where AI could help. How might the data it learned from differ from the situations it would face?

## Further reading

- Mitchell, T. M. (1997). *Machine Learning*. McGraw-Hill.
- Goodfellow, I., Bengio, Y., & Courville, A. (2016). *Deep Learning*. MIT Press.
- Sutton, R. S., & Barto, A. G. (2018). *Reinforcement Learning: An Introduction* (2nd ed.). MIT Press.
- Ouyang, L., et al. (2022). Training language models to follow instructions with human feedback. *Advances in Neural Information Processing Systems*, 35.
- Russell, S., & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach* (4th ed.). Pearson.
- Kairouz, P., et al. (2021). Advances and Open Problems in Federated Learning. *Foundations and Trends in Machine Learning*, 14(1–2), 1–210. https://doi.org/10.1561/2200000083
