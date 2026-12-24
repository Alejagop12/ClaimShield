# How training works

Training changes the numbers inside a model so its answers get closer to the correct ones. This page explains what happens when you press **Start Training**.

## What is fine-tuning?

**Fine-tuning** is training a model that already knows language so it learns one specific job.

Imagine a new employee who already reads, writes and follows instructions. In your billing department, you do not teach them English. You show them claims with the correct decisions, correct their mistakes and repeat.

| | Training from zero | Fine-tuning |
| --- | --- | --- |
| Starts with | Random weights | A model that understands language |
| Needs | Enormous amounts of text and many GPUs | Hundreds or thousands of good examples and one GPU |
| Result | A general model | A model specialized in our task |

## Fine-tuning is not the only option

Before training, always ask if a simpler method is enough.

| Method | What it does | Use it when |
| --- | --- | --- |
| **Better instructions** (prompting) | Explains the task better, without changing the model | The model can already do it |
| **Giving it documents** (RAG) | Looks for information and adds it to the question | The facts change often, such as payer policies |
| **Fine-tuning** | Changes the model's behavior | You need a constant format and a repeated type of decision |
| **Rules** | Applies a fixed instruction | The answer can be calculated or verified |

For ClaimShield, fine-tuning teaches **how to review a claim and how to answer**. The changing details of each payer belong in the rules, because retraining for every policy change would not be practical.

## What happens in each step

```mermaid
flowchart TD
    A["Take a group of claims"] --> B["The model predicts the answers"]
    B --> C["Compare with the correct answers"]
    C --> D["Measure the error: the loss"]
    D --> E["Calculate which weights<br/>should go up or down"]
    E --> F["Move them a little"]
    F --> G{"Are there steps left?"}
    G -->|Yes| A
    G -->|No| H["Save the result"]
```

**An example.** The correct answer is `denied`. At the beginning, the model gives it a probability of 30%. The error is high, so the weights move to make `denied` more likely for similar claims. After many examples, the probability may be 85%. The model did not memorize a rule written by you: it adjusted its numbers.

## Which weights are trained?

Changing the 4 billion weights of a medium-size model needs a lot of memory. We use a method called **LoRA**:

1. The original weights are **frozen**. They do not change.
2. A small group of new weights is added, called an **adapter**.
3. Only the adapter is trained.

It is like putting notes on the pages of a textbook. The book stays the same, but the notes change how you use it.

```mermaid
flowchart TD
    A["Base model<br/>Frozen weights"] --> C["They work together<br/>during training"]
    B["LoRA adapter<br/>Weights that learn"] --> C
    C --> D["Merge them at the end"]
    D --> E["ClaimShield<br/>One complete model"]
```

**How small is the adapter?** For Qwen3-4B, one of the candidates, with a rank of 16 it has about **33 million weights**. That is less than 1% of the model. We calculated it from the model's [published configuration](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/config.json). Other candidates give different numbers.

**QLoRA** is LoRA with the frozen model compressed to 4 bits. It uses less memory, which is what makes training possible on a free GPU.

## The settings

You do not need to change everything. Start with the recommended values and change **one thing at a time**, so you know what caused the difference.

| Setting | What it means | First value | If it is too high | If it is too low |
| --- | --- | --- | --- | --- |
| **Epochs** | Complete passes through the examples | 1 to 3 | Memorizes | Does not learn enough |
| **Learning rate** | How much the weights move | `2e-4`, which is 0.0002 | Unstable learning | Very slow learning |
| **Batch size** | Examples processed at the same time | 4 | Runs out of memory | Slower |
| **Gradient accumulation** | Groups that are added before moving the weights | 8 | Fewer adjustments in each epoch | Less stable adjustments |
| **LoRA rank** | Size of the adapter | 16 | More memory, can memorize | May not learn difficult cases |
| **Context length** | Maximum text for each example | 2048 tokens | More memory | Cuts the text, and may cut the answer |

## How to calculate the steps

A **step** is one adjustment of the weights. With batch size 4 and gradient accumulation 8, each step uses:

```text
4 × 8 = 32 examples
```

With 1,000 examples:

```text
1,000 ÷ 32 = about 31 steps for each epoch
```

So a test of 60 steps is almost two complete passes.

## Memorizing is not learning

| | Underfitting | Good learning | Overfitting |
| --- | --- | --- | --- |
| Comparison | Did not study | Understood the subject | Memorized the answers |
| Claims it has seen | Bad | Good | Almost perfect |
| New claims | Bad | Good | Bad |
| What to do | More training or better examples | Go to the test | Fewer epochs or more variety |

This is why we keep a separate validation and test group.

## Train with recent data

Payers change their rules, and codes change every year. A model trained with old claims learns rules that no longer exist.

We measured it with real Medicare claims, always testing with 2026:

| Trained with | Result in 2026 (AUC) |
| --- | --- |
| 2012 to 2014 | 0.57 |
| 2023 to 2025 | **0.72** |

0.50 is a coin toss and 1.00 is perfect. It was the same model and the same amount of data. Only the years changed. It was one run for each period. [See the four periods](../2-data/claim-sources.md#recent-data-teaches-more)

**What to do:** give priority to the newest years, test with the last one, and train again when a source publishes a new file.

## Why do we need a GPU?

Training repeats an enormous number of multiplications. A normal processor does few at a time. A **GPU** does thousands at once. It also needs its own memory, called **VRAM**, to hold the model. Colab and Kaggle let you use one through the internet, so you do not have to buy it.

## What you will have at the end

| File | What it is | What it is for |
| --- | --- | --- |
| Adapter (LoRA) | Only the new weights | Continuing or repeating the work. It needs the base model |
| Merged model | The base and the adapter together | Converting to other formats |
| GGUF | The complete model, usually compressed | Ollama, LM Studio and the app |

## Check your understanding

1. What is the difference between giving the model a policy document and fine-tuning it?
2. With 640 examples, batch size 4 and accumulation 8, how many steps are there in an epoch?
3. The model is perfect with the training claims and bad with new ones. What happened?

<details>
<summary>See the answers</summary>

1. The document gives it information for one question. Fine-tuning changes its behavior for all questions.
2. 640 ÷ 32 = 20 steps.
3. Overfitting: it memorized the examples.

</details>

---

← [Practice dataset](../2-data/practice-dataset.md) · [All pages](../README.md) · [Train a tree model](train-a-tree-model.md) →
