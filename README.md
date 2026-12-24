<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/claimshield-logo-dark.png">
  <img alt="ClaimShield, medical claims AI" src="docs/assets/claimshield-logo-light.png" width="460">
</picture>

<h1>ClaimShield</h1>

### Find out why a medical claim may be denied before you send it.

ClaimShield is an AI model for US medical claims, designed to run on your own computer. You give it a claim and it returns a JSON report: the denial risk, the likely codes and what to fix first.

[![Status](https://img.shields.io/badge/status-stage%201%3A%20training%20the%20model-0F9488)](#roadmap)
[![Model](https://img.shields.io/badge/model-being%20chosen-7C3AED)](docs/1-model/choose-the-model.md)
[![License](https://img.shields.io/badge/license-Apache--2.0-2563EB)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/Alejagop12/ClaimShield?logo=github)](https://github.com/Alejagop12/ClaimShield)

[Example](#a-simple-example) · [Report fields](#what-each-field-means) · [How it works](#how-it-works) · [The model](#the-model) · [App](#the-windows-and-mac-app) · [Roadmap](#roadmap) · **[Learn step by step](docs/README.md)** · **[Project plan](docs/project-plan.md)**

</div>

---

> **There is nothing to download yet.** We are in stage 1: choosing the model and training the first version. The results on this page are examples of the format, not measurements.

## A simple example

```mermaid
flowchart LR
    A["1. A claim<br/>goes in"] --> B["2. We ask<br/>ClaimShield"] --> C["3. A JSON report<br/>comes out"]
```

### 1. What goes in

A claim for a knee replacement. The payer requires prior authorization, and nobody obtained it.

```json
{
  "claim_id": "CLM-000123",
  "payer_type": "Commercial_HMO",
  "provider_specialty": "Orthopedic_Surgery",
  "place_of_service": "Outpatient_Hospital",
  "cpt_code": "27447",
  "modifier": null,
  "primary_icd10_dx": "M17.11",
  "primary_icd10_desc": "Primary_osteoarthritis_right_knee",
  "prior_auth_required": true,
  "prior_auth_obtained": false,
  "prior_auth_number": null,
  "documentation_completeness": 0.25,
  "claim_amount_usd": 23649.77
}
```

**Where it comes from:** [DenialIQ: 120K Medical Claims](https://www.kaggle.com/datasets/nudratabbas/denialiq-120k-medical-claims-x12-denial-codes) on Kaggle, a public dataset of synthetic claims (CC BY-SA 4.0). We selected some of its columns and replaced the long identifier `5cb084ef-93e6-4fb8-83b9-9db92446bd87` with a short one. No real patient is involved.

### 2. How we ask

```text
Review this medical claim before submission. Will the payer deny it? Answer only with JSON.
```

### 3. What comes out

```json
{
  "claim_id": "CLM-000123",
  "denial_probability": 82.4,
  "risk_level": "high",
  "probable_codes": [
    {"code": "CO-197", "description": "Prior authorization is missing", "probability": 0.64},
    {"code": "CO-16", "description": "Missing or incorrect information", "probability": 0.21}
  ],
  "requires_appeal_letter": "yes",
  "key_factors": ["no prior authorization"],
  "model_version": "1.0",

  "amount_at_risk": 23649.77,
  "currency": "USD",
  "recommended_action": "request_prior_auth",
  "fields_to_correct": [
    {
      "field": "prior_auth_number",
      "current_value": null,
      "rule_violated": "This payer requires prior authorization for this procedure"
    }
  ],
  "missing_evidence": ["prior authorization approval", "clinical notes", "physician order"],
  "model_confidence": 0.71,
  "uncertainty": 0.29,
  "appeal_window_days": 180,
  "appeal_deadline": null,
  "payer_id": "PAYER-EXAMPLE",
  "rule_segment": "commercial_hmo_outpatient",
  "top_explanations": [
    {"feature": "prior_auth_number is empty", "impact": 0.31, "source": "ml"},
    {"feature": "payer requires prior authorization", "impact": null, "source": "deterministic_rule"},
    {"feature": "notes do not mention an approval", "impact": null, "source": "llm_extractor"}
  ],
  "requires_human": true,
  "review_status": "pending",
  "input_hash": "sha256:EXAMPLE",
  "evaluated_at": "2026-12-24T15:30:00Z"
}
```

In plain words: *this claim will probably be denied because the authorization is missing. There are $23,649.77 at risk. Request the authorization before sending it.*

In the dataset, this claim was denied with code CO-16. The dataset does not use CO-197, the specific code for missing authorization, so we will teach it with [our own examples](docs/2-data/design-the-examples.md).

## What each field means

| Field | Type | Why it matters |
| --- | --- | --- |
| `denial_probability` | number, 0 to 100 | Chance that the payer denies the claim |
| `risk_level` | `low`, `medium`, `high` | Orders the work quickly |
| `probable_codes` | array of objects | Most likely denial codes, each with a probability from 0 to 1 |
| `requires_appeal_letter` | `"yes"` or `"no"` | Whether a letter would be needed if the claim is denied |
| `key_factors` | array of strings | The main reasons in plain words |
| `amount_at_risk`, `currency` | number, string | 82.4% on a $40 claim does not have the same priority as on an $18,000 claim |
| `recommended_action` | enum | `request_prior_auth`, `correct_fields`, `submit_as_is` or `escalate_to_coding` |
| `fields_to_correct` | array of objects | The exact field, such as `prior_auth_number`, `npi_rendering` or `modifier_25`, with its current value and the rule violated |
| `missing_evidence` | array of strings | Documents needed for the authorization or the appeal |
| `model_confidence`, `uncertainty` | number, 0 to 1 | Separates a solid 82% from one based on incomplete data or an unknown payer |
| `appeal_window_days`, `appeal_deadline` | integer, date | Avoids losing an appeal because the time ran out. There is no deadline until there is a denial |
| `payer_id`, `rule_segment` | string | CO-197 and CO-16 patterns change by payer, contract and plan |
| `top_explanations` | array of objects | The signal, its impact and its source: `ml`, `deterministic_rule` or `llm_extractor` |
| `requires_human`, `review_status` | boolean, string | Sends unclear medical or coding cases to a person |
| `input_hash`, `evaluated_at` | string, ISO 8601 date | Audit, and detection of a claim evaluated again after a correction |

[Complete reference, allowed values and limits of each field](docs/1-model/output-report.md)

## How it works

The model does not do everything. Each part of the report comes from the component that can do it well.

```mermaid
flowchart TD
    A["Claim"] --> B{"Is the minimum<br/>data present?"}
    B -->|No| C["Show the missing fields"]
    B -->|Yes| D["ClaimShield model<br/>Finds patterns: result, codes,<br/>reasons and action"]
    B -->|Yes| E["Payer rules<br/>Check facts: required fields<br/>and time limits"]
    D --> F["Join both answers"]
    E --> F
    F --> G["Add the percentage, amount,<br/>date, hash and version"]
    G --> H{"Is it unclear, or do the<br/>model and rules disagree?"}
    H -->|Yes| I["Mark it for human review"]
    H -->|No| J["Ready to use"]
    I --> K["JSON report"]
    J --> K
```

## The model

The model is called **ClaimShield**. There are two ways to build it, and they can work together:

| Path | How it learns | It is good at | Ollama and LM Studio |
| --- | --- | --- | --- |
| **Table model**, such as CatBoost | Asks questions about the columns, such as "was the authorization obtained?" Each tree corrects mistakes of the previous ones | The percentage, the code and the impact of each column | No. It runs inside the app |
| **Language model**, such as Qwen or Granite | Starts from an open **base model** and learns our task with [fine-tuning](docs/3-training/how-training-works.md) | Reading notes and writing reasons | Yes |
| **Both** | Each one learns its part | Completing the whole report | The language part |

> **Being chosen.** Maria is comparing [20 options](docs/1-model/choose-the-model.md), 10 from each family, by license, size, ease of training and behavior with claims. The model and its base will always be named here.

```mermaid
flowchart TD
    A["Choose the model<br/>from 20 options"] --> B["Prepare claims from<br/>all the sources"]
    B --> C["Train<br/>Computer, Colab or Kaggle"]
    C --> D["Test with claims<br/>it has never seen"]
    D --> E{"Is it better than<br/>a simple rule?"}
    E -->|No| B
    E -->|Yes| F["Publish on Hugging Face"]
    F --> G["Table model:<br/>ClaimShield app"]
    F --> H["Language model: Ollama,<br/>LM Studio and the app"]
```

### Where it learns from

ClaimShield is trained with **all** these sources. Each one teaches something different.

| Source | Type | What it adds |
| --- | --- | --- |
| [DenialIQ](https://www.kaggle.com/datasets/nudratabbas/denialiq-120k-medical-claims-x12-denial-codes) | Synthetic claims | Codes and format |
| [Medicare CERT](https://data.cms.gov/provider-compliance/fee-for-service-error-rate-improper-payment/medicare-fee-for-service-comprehensive-error-rate-testing) | **Real** reviewed claims | Documentation and coding errors |
| [California IMR](https://data.chhs.ca.gov/dataset/independent-medical-review-imr-determinations-trend) | **Real** denials with text | Clinical reasons and evidence |
| [Marketplace transparency](https://www.cms.gov/marketplace/resources/data/public-use-files) | **Real** totals | How frequent each reason is |
| [Revenue Cycle Management](https://www.kaggle.com/datasets/yekahaaagayeham/revenue-cycle-management-us-healthcare) | Billing records, origin to be confirmed | Denial reasons in billing |
| [DE-SynPUF](https://www.cms.gov/data-research/statistics-trends-and-reports/medicare-claims-synthetic-public-use-files/cms-2008-2010-data-entrepreneurs-synthetic-public-use-file-de-synpuf) | Synthetic Medicare claims | Structure and variety |
| [NCCI edits](https://www.cms.gov/medicare/coding-billing/national-correct-coding-initiative-ncci-edits) and [Coverage Database](https://www.cms.gov/medicare-coverage-database/search.aspx) | Official rules | Exact examples of what is allowed |

**[Read the cases and see how each source is used](docs/2-data/claim-sources.md)**

### Where you will be able to use it

Ollama and LM Studio need the language model path.

| Option | For | What it gives |
| --- | --- | --- |
| **ClaimShield app**, Windows and Mac | Billing teams | The complete report |
| **Ollama** | Automations and developers | The model's short answer, from a terminal or an API |
| **LM Studio** | Trying the model in a chat window | The model's short answer |

The short answer contains the result, codes, reasons, evidence and action. The app adds the rest. [See how to use both programs](docs/4-run-locally/lm-studio-and-ollama.md).

## The Windows and Mac app

You paste a claim or open a file, and the result appears next to its JSON. **The first version has no username or password.**

```text
┌────────────────────────────┬─────────────────────────────────┐
│  HIGH RISK                 │  JSON                  [ Copy ] │
│  82.4%                     │  {                              │
│  $23,649.77 at risk        │    "claim_id": "CLM-000123",    │
│                            │    "denial_probability": 82.4,  │
│  DO THIS FIRST             │    "risk_level": "high",        │
│  Request prior             │    "probable_codes": [          │
│  authorization             │      ...                        │
│                            │    ],                           │
│  CO-197  ████████░░░  64%  │    ...                          │
│  CO-16   ███░░░░░░░░  21%  │  }                              │
│                            │                                 │
│  ⚠ A person should review  │                   [ Save JSON ] │
└────────────────────────────┴─────────────────────────────────┘
```

[All the screens and messages](docs/5-app/what-the-app-does.md) · [How it will be built](docs/5-app/how-the-app-is-built.md)

## Learn step by step

This repository also teaches how to do it, from the first idea to the app. No programming experience is needed to begin.

| Part | What it explains |
| --- | --- |
| **[1. Model](docs/1-model/what-is-a-model.md)** | What weights are, [how to choose the model](docs/1-model/choose-the-model.md) and [what the report contains](docs/1-model/output-report.md) |
| **[2. Data](docs/2-data/design-the-examples.md)** | How to design examples and use the [practice dataset](docs/2-data/practice-dataset.md) |
| **[3. Training](docs/3-training/how-training-works.md)** | Fine-tuning, [tree models](docs/3-training/train-a-tree-model.md), [Colab](docs/3-training/train-with-colab.md), [Kaggle](docs/3-training/train-with-kaggle.md), [charts](docs/3-training/read-the-charts.md) and [tests](docs/3-training/test-the-model.md) |
| **[4. Local use](docs/4-run-locally/lm-studio-and-ollama.md)** | LM Studio, Ollama and [publishing](docs/4-run-locally/publish-the-model.md) |
| **[5. App](docs/5-app/what-the-app-does.md)** | Screens, messages and [construction](docs/5-app/how-the-app-is-built.md) |
| **[6. Appeal letter](docs/6-appeal-letter/notes.md)** | Notes about a future model |
| **[7. Scientific paper](docs/7-paper/plan-the-paper.md)** | How to turn the trainings into evidence |

[Complete map](docs/README.md) · [Glossary](docs/glossary.md) · [Common problems](docs/troubleshooting.md)

## Roadmap

```mermaid
flowchart TD
    A["Epic 1: Denial risk model<br/>NOW"] --> B["Epic 2: Windows and Mac app"]
    A --> C["Epic 3: Scientific paper"]
    B --> D["Epic 4: Appeal letter model"]
```

The work is divided into epics and small stories. Each story explains **what** is done, **why**, and what can be learned from it. [See the complete plan](docs/project-plan.md).

| Epic | It is finished when |
| --- | --- |
| **1. Denial risk model** | It passes our test and works in Ollama and LM Studio |
| **2. App** | A person from billing can check a claim without help |
| **3. Scientific paper** | The results can be repeated by others and the paper is submitted |
| **4. Appeal letter** | An expert can approve a draft in which every fact has evidence |

## Privacy and limits

- **Use only synthetic claims or the [public sources on our list](docs/2-data/claim-sources.md).** Private claims never go in this repository, its issues, Kaggle, Colab or Hugging Face.
- The app is designed to process the claim on your computer, without sending it to a cloud service.
- ClaimShield helps a person decide what to check. It does not replace a certified coder, the payer's rules or medical judgment, and it does not guarantee payment.

## Authors

<div align="center">

| Maria Alejandra Gómez Piedrahita | Juan Manuel Castillo Pinto |
| :---: | :---: |
| [![GitHub](https://img.shields.io/badge/GitHub-Alejagop12-111827?logo=github)](https://github.com/Alejagop12) | [![GitHub](https://img.shields.io/badge/GitHub-jmmana-111827?logo=github)](https://github.com/jmmana) |
| [![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2)](https://www.linkedin.com/in/maria-alejandra-g%C3%B3mez-piedrahita-7bb4211a/) | [![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2)](https://www.linkedin.com/in/jmmana/) |

</div>

They are the only authors and contributors. Questions and ideas are welcome in [Issues](https://github.com/Alejagop12/ClaimShield/issues). Use only fictional claims.

## License

[Apache 2.0](LICENSE). Copyright 2026 Maria Alejandra Gómez Piedrahita and Juan Manuel Castillo Pinto.

Any base model, the datasets and the [X12 denial codes](https://x12.org/codes/claim-adjustment-reason-codes) keep their own licenses and terms.
