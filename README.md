<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/claimshield-logo-dark.png">
  <img alt="ClaimShield, medical claims AI" src="docs/assets/claimshield-logo-light.png" width="380">
</picture>

<h1>Why might this claim be denied?</h1>

ClaimShield is an open project to help U.S. medical billing teams find denial risks<br>
and fix them **before** sending a claim, on their own computer.

[![Stage](https://img.shields.io/badge/stage-model%20selection-0D766F)](docs/1-model/choose-the-model.md)
[![Data](https://img.shields.io/badge/data-8%20sources-285F95)](docs/2-data/claim-sources.md)
[![License](https://img.shields.io/badge/license-Apache--2.0-475569)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/Alejagop12/ClaimShield?logo=github)](https://github.com/Alejagop12/ClaimShield)

**[Example](#a-simple-example)** · **[What makes it different](#what-will-make-it-different)** · **[How we will test it](#how-we-will-test-it)** · **[Roadmap](#roadmap)** · **[Learn step by step](docs/README.md)** · **[Support it](#support-the-project)**

</div>

![Synthetic example for claim CLM-000123. Prior authorization is required but missing. The report suggests requesting it, shows 23,649.77 dollars at risk and asks for a human review.](docs/assets/claim-review.png)

> **Research stage.** We are comparing [20 model options](docs/1-model/choose-the-model.md). There is no model or app to download yet. The scores on this page show the format of the report. They are not measurements.

## What will make it different

| Our promise | The proof we will publish |
| --- | --- |
| **Tested with real claims** | Results with public claims from the newest years, separate for each source |
| **Many denial reasons, not only one** | A [table of the reasons](docs/2-data/denial-reasons.md) it detects and the ones it does not |
| **Explains and proves** | Each reason points to a field or a sentence in the claim |
| **Says when it does not know** | It lists what was not checked and asks a person to review unclear cases |
| **The claim stays with you** | The app works with the internet disconnected |

These are goals, and each one stays open until its proof is public. [See the complete idea and ten improvements](docs/stand-out.md)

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
  "documents": {
    "prior_auth_approval": "no",
    "clinical_notes": "no",
    "physician_order": "unknown"
  },
  "claim_amount_usd": 23649.77
}
```

**Where it comes from:** [DenialIQ: 120K Medical Claims](https://www.kaggle.com/datasets/nudratabbas/denialiq-120k-medical-claims-x12-denial-codes) on Kaggle, a public dataset of synthetic claims ([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)). We selected some of its columns and made two changes: a short identifier replaces `5cb084ef-93e6-4fb8-83b9-9db92446bd87`, and the `documents` list, which we wrote for this example, replaces the number `documentation_completeness: 0.25`. No real patient is involved.

**What about the medical documents?** The model does not receive them in the first version. A person marks each one as `yes`, `no` or `unknown`, and ClaimShield tells you which one to get or confirm. [See exactly what goes in](docs/1-model/what-the-model-receives.md), or follow [two real cases](docs/2-data/two-real-cases.md).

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

The report lists the documents marked `no`, to get them, and the ones marked `unknown`, to confirm them. An explanation with the source `llm_extractor` needs a text, so it appears only when the person adds [a short note](docs/1-model/what-the-model-receives.md#three-things-can-go-in).

The dataset records this claim with code CO-16. It does not use CO-197, the specific code for missing authorization, so we will teach it with [our own examples](docs/2-data/design-the-examples.md).

### What each field means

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

The model does not do everything. Rules check exact facts, and the model estimates what a rule cannot decide.

```mermaid
flowchart TD
    A["Check the claim fields"] -->|Incomplete| B["Ask for the missing fields"]
    A -->|Complete| C["ClaimShield model<br/>Estimates the risk, codes and reasons"]
    A -->|Complete| D["Rules<br/>Check codes, dates and limits"]
    C --> E{"Uncertain, or do the<br/>model and rules disagree?"}
    D --> E
    E -->|Yes| F["Ask a person to review"]
    E -->|No| G["Prepare the report"]
    F --> H["Summary and JSON"]
    G --> H
```

There are two ways to build the model, and they can work together:

| Path | It is good at | Where it runs |
| --- | --- | --- |
| **Table model**, such as CatBoost | The percentage, the code and the impact of each column | Inside the app |
| **Language model**, such as Qwen or Granite, with [fine-tuning](docs/3-training/how-training-works.md) | Reading notes and writing reasons | [Ollama, LM Studio](docs/4-run-locally/lm-studio-and-ollama.md) and the app |

**Maria is choosing** from [20 options](docs/1-model/choose-the-model.md). The model is called ClaimShield, and its base will always be named here.

The [Windows and Mac app](docs/5-app/what-the-app-does.md) will open a claim, show what to fix next to its JSON, and save the report. **The first version has no username or password.**

## Where it learns from

ClaimShield is trained with **all** these sources, each one in its own role. DenialIQ alone is only for practice.

| Source | Type | What it adds |
| --- | --- | --- |
| [DenialIQ](https://www.kaggle.com/datasets/nudratabbas/denialiq-120k-medical-claims-x12-denial-codes) | Synthetic claims | Codes and format |
| [Medicare CERT](https://data.cms.gov/provider-compliance/fee-for-service-error-rate-improper-payment/medicare-fee-for-service-comprehensive-error-rate-testing) | **Real** reviewed claims | Documentation and coding errors |
| [California IMR](https://data.chhs.ca.gov/dataset/independent-medical-review-imr-determinations-trend) | **Real** denials with text | Clinical reasons and evidence |
| [Marketplace transparency](https://www.cms.gov/marketplace/resources/data/public-use-files) | **Real** totals | How frequent each reason is |
| [Revenue Cycle Management](https://www.kaggle.com/datasets/yekahaaagayeham/revenue-cycle-management-us-healthcare) | Billing records, origin to be confirmed | Denial reasons in billing |
| [DE-SynPUF](https://www.cms.gov/data-research/statistics-trends-and-reports/medicare-claims-synthetic-public-use-files/cms-2008-2010-data-entrepreneurs-synthetic-public-use-file-de-synpuf) | Synthetic Medicare claims | Structure and variety |
| [NCCI edits](https://www.cms.gov/medicare/coding-billing/national-correct-coding-initiative-ncci-edits) and [Coverage Database](https://www.cms.gov/medicare-coverage-database/search.aspx) | Official rules | Exact examples of what is allowed |

One condition is open: the Revenue Cycle data will be part of a published model only if [its origin is confirmed](docs/2-data/claim-sources.md#why-we-must-ask-about-source-5).

**[Read the cases and see how each source is used](docs/2-data/claim-sources.md)**

## How we will test it

**Can ClaimShield find more problems than a simple rule, without too many false alarms?**

| Question | How we will check it |
| --- | --- |
| Does the model add value? | Compare it with simple rules and with other open models |
| Does it work with real claims? | Test it with public claims from years that it never saw |
| Which mistakes matter? | Count the missed denials and the false alarms for each reason |
| Can a team use the report? | Check the action, the code, the evidence and the JSON |
| Is the percentage true? | Show it only after comparing it with real results |

Our [review of the practice data](docs/2-data/practice-dataset.md#what-we-found-when-we-checked-it) shows why this matters: one column almost decides the result, so a high score there would say little about real claims. [Read the test plan](docs/3-training/test-the-model.md)

## Roadmap

| Work | Status |
| --- | --- |
| [Denial risk model · #1](https://github.com/Alejagop12/ClaimShield/issues/1) | **Now.** Read the sources, choose the model, train and test |
| [Windows and Mac app · #15](https://github.com/Alejagop12/ClaimShield/issues/15) | **Planned.** After the model passes its test |
| [Scientific paper · #26](https://github.com/Alejagop12/ClaimShield/issues/26) | **Planned.** Methods and results that others can repeat |
| [Appeal letter · #35](https://github.com/Alejagop12/ClaimShield/issues/35) | **Later.** Drafts that an expert can verify |

This is also a study repository. Each story explains **what** is done, **why**, and what can be learned from it.

[Project plan](docs/project-plan.md) · [Learn step by step](docs/README.md) · [Glossary](docs/glossary.md) · [Common problems](docs/troubleshooting.md)

## Support the project

| If you are | You can help by |
| --- | --- |
| A billing or coding specialist | [Telling us a denial reason](https://github.com/Alejagop12/ClaimShield/issues/new) that ClaimShield should know, with a fictional claim |
| A researcher | Suggesting a public source or questioning our method |
| A clinic or a developer | Telling us what the report needs to be useful in your work |
| Interested in the idea | Adding a star and sharing it |

## Privacy and limits

- **Use only synthetic claims or the [public sources on our list](docs/2-data/claim-sources.md).** Private claims never go in this repository, its issues, Kaggle, Colab or Hugging Face, even with the names removed.
- The app is designed to process the claim on your computer, without sending it to a cloud service.
- ClaimShield helps a person decide what to check. It does not replace a certified coder, the payer's rules or medical judgment, and it does not guarantee payment.

## Authors

<div align="center">

| Maria Alejandra Gómez Piedrahita | Juan Manuel Castillo Pinto |
| :---: | :---: |
| [![GitHub](https://img.shields.io/badge/GitHub-Alejagop12-111827?logo=github)](https://github.com/Alejagop12) | [![GitHub](https://img.shields.io/badge/GitHub-jmmana-111827?logo=github)](https://github.com/jmmana) |
| [![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2)](https://www.linkedin.com/in/maria-alejandra-g%C3%B3mez-piedrahita-7bb4211a/) | [![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2)](https://www.linkedin.com/in/jmmana/) |

</div>

Maria and Juan are the only authors and contributors. Questions and ideas are welcome in [Issues](https://github.com/Alejagop12/ClaimShield/issues). Use only fictional claims.

## License

[Apache 2.0](LICENSE). Copyright 2026 Maria Alejandra Gómez Piedrahita and Juan Manuel Castillo Pinto.

Any base model, the datasets and the [X12 denial codes](https://x12.org/codes/claim-adjustment-reason-codes) keep their own licenses and terms.
