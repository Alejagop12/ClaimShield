# What is a model?

A model is a program that learned from examples instead of following rules that a person wrote.

| | Traditional automation | A model |
| --- | --- | --- |
| How it gets its behavior | A person writes: "if the authorization is empty, send an alert" | It sees many claims with their outcomes and finds patterns |
| Good at | Clear rules that never change | Cases with many combined signals |
| Weak at | Situations nobody wrote a rule for | Exact calculations and proving why it answered |
| How you correct it | Change the rule | Improve the examples and train again |

ClaimShield uses both. The model finds patterns and the rules check facts.

## Two families of models

For ClaimShield we can use two types, alone or together. You will [choose](choose-the-model.md):

| Family | How it works | Example |
| --- | --- | --- |
| **Table models** | Many ask questions about the columns: "was the authorization obtained?" | CatBoost |
| **Language models** | Read and write text | Qwen, Granite, Gemma |

The rest of this page explains language models. Tree models have [their own page](../3-training/train-a-tree-model.md).

## What is a language model?

The basic job of a **language model** is to continue a text. It does this in small pieces called **tokens**. A token can be a word, part of a word, a number or a symbol.

For each piece, the model gives a probability to the possible next tokens. Imagine that it has read a claim and must complete this answer:

```text
"expected_outcome": "____
```

| Possible next piece | Probability (example) |
| --- | --- |
| `denied` | 82% |
| `paid` | 17% |
| Anything else | 1% |

It writes one piece, adds it to the text and repeats the process until the answer is complete.

```mermaid
flowchart TD
    A["Read the claim and the text written so far"] --> B["Give a probability to each possible next piece"]
    B --> C["Choose a piece and write it"]
    C --> D{"Is the answer complete?"}
    D -->|No| A
    D -->|Yes| E["Return the answer"]
```

This explains two important things:

- **A model can be wrong with a confident tone.** It writes the most likely text. It does not look up the truth.
- **It has internal probabilities that we can read.** The app will use them to calculate the denial percentage. See [Test the model](../3-training/test-the-model.md#from-an-answer-to-a-percentage).

## What are weights?

**Weights** are the numbers inside the model. They decide which next piece gets a high probability. They are also called *parameters*.

Think of a sound mixer. Each slider changes the final sound a little. The [language models we are considering](choose-the-model.md) have between **2 and 8 billion sliders**. Nobody sets them by hand: training moves them.

A single weight does not mean "authorization" or "Medicare". What the model knows is spread across many weights that work together. That is why you cannot open the file and correct one fact. You correct it with better examples.

When you download a model, you are mostly downloading its weights.

## Why does the size matter?

Each weight takes space. This is the calculation for a model with 4 billion weights:

| How each weight is stored | Space per weight | 4 billion weights |
| --- | --- | --- |
| 16 bits | 2 bytes | About 8 GB |
| 4 bits | Half a byte | About 2 GB in theory. Real files of this size are [around 2.5 GB](https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF/tree/main), because some parts keep more detail |

Storing the weights with fewer bits is called **quantization**. It is similar to saving a photo with more compression: the file is much smaller and some detail is lost. That is why we test the compressed model too, not only the original.

The computer also needs memory for the claim, the answer and its other programs. A 2.5 GB file needs more than 2.5 GB of free memory.

## Three versions of the same model

```mermaid
flowchart LR
    A["Base model<br/>Understands language"] --> B["Instruct model<br/>Follows instructions"]
    B --> C["ClaimShield<br/>Reviews claims"]
```

1. **Base model:** learned from a huge amount of text.
2. **Instruct model:** the same model, after its authors taught it to follow requests. We start here. You will [choose which one](choose-the-model.md).
3. **ClaimShield:** the instruct model after we teach it our task with [fine-tuning](../3-training/how-training-works.md).

## What our model must not do alone

| Task | Who does it | Reason |
| --- | --- | --- |
| Recognize a risky combination in a claim | Model | It is a pattern |
| Calculate an appeal deadline | Rules | It is an exact calculation |
| Check if a field is empty | Rules | It can be verified with certainty |
| Add the date, the hash and the version | App | The model cannot know them |
| Decide on an unclear case | A person | There are medical and financial consequences |

## Check your understanding

1. Why can a model give a wrong answer that sounds correct?
2. What changes inside the model when we train it?
3. Why is the deadline calculated by a rule?

<details>
<summary>See the answers</summary>

1. It writes the most likely text. It does not verify facts.
2. The weights, or a small group of additional weights.
3. A date calculation must be exact, and a rule always gives the same result.

</details>

---

[All pages](../README.md) · [Choose the model](choose-the-model.md) →
