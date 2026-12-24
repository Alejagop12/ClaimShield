# Juan proposes: distill five models to create ClaimShield

| | |
| --- | --- |
| **Proposal by** | Juan Manuel Castillo Pinto |
| **For** | Maria Alejandra Gómez Piedrahita, to analyze, change or reject |
| **Date** | December 24, 2026 |
| **Status** | Waiting for Maria's analysis. **Nothing here has been tested or decided** |

This document is separate from the learning pages. It does not change the current plan.

## The proposal in one minute

No small model knows everything about claims. So we choose **five specialists**, take from each one only what it does best, and teach it to **one small model**: ClaimShield.

```mermaid
flowchart TD
    T1["1. CatBoost<br/>The risk analyst"] --> L
    T2["2. Qwen3-VL-8B<br/>The document reader"] --> L
    T3["3. MedGemma 2<br/>The clinical reader"] --> L
    T4["4. gpt-oss-20b<br/>The writer"] --> L
    L["Lessons<br/>Claims with answers"] --> T5["5. Granite Guardian<br/>The skeptic"]
    T5 --> M["A person reviews"]
    M --> S["The student<br/>Qwen3.5-4B"]
    S --> C["ClaimShield<br/>One model for Ollama,<br/>LM Studio and the app"]
```

This method is called **distillation**. The student learns from the **answers** of the teachers. Their files and weights are not mixed.

**What does the user download?** Only the student: about 3.4 GB. The four language teachers together need about 29 GB, and they stay in our workshop.

## What we take from each teacher

| # | Teacher | Specialty | What we take | What we do not take |
| --- | --- | --- | --- | --- |
| 1 | [CatBoost](https://catboost.ai) | Tables | The level of risk, and the columns that mattered | Sentences. It cannot write |
| 2 | [Qwen3-VL-8B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct) | PDF pages, scans and photos | The type of document, and the facts written in it | Opinions about the claim |
| 3 | [MedGemma 2 E4B](https://huggingface.co/google/medgemma-2-E4B-it) | Clinical notes and medical images | The clinical facts that support the request | **Diagnoses** |
| 4 | [gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b) | Reasoning and writing | A short explanation with its proof, in the correct JSON | Codes, rules or percentages from its memory |
| 5 | [Granite Guardian 4.1 8B](https://huggingface.co/ibm-granite/granite-guardian-4.1-8b) | Judging answers | A verdict: is this reason supported by the claim? | New reasons |

Above the five teachers there are three sources of truth: **what really happened, the official rules and Maria**. If a teacher contradicts them, the teacher is wrong.

## One claim, five lessons

A synthetic claim for a right knee replacement, with three files: an order, a clinical note and an X-ray.

```mermaid
flowchart TD
    A["Claim, order, note<br/>and X-ray"] --> B["1. CatBoost<br/>High risk: the authorization<br/>number is empty"]
    B --> C["2. Document reader<br/>The order exists, is signed<br/>and says right knee"]
    C --> D["3. Clinical reader<br/>8 weeks of physical therapy.<br/>The image shows a knee"]
    D --> E["4. Writer<br/>Request the authorization<br/>and attach the therapy record"]
    E --> F["5. Skeptic<br/>Each reason has its proof"]
    F --> G["One lesson<br/>for the student"]
```

### Teacher 1: CatBoost, the risk analyst

**Why this one:** claims are tables, and it is good with categories such as payer and code. In a quick test with real Medicare claims, it had an [AUC of 0.72](../2-data/claim-sources.md#do-they-contain-something-to-learn).

```json
{"risk_level": "high", "main_columns": ["prior_auth_number", "payer_type"]}
```

- **How it teaches:** we divide the training claims into five groups. It studies four and grades the fifth, until every group has a grade. A teacher must not grade the exercises that it studied.
- **Its limit:** it only knows the columns of its source. We need one CatBoost for each question.

### Teacher 2: Qwen3-VL-8B, the document reader

**Why this one:** it reads images and text in different positions, its license is open, and it is small enough for a free GPU.

```json
{
  "document_type": "physician_order",
  "procedure": "Total knee replacement",
  "side": "right",
  "signed": "yes",
  "date": "2026-11-03",
  "quote": "Right total knee arthroplasty"
}
```

- **What it changes:** today a person marks each document as [`yes`, `no` or `unknown`](../1-model/what-the-model-receives.md). With this lesson, ClaimShield could **suggest** the answer and the person would confirm it.
- **Its limit:** it can read a date or a number incorrectly. That is why it must copy the exact text in `quote`.

### Teacher 3: MedGemma 2, the clinical reader

**Why this one:** Google adapted it to clinical text, medical documents and medical images.

From a clinical note:

```json
{
  "previous_treatments": ["physical therapy, 8 weeks"],
  "supports_the_request": "partly",
  "missing": "the result of the physical therapy"
}
```

From an X-ray:

```json
{"image_type": "X-ray", "body_part": "knee", "side": "unknown", "matches_the_claim": "yes"}
```

The side is `unknown` when there is no visible R or L mark. The teacher must not guess it.

**What an X-ray can and cannot do here**

| ClaimShield can say | ClaimShield must never say |
| --- | --- |
| "There is an X-ray and it shows a knee" | "The patient has severe osteoarthritis" |
| "The claim is for a knee and the image shows a shoulder" | "The surgery is necessary" |
| "The written report of the X-ray is missing" | "The X-ray is normal" |

Its own [model card](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card) says that its answers are not intended to directly inform a diagnosis. Google's results also show that it depends on the test: 86.3 in one group of chest X-rays and 48.8 in another. We did not find a result for knees.

### Teacher 4: gpt-oss-20b, the writer

**Why this one:** it is larger than the student, it has an open license and its authors say that it runs with 16 GB of memory.

```json
{
  "key_factor": "no prior authorization",
  "proof": "prior_auth_number is empty and prior_auth_required is true",
  "recommended_action": "request_prior_auth"
}
```

- **How it teaches:** it receives the correct answer and the facts, and writes the explanation. It does not decide if the claim will be denied.
- **Its limit:** it can write something false with great confidence. Teacher 5 exists for this reason.

### Teacher 5: Granite Guardian, the skeptic

**Why this one:** IBM trained it to judge if an answer is supported by a text. A model that sounds sure and invents is the biggest danger of this project.

```json
{"reason": "The patient tried injections", "supported": "no", "why": "The note does not mention injections"}
```

- **How it teaches:** it creates pairs with one supported answer and one invented answer. The student learns to prefer the first one. This is called **preference training**.
- **Its limit:** its authors report a balanced accuracy of 0.76 when it checks answers against documents. Always guessing would give 0.50 and perfection would give 1.00. It helps, but a person must still review.

## The student

If we want to read documents and images, **the student must be able to see**.

| | Qwen3-4B-Instruct-2507 | **Qwen3.5-4B, proposed** |
| --- | --- | --- |
| Text | Yes | Yes |
| PDF pages, scans and images | **No** | Yes |
| License | Apache 2.0 | Apache 2.0 |
| Download, 4-bit | 2.5 GB | 2.7 GB, and 0.7 GB for the part that sees |
| Training on a free GPU | Easier | [Slower](../1-model/choose-the-model.md#19-qwen35-4b) |

If Maria decides that the first version only needs text, the first one is simpler, and teacher 2 is not necessary yet.

## From the lesson to the student

```mermaid
flowchart TD
    A["A teacher answers"] --> B{"Does it contradict<br/>the result or a rule?"}
    B -->|Yes| X["Out. Write down why"]
    B -->|No| C{"Does the skeptic<br/>find the proof?"}
    C -->|No| X
    C -->|Yes| D{"Does a person<br/>approve it?"}
    D -->|No| X
    D -->|Yes| E["It becomes<br/>a training example"]
```

At the beginning, Maria reviews **all** the lessons. Later, a random sample of each teacher. Every example keeps a column, `taught_by`, so we can find where an error came from.

## The work in phases

Phase 0 trains the student without teachers and checks that it opens in Ollama and LM Studio, with text and with an image. Then we add teachers step by step. If the result does not improve, that teacher leaves.

```mermaid
flowchart TD
    P0["Phase 0. Student alone,<br/>tested in Ollama"] --> P1["Phase 1. Add CatBoost"]
    P1 --> G1{"Better?"}
    G1 -->|Yes| P2["Phase 2. Add the writer<br/>and the skeptic"]
    G1 -->|No| R["Remove it or<br/>change the lessons"]
    P2 --> G2{"Fewer invented<br/>reasons?"}
    G2 -->|Yes| P3["Phase 3. Add the<br/>document reader"]
    G2 -->|No| R
    P3 --> G3{"Reads correctly?"}
    G3 -->|Yes| P4["Phase 4. Add the<br/>clinical reader"]
    G3 -->|No| R
    P4 --> F["Choose the best version"]
```

| Version | Teachers | Denials found | False alarms | Invented reasons | Documents read correctly |
| --- | --- | --- | --- | --- | --- |
| 0 | None: only real results, rules and Maria | | | | Not measured |
| 1 | CatBoost | | | | Not measured |
| 2 | + writer and skeptic | | | | Not measured |
| 3 | + document reader | | | | |
| 4 | + clinical reader | | | | |

The table is empty because we have not done it. All the versions must answer the same validation claims, and the final test is used only once.

## The entry exam

| Teacher | Exam | Proposed limit |
| --- | --- | --- |
| CatBoost | Real claims from the newest year | Better than a simple rule |
| Document reader | 50 synthetic pages | 48 with all the facts correct |
| Clinical reader | 30 synthetic notes and 30 public images | 28 correct in each group, and no diagnosis |
| Writer | 50 claims | 48 explanations with proof, and no invented code |
| Skeptic | 50 true reasons and 50 invented ones | It detects at least 45 of the invented ones |

These limits are a starting point. Maria must change them **before** the exams, not after.

## Data that we still need

| For | Proposal | To be decided |
| --- | --- | --- |
| Documents | Orders, approvals and notes with invented patients, printed and scanned by us | Who writes them and how many |
| Claim form | The [CMS-1500 sample](https://www.cms.gov/medicare/cms-forms/cms-forms/downloads/cms1500.pdf), completed with invented data | Its conditions of use |
| X-rays | [Knee X-rays](https://data.mendeley.com/datasets/56rmx5bjcr/1), CC BY 4.0 | It contains only knees. We need other parts of the body, with a clear license |

These sources are **not** on [our list](../2-data/claim-sources.md) yet. Maria and Juan must approve them first. We will never use documents or images from a real patient at work, even without the name.

## Licenses

| Teacher | License | Effect on ClaimShield |
| --- | --- | --- |
| CatBoost, Qwen3-VL-8B, gpt-oss-20b, Granite Guardian | Apache 2.0 | They allow this use |
| MedGemma 2 | [Google's health AI terms](https://developers.google.com/health-ai-developer-foundations/terms) | The terms include models made by distillation. ClaimShield could have to follow them and pass them on |

That is why MedGemma is the **last** phase. We can publish version 3 with a simple license if version 4 is not worth the conditions.

**Models that are not teachers:** Claude, GPT and Gemini, because their terms limit the use of their services or answers to develop other models. Llama, because its license would require the name to begin with "Llama".

*Checked on December 24, 2026. This is a summary, not legal advice.*

## What can go wrong

| Risk | What we would do |
| --- | --- |
| A small student learns one subject and forgets another | Test all the subjects after each phase |
| The student copies the errors of a teacher | Entry exam, skeptic and human review |
| Too much work for two people | Stop at any phase. Each one leaves a usable version |
| Images make the training slow | Do phases 0 to 2 only with text |
| We lose the focus on the claim | Phases 3 and 4 begin only if phase 2 works |

**What this proposal does not promise:** a perfect model. The student can only learn what its teachers, the data and Maria know.

## Compared with simpler options

| Option | You win | You give up |
| --- | --- | --- |
| **A.** No teachers | The least work | Levels of risk, better explanations and documents |
| **B.** CatBoost, the writer and the skeptic | Most of the value for text claims | Documents and images |
| **C.** The five teachers | ClaimShield also reads documents and images | More data, more tests and one license with conditions |

**Juan's recommendation:** aim for C, but build B first.

## Maria's analysis

Complete this part. You can disagree with everything.

| Teacher | Accept, change or reject | My reason |
| --- | --- | --- |
| 1. CatBoost | | |
| 2. Qwen3-VL-8B | | |
| 3. MedGemma 2 | | |
| 4. gpt-oss-20b | | |
| 5. Granite Guardian | | |
| The student: Qwen3.5-4B | | |

Your experience with claims answers questions that no model can answer:

1. Which documents do payers request most often?
2. Do they ask for the X-ray image, or for the written report?
3. How many of the denials that you know depend on a document, and how many on a field of the claim?
4. If you could keep only two teachers, which ones?
5. Which teacher is missing?

```text
My decision:
What I would change:
What I need to understand better:
Date:
```

## Debate it with Claude

> *"Read Juan's proposal of five teachers. First explain it to me with one claim. Then give me the three strongest arguments against it. Do not tell me what to decide."*

---

[All pages](../README.md)
