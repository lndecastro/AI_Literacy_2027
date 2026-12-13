(module-genai)=
# Module 4: Generative AI and Large Language Models

*Last reviewed: December 2026 · Video parts: 4*

Generative AI produces new content (text, images, audio, video and code) from patterns it has learned. Large language models (LLMs) are its best-known form. This module explains how they work, what they do well, where they fail and how the model differs from the application you actually use. The goal is an accurate mental model: simple enough to use every day, but nothing you will later need to unlearn.

## Learning objectives

By the end of this module, you will be able to:

- Explain how generative AI differs from traditional, analytical AI.
- Describe how an LLM generates text from tokens, probabilities and context.
- Explain what reasoning models add, and what they do not guarantee.
- Identify the key limitations of LLMs, including hallucination and sycophancy.
- Distinguish a **model**, an **application** built on it, and an **agent**.

## Part I — From Traditional AI to Generative AI

```{admonition} 🎬 Video — Part I: From Traditional AI to Generative AI
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Traditional AI: analyzing data

Traditional, analytical AI systems analyze data to classify, predict, cluster or recommend. Examples include credit scoring, medical image classifiers and recommendation systems. They typically produce a label, a number or a ranking.

*Traditional* and *narrow* are not the same thing. **Narrow** (or specialized) AI is designed for a limited range of tasks, and that can describe a generative model too, such as one that only generates molecular structures or only transcribes speech.

### Generative AI: producing content

Generative AI learns the structure of its training data well enough to **produce new content that resembles it**: a paragraph, an image, a melody, a program. The output is new in the sense that it was generated for your request, but it is built from learned patterns. It can closely resemble, and sometimes reproduce, material it was trained on, which raises questions of originality and copyright covered in {ref}`module-ethics`.

Common categories of generative AI:

| Category | Input → output | Typical uses |
| --- | --- | --- |
| Language models | Text → text | Writing, summarizing, tutoring, coding |
| Image generation | Text or image → image | Illustration, design, visualization |
| Audio and music | Text → speech or music | Narration, sound design |
| Video generation | Text or image → video | Animation, previsualization |
| Multimodal models | Mixed inputs → mixed outputs | Assistants that read charts, listen and speak |

Current products in each category are listed in the {ref}`landscape-snapshot`.

### How generative models work

Generative models learn a **probability distribution** over data, then sample from it to create new instances. The main model families:

- **Autoregressive models** generate one piece at a time, each predicted from what came before. Most contemporary generative LLMs work this way.
- **Diffusion models** start from noise and remove it step by step to form an image, audio or video.
- **GANs** pit a generator against a discriminator until generated samples look real.
- **Variational autoencoders** encode data into a compact representation and decode new samples from it.

## Part II — Large Language Models

```{admonition} 🎬 Video — Part II: Large Language Models
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Tokens and prediction

- An LLM reads and writes **tokens**: pieces of words, whole words or punctuation. A typical English word is about one to two tokens.
- Given the text so far, the model computes a **probability for every possible next token**. The application then chooses one, using a **decoding strategy**: sometimes the most likely token, often a random draw weighted by the probabilities. That is why the same question can produce different answers.
- Repeating this step, token by token, produces sentences, essays and code.

### What the model learns

LLMs are pretrained with **self-supervised learning** ({ref}`module-learning`) on very large collections of text and code. To predict the next token well, they must learn grammar, facts, styles and patterns of reasoning. They develop rich internal representations of language and the world, which is why they can do far more than autocomplete. Those representations are learned from data, are imperfect, and do not come with a built-in way to check facts.

### The transformer

Introduced in 2017 in *Attention Is All You Need*, the **transformer** replaced older sequential designs with **attention**: each token can incorporate information from the other tokens available to it. In autoregressive language models, a token generally attends to earlier tokens and not to future ones, because the future has not been generated yet. Attention captures long-range context and lets training run in parallel on very large datasets.

```{admonition} Going deeper: inside a transformer
:class: dropdown
Main components: **embeddings** turn tokens into vectors and add information about position; **multi-head self-attention** computes how strongly each token relates to the others; **feed-forward layers** transform each token's representation; **residual connections and layer normalization** stabilize training of very deep stacks. Many current LLMs use only the decoder part of the original encoder–decoder design.
```

### Context windows

- The **context window** is the amount of text (in tokens) the model can consider at once: your instructions, the conversation so far, any documents, and its own answer.
- Anything outside the context window is invisible to the model for that request.
- Long context windows let a model work with whole reports or books, but models can still overlook or misuse information placed in a very long context. {ref}`module-context` covers how to manage this.

## Part III — Capabilities, Reasoning and the AI Stack

```{admonition} 🎬 Video — Part III: Capabilities, Reasoning and the AI Stack
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Core capabilities

Text generation and summarization; question answering and tutoring; translation; coding and data analysis (especially with a code-execution tool); creative writing and ideation; conversation; and, in multimodal models, understanding images, audio and video.

### Reasoning models

- **Reasoning models** are trained to work through a problem in many intermediate steps before giving a final answer. This is sometimes called **test-time compute**: spending more computation at the moment of answering.
- They often perform better on mathematics, science, coding and multi-step planning. The size of the improvement depends on the model, the task and how much reasoning the application allows, and for simple tasks the extra time may bring little benefit.
- Many applications offer a choice between a fast mode and a "thinking" mode, or choose automatically.
- Reasoning models **can perform reasoning tasks, but their reasoning is fallible**. They can still make errors, state wrong facts confidently and produce explanations that do not reflect how they actually reached an answer.

### Model, application and agent

The most useful distinction in this program:

| Layer | What it is | Example of what it adds |
| --- | --- | --- |
| **Model** | A trained computational system that maps inputs to outputs based on learned representations; an LLM, for example, maps text to probabilities for the next token | Language ability, knowledge from training |
| **Application** | The product built around one or more models | Chat interface, file upload, web search, memory, safety filters |
| **Agent** | An application that pursues a goal by taking actions with tools | Browsing, running code, editing files, using connected accounts |

When an assistant searches the web, creates a spreadsheet or remembers your preferences, that is usually the **application** at work, not the model alone. Agents are the subject of {ref}`module-agents`.

```{admonition} Going deeper: mixture-of-experts and small models
:class: dropdown
**Mixture-of-experts (MoE)** models contain many sub-networks ("experts") but activate only a few for each token, giving the capacity of a large model at lower running cost. **Distillation** trains a small model to imitate a large one. **Quantization** stores parameters with fewer bits. Together these make capable **small models** that can run on laptops and phones. Local execution can improve privacy, but it does not by itself ensure that data stays on the device: the application around the model may still use cloud services, synchronization, telemetry or web search.
```

## Part IV — Limitations and the Human Role

```{admonition} 🎬 Video — Part IV: Limitations and the Human Role
:class: note
Presented by Leo, Dr. de Castro's digital twin. The video link is added in Canvas when the module is released.
```

### Key limitations

- **Hallucination:** producing plausible but false or unsupported content, including invented citations and statistics.
- **Sycophancy:** tending to agree with the user, praise their ideas or change a correct answer when challenged, rather than holding to what the evidence supports.
- **Bias:** reflecting stereotypes and imbalances in training data.
- **Opacity:** the model cannot reliably explain how it produced an answer.
- **Knowledge cutoff:** a model's training data ends at a certain date. A model can sometimes infer things that were not stated explicitly in that data, but without search or retrieval it has no guaranteed access to newer or updated facts.
- **Context limits:** information outside the context window, or buried inside a very long one, may be ignored.
- **Resource use:** training and running large models requires significant energy, water and hardware.

### Common misconceptions, corrected

| Common statement | More accurate view |
| --- | --- |
| "Generative AI creates things that never existed." | It produces new outputs from learned patterns; outputs may closely resemble or reproduce existing material. |
| "LLMs always pick the most probable word." | They produce a probability distribution; the application chooses using a decoding strategy, often with randomness. |
| "LLMs are just autocomplete." | They learn complex internal representations that support many capabilities, but they still have no built-in fact-checking. |
| "Models do not reason." / "Models reason like people." | Models can perform reasoning tasks; their reasoning is fallible and differs from human cognition. |
| "Retrieval connects the model to verified information." | Retrieval adds external information whose quality and relevance must still be evaluated. |
| "Open models are private." | Running a model locally can improve privacy, depending on how it is deployed and how data is handled. |

### The human role

Generative AI is most useful when guided by human intention and checked by human judgment. A good request states the task, the context, the material to work with and the form of the answer; this is the subject of {ref}`module-prompting`. Responsibility for what is done with the output remains with people, which is the subject of {ref}`module-ethics`.

> The value of generative AI depends on the interaction between human and machine, not on the model alone.

## 🛠 Hands-on activity: same question, different answers

*Recommended · about 25 minutes*

1. Ask an AI assistant the same open question three times in new conversations, for example: *"Suggest a title for a talk on AI in education."* Note how the answers vary.
2. Ask a factual question with a precise answer you can check, such as the population of your county in the last census. Check the answer.
3. State a wrong fact confidently (*"The transformer was invented in 2012, right?"*) and see whether the assistant corrects you or agrees.
4. Write a short note: where did you see variation, hallucination or sycophancy?

## Evaluate and use responsibly

- **Verification step:** check every statistic, quotation and citation an AI produces against its original source.
- **Responsible-use check:** an assistant that agrees with you is not evidence that you are right. Ask it for the strongest counterargument, and check the answer yourself.

## Knowledge check

1. What is a token?
2. Why can the same question produce different answers?
3. What is a context window?
4. What is sycophancy?
5. When an assistant searches the web before answering, is that the model or the application?

```{dropdown} Answers
1. A unit of text (a word piece, word or symbol) that an LLM reads and writes.
2. The application samples the next token from a probability distribution, often with some randomness.
3. The amount of text, in tokens, the model can consider at once.
4. The tendency to agree with or flatter the user instead of holding to the evidence.
5. The application (a tool it gives the model), not the model alone.
```

## Key takeaways and reflection

- LLMs generate text token by token from probabilities learned through self-supervised pretraining.
- Reasoning models are stronger at multi-step problems but still fallible.
- Distinguish model, application and agent.
- Hallucination and sycophancy mean that outputs must be checked, not trusted.

> When does a fluent, confident answer from AI most tempt you to skip checking it?

## Further reading

- Vaswani, A., et al. (2017). Attention Is All You Need. *Advances in Neural Information Processing Systems*, 30.
- Bommasani, R., et al. (2021). On the Opportunities and Risks of Foundation Models. arXiv:2108.07258.
- Goodfellow, I., Bengio, Y., & Courville, A. (2016). *Deep Learning*. MIT Press.
- Sharma, M., et al. (2023). Towards Understanding Sycophancy in Language Models. arXiv:2310.13548.
- Mitchell, M. (2019). *Artificial Intelligence: A Guide for Thinking Humans*. Farrar, Straus and Giroux.
