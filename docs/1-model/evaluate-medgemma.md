# Evaluate MedGemma

MedGemma is a family of open models from Google adapted to medicine. It is option 18 on the [list](choose-the-model.md#the-20-options). It looks like the obvious choice for medical claims. **Is it?** This page gives you the information to decide. It does not decide for you.

## There is already a newer version

| | MedGemma 1.5 4B | MedGemma 2 E4B |
| --- | --- | --- |
| Page | [google/medgemma-1.5-4b-it](https://huggingface.co/google/medgemma-1.5-4b-it) | [google/medgemma-2-E4B-it](https://huggingface.co/google/medgemma-2-E4B-it) |
| Published on Hugging Face | January 2026 | December 2026 |
| Weights | 4.3 billion | 8.0 billion |
| 4-bit file | [2.5 GB](https://huggingface.co/unsloth/medgemma-1.5-4b-it-GGUF/tree/main) | [5.1 GB](https://huggingface.co/unsloth/medgemma-2-E4B-it-GGUF/tree/main) |
| Built from | Gemma 3 | Gemma 4 E4B, option 20 |
| License | Google's health AI terms | The same terms |

So there are two questions: *is a medical model better for us?* and, if it is, *which version?*

## What Google measured

Scores published in [Google's model card](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card). Higher is better.

| Test | What it measures | MedGemma 1.5 | MedGemma 2 | Gemma 4 E4B, not medical |
| --- | --- | --- | --- | --- |
| MedQA | Medical exam questions | 69.1 | 82.3 | 74.0 |
| PubMedQA | Questions about medical research | 67.6 | 78.6 | 73.0 |
| EHRQA, text | Questions about a medical record | 89.6 | 97.4 | 97.1 |
| EHRQA, FHIR | The same, with structured data | 58.0 | 95.6 | 94.6 |
| Grounded Clinical QA | Answering only with the given source | 13.1 | 94.8 | 85.2 |

EHRQA and Grounded Clinical QA are Google's internal tests, so other people cannot repeat them.

**Before reading on, look at the table and answer:** what surprises you?

<details>
<summary>Compare with our reading</summary>

- Version 1.5 is below the general Gemma 4 E4B in these five tests. Being "medical" does not make an older model better than a newer one.
- MedGemma 2 is above Gemma 4 in medical knowledge. In reading records, the difference is small.
- **None of these tests measures claim denials.** They do not tell us which one is better for ClaimShield.

</details>

## For and against

| For | Against |
| --- | --- |
| It learned from medical text and records | Many denials are administrative: a missing authorization, a late claim, a duplicate |
| It could help with medical necessity (CO-50) and clinical notes | Our first examples have columns, not notes |
| Version 1.5 has a small file | Version 1.5 is older, and version 2 needs twice the space |
| It can be fine-tuned and published | It has more conditions than an Apache 2.0 license |

## What the license asks for

This is a summary to help you read, not legal advice. Read the [terms](https://developers.google.com/health-ai-developer-foundations/terms) and the [prohibited uses](https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy).

| Condition | What it means for ClaimShield |
| --- | --- |
| It prohibits **automated decisions** in areas such as healthcare and insurance | A person must decide. ClaimShield could never stop or send a claim by itself |
| The people who receive our model must accept the same restrictions | We must include the terms and a notice with the published model |
| Changed files must say that they were changed | We must document the fine-tuning |
| Google's trademarks cannot suggest its support | We can say "fine-tuned from MedGemma", but not that Google approves it |

Human review is already part of our design. With this base, it would also be a condition of the license.

## A test that answers our question

```mermaid
flowchart TD
    A["Prepare 20 synthetic claims"] --> B["10 administrative denials<br/>CO-197, CO-16, CO-29"]
    A --> C["10 clinical denials<br/>CO-50, with a short note"]
    B --> D["Ask MedGemma and<br/>a general model"]
    C --> D
    D --> E{"Where does<br/>MedGemma win?"}
    E -->|Only in clinical cases| F["How many of your<br/>denials are clinical?"]
    E -->|In both| G["Strong candidate"]
    E -->|In none| H["Prefer the simpler license"]
```

Use the same instruction and temperature `0` in [LM Studio](../4-run-locally/lm-studio-and-ollama.md). Complete the table:

| | MedGemma 1.5 | MedGemma 2 | General model: ______ |
| --- | --- | --- | --- |
| Administrative cases correct, out of 10 | | | |
| Clinical cases correct, out of 10 | | | |
| Valid JSON, out of 20 | | | |
| Invented facts | | | |
| Seconds for each answer | | | |

Twenty claims do not prove who is best. They help you to decide if MedGemma deserves to be one of your three finalists.

## Your conclusion

```text
Does it deserve to be a finalist? Which version?
The reason:
What percentage of the denials I know are clinical:
Can we accept the license conditions?
```

## Debate it with Claude

> *"I will defend MedGemma for ClaimShield. Contradict me with evidence, and then let's change sides."*

---

← [Choose the model](choose-the-model.md) · [All pages](../README.md) · [What the model receives](what-the-model-receives.md) →
