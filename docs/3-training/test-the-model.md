# Test the model

The test answers one question: **does ClaimShield help more than what we already have?**

A model can have a beautiful chart and still be useless. Do not skip this page.

```mermaid
flowchart TD
    A["Write your goals before testing"] --> B["Ask the model about<br/>the claims in test.csv"]
    B --> C["Compare with the correct answers"]
    C --> D["Calculate the measures"]
    D --> E["Compare with the base model<br/>and with a simple rule"]
    E --> F["Read the mistakes"]
    F --> G{"Is it good enough?"}
    G -->|Yes| H["Export and use it"]
    G -->|No| I["Improve the training examples"]
    I --> J["Train again"]
    J --> B
```

## Four possible results

| | The payer denied it | The payer paid it |
| --- | --- | --- |
| **The model said "denied"** | Correct alert | False alarm |
| **The model said "paid"** | **Missed denial** | Correct silence |

The two mistakes do not cost the same. A false alarm costs a few minutes of review. A missed denial can cost the full payment. This is why one general percentage is not enough.

## The measures

| Measure | The question | How to calculate it |
| --- | --- | --- |
| **Valid JSON** | Can a program read the answer? | Readable answers ÷ all answers |
| **Recall** | How many real denials did it find? | Correct alerts ÷ all real denials |
| **Precision** | When it warns, is it right? | Correct alerts ÷ all alerts |
| **Correct code** | Is the main code the right one? | Correct codes ÷ correct alerts |
| **Useful action** | Is the recommended action correct? | Correct actions ÷ all claims |

## A complete example

*The numbers are invented.* We test 200 claims: 100 were denied and 100 were paid.

| | Denied | Paid |
| --- | --- | --- |
| **Model: "denied"** | 80 | 10 |
| **Model: "paid"** | 20 | 90 |

- **Recall:** 80 ÷ 100 = **80%**. It found 80 of the 100 denials.
- **Precision:** 80 ÷ 90 = **89%**. Of its 90 alerts, 80 were correct.
- **Missed denials:** 20.

Can we accept 20 missed denials? The answer depends on the amount and on the work of the team. **That is a business decision, and you are the person who can make it.**

## Why total accuracy can deceive you

Imagine that only 10 of every 100 claims are denied. A model that always answers "paid" is correct 90% of the time. And it does not find a single denial.

## Compare it with two alternatives

| Alternative | What it proves |
| --- | --- |
| The **base model without training** | That your training improved something |
| A **simple rule**: "authorization required and missing means denied" | That a model is really necessary |

If the rule gives the same result, use the rule. It is cheaper, faster and easier to explain.

> **Careful with the practice dataset.** Its denials follow an [almost fixed rule](../2-data/practice-dataset.md#what-we-found-when-we-checked-it). A result close to 100% there means that the model found the rule. It does not mean that it will work with real claims.

## Read the mistakes

Numbers tell you **how much** it fails. The mistakes tell you **why**. Review them one by one and classify them:

| Type of mistake | What it usually needs |
| --- | --- |
| It always fails with one payer | More examples from that payer, or a rule |
| It confuses two codes | Pairs of examples that show the difference |
| It invents a missing document | Examples where nothing is missing |
| It writes text outside the JSON | Check the outputs and use structured output |
| The "correct answer" was wrong | Correct the dataset |

Then write **new** examples of the same type. Do not copy the test claims into the training file: the model would have seen the exam.

## From an answer to a percentage

The report shows `denial_probability: 82.4`. This is where it comes from:

```mermaid
flowchart TD
    A["The model is about to write<br/>denied or paid"] --> B["The app reads the probability<br/>of each option"]
    B --> C["Compare many scores with<br/>what really happened"]
    C --> D["Correct the scale"]
    D --> E["Show the percentage"]
```

1. When the model writes the result, it gives an internal probability to `denied` and `paid`. [Ollama's API](https://docs.ollama.com/api/chat) can return it with an option called `logprobs`.
2. That number is not yet reliable. A model can be too sure of itself.
3. **Calibration** compares it with reality. We put the validation claims in groups:

| The model said (average) | Really denied | Conclusion |
| --- | --- | --- |
| 20% | 21% | Good |
| 50% | 48% | Good |
| 90% | 70% | Too sure. The app must lower it |

*The numbers are invented.*

A calibrated 80% means that, of 100 claims with that score, about 80 are denied. Until we check this, the app should show only `low`, `medium` or `high`.

## Write your goals first

If you decide the goal after seeing the result, it is easy to accept any number. Complete this before the test:

```text
Minimum valid JSON:
Minimum recall:
Minimum precision:
It must beat the simple rule by:
Mistakes that I will not accept:
```

## Record every test

| Run | Date | Base model | Test claims | Valid JSON | Recall | Precision | Correct code | Decision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | | | | | | | | |

Test also the **final GGUF file**, because compression can change some answers.

## Check your understanding

1. The model finds all the denials, but it also marks almost every paid claim. Which measure is high and which is low?
2. Why do we not use the test claims to train?

<details>
<summary>See the answers</summary>

1. Recall is high and precision is low.
2. Because we would be measuring memory, not learning.

</details>

---

← [Read the charts](read-the-charts.md) · [All pages](../README.md) · [LM Studio and Ollama](../4-run-locally/lm-studio-and-ollama.md) →
