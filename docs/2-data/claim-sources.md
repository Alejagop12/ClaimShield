# Read the claims and use every source

A model learns denials from cases, and so do you. This page tells you where to read them, what each source teaches and how it takes part in the training.

> **The rule:** ClaimShield is trained with **all the sources on this page**, not only with DenialIQ. Each one teaches something that the others do not have. Some give rows to train with. Others give the rules or the proportions we need to build good examples.

## The sources

| # | Source | What it is | Size | Open it |
| --- | --- | --- | --- | --- |
| 1 | **DenialIQ** | Synthetic claims with denial codes | 120,000 claims | [Kaggle](https://www.kaggle.com/datasets/nudratabbas/denialiq-120k-medical-claims-x12-denial-codes) |
| 2 | **Medicare CERT** | **Real** Medicare claims reviewed by professionals | 732,219 claims, 2011 to 2026 | [CMS](https://data.cms.gov/provider-compliance/fee-for-service-error-rate-improper-payment/medicare-fee-for-service-comprehensive-error-rate-testing) |
| 3 | **California IMR** | **Real** denials reviewed by independent doctors, with the reasons in text | 42,749 cases, 2001 to 2026 | [California open data](https://data.chhs.ca.gov/dataset/independent-medical-review-imr-determinations-trend) |
| 4 | **Marketplace transparency** | **Real** totals of claims and denials for each insurer | 534 million claims in 2025 | [CMS, "Transparency in Coverage"](https://www.cms.gov/marketplace/resources/data/public-use-files) |
| 5 | **Revenue Cycle Management** | Billing records with denial reasons (CARC and RARC). Its author does not explain the origin | 132,758 rows | [Kaggle](https://www.kaggle.com/datasets/yekahaaagayeham/revenue-cycle-management-us-healthcare) |
| 6 | **DE-SynPUF** | Synthetic Medicare claims with diagnosis, procedure and the result of each line | Millions of claims, 2008 to 2010 | [CMS](https://www.cms.gov/data-research/statistics-trends-and-reports/medicare-claims-synthetic-public-use-files/cms-2008-2010-data-entrepreneurs-synthetic-public-use-file-de-synpuf) |
| 7 | **NCCI edits** | Official rules: which procedures cannot be billed together, and how many units are possible | Updated every quarter | [CMS](https://www.cms.gov/medicare/coding-billing/national-correct-coding-initiative-ncci-edits) |
| 8 | **Medicare Coverage Database** | Official rules: when a service is covered and which documents support it | Updated often | [Search](https://www.cms.gov/medicare-coverage-database/search.aspx) · [Download](https://www.cms.gov/medicare-coverage-database/downloads/downloads.aspx) |

To understand the codes, keep the official lists open: [CARC, the reason](https://x12.org/codes/claim-adjustment-reason-codes) and [RARC, the additional remark](https://x12.org/codes/remittance-advice-remark-codes).

We downloaded and examined sources 1 to 5 and a part of source 6 on December 24, 2026. We have not examined the files of sources 7 and 8 yet.

## Start by reading

**Is this your first time?** Begin with [two real cases, explained](two-real-cases.md).

Read before you train. Begin with these two sources, because their cases are real.

### Read a California case

1. Open the [dataset page](https://data.chhs.ca.gov/dataset/independent-medical-review-imr-determinations-trend) and download the CSV file.
2. Open it in a spreadsheet and filter `ReportYear` by the latest year.
3. Read the `Findings` column. The doctor explains the decision there.

Search for these two cases by `ReferenceID`:

| Case | What was requested | What the doctor found | Decision |
| --- | --- | --- | --- |
| `MN26-46983` | MRI of the pelvis | For a suspected hamstring injury, the right study was an MRI of the hip | The denial was **upheld** |
| `MN26-46592` | Zepbound | The record showed a body mass index over 30 | The denial was **overturned** |

**The lesson:** in the first case the service did not match the problem. In the second, one fact in the record supported the request. That is what `key_factors` and `missing_evidence` must learn to express.

### Read a Medicare claim

1. Open the [CERT page](https://data.cms.gov/provider-compliance/fee-for-service-error-rate-improper-payment/medicare-fee-for-service-comprehensive-error-rate-testing) and view or download the latest year.
2. Filter `Review Decision` by `Disagree`. These are the claims with an error.
3. Look at `Error Code` and ask which document or code was wrong.

| `claim_control_number` | Provider type | Procedure | Decision | Error |
| --- | --- | --- | --- | --- |
| 2634052 | HHA (home health agency) | G0300 | Disagree | Medical Necessity |
| 2637071 | Medical Oncology | 96375 | Disagree | Incorrect Coding |
| 2645146 | Clinical Laboratory | 87502 | Disagree | No Documentation |

One claim can have several rows, one for each service.

### Your reading notes

Read 10 cases from each of sources 1, 2, 3 and 5, and write one line for each:

```text
Source and case number:
What was requested or billed:
Why it was denied or had an error:
Could we know it BEFORE sending the claim? How?
What would have prevented it:
```

The fourth question is the most important. ClaimShield can only use what is known before the claim is sent.

## What each source teaches the model

| Source | Its role in the training | What it cannot teach |
| --- | --- | --- |
| 1. DenialIQ | The process, the codes and the format | Real behavior: [almost everything depends on one column](practice-dataset.md#what-we-found-when-we-checked-it) |
| 2. CERT | Which services and providers have more documentation and coding errors | Diagnosis, payer, amount or authorization: it does not include them |
| 3. California IMR | How a clinical reason is explained and which evidence matters | Which claims get paid: every case was already denied |
| 4. Marketplace transparency | How many examples of each reason to include, and which denial rate is normal | Individual claims: it only has totals |
| 5. Revenue Cycle | Denial reasons as they appear in billing records | We cannot confirm where it comes from |
| 6. DE-SynPUF | The structure of a Medicare claim and the variety of diagnoses and procedures | Current codes: it uses ICD-9, which was replaced by ICD-10 in 2015 |
| 7. NCCI edits | Exact examples of incompatible codes and impossible quantities | Private payers' own rules |
| 8. Coverage Database | Examples of coverage and of the documents required | Private payers' own rules |

## What real denials look like

Source 4 changes how we must design the examples. In 2025, 136 insurers received 534 million in-network claims and denied 83.9 million: **15.7%**.

| Reason reported by the plans | Part of the denials |
| --- | --- |
| Other reasons | 35.1% |
| Administrative reasons | 18.1% |
| Excluded services | 15.4% |
| **Missing referral or prior authorization** | **10.8%** |
| Person not covered | 8.2% |
| Not medically necessary | 6.5% |
| Benefit limit reached | 5.8% |
| Experimental or cosmetic | 0.1% |

We calculated these numbers from the 2027 file, which contains data from 2025. The reasons come from the plans that reported them.

**What it means:** a model that only knows prior authorization would miss most denials. ClaimShield must [cover as many reasons as possible](denial-reasons.md). There is also a gap: DenialIQ has no CO-197, and in source 5 we found only 14 rows for missing authorization. [Your own examples](design-the-examples.md) must cover it.

## From a source to a training example

| Source | Goes in `input` | Goes in `output` | Never in `input` |
| --- | --- | --- | --- |
| 1. DenialIQ | Payer, procedure, diagnosis, authorization | Outcome, code and reason | `outcome`, `denial_reason_code`, `denial_category` |
| 2. CERT | Part, DRG, procedure, provider type, type of bill | Error or no error, and its type | `Review Decision`, `Error Code` |
| 3. California IMR | Diagnosis, treatment, age range, type of review, and the **facts** of the patient's history taken from `Findings` | The decision and the reasons, based on those facts | `Determination`, and the **conclusion** inside `Findings`: 99.8% of the texts since 2020 reveal the decision |
| 5. Revenue Cycle | Payer, place, procedure, modifier, charge | Denied or not, CARC and category | CARC, RARC, denial category, payments |
| 6. DE-SynPUF | Diagnosis, procedure, year | Result of the line | Processing code and paid amounts |
| 7 and 8. Rules | A synthetic claim that follows or breaks one rule | The rule and the correction | The name of the rule |

**What about the `documents` list?** Mark `yes` or `no` only if the source says it before the decision. If it does not, use `unknown`. In CERT, "No Documentation" is the **answer** of the reviewer, so it never goes in `input`.

Source 4 does not create rows. It decides the **mixture**: how many examples of each reason we include.

[See this step by step with two real cases](two-real-cases.md).

## Three words that are not the same

Do not put every source in one column called "denied". Each one answers a different question.

| Source | Its answer | What it really means |
| --- | --- | --- |
| 1 and 5 | Denied | The payer did not pay |
| 2. CERT | Disagree | A reviewer found that the payment decision was not correct |
| 3. California IMR | Upheld or overturned | An independent doctor agreed, or not, with a denial that already existed |

If we mix them, the model learns a confusing average. That is why each row keeps its `source` and each question is a separate task.

## How we train with all of them

```mermaid
flowchart TD
    A["Read cases from every source"] --> B["Prepare each source separately"]
    B --> C["Add the columns<br/>source, task and year"]
    C --> D["Create examples from<br/>the rules: 7 and 8"]
    D --> E["Balance the reasons<br/>with source 4"]
    E --> F["Separate training, validation<br/>and test, by claim and by year"]
    F --> G["Train with one source"]
    G --> H["Add the next source"]
    H --> I{"Did it improve<br/>in validation?"}
    I -->|Yes| J["Keep it and continue"]
    I -->|No| K["Change its role or its quantity,<br/>and write down the reason"]
    J --> H
    K --> H
    H -->|No more sources| L["Final test,<br/>one result for each source"]
```

| Path | How it uses the sources |
| --- | --- |
| **Table model**, such as CatBoost | One model for each question. For example, one for denials and one for documentation errors. The columns are different, so they are not joined in one table |
| **Language model** | One model with several tasks. The instruction says which question it must answer |

**Why we test with the newest years:** the model will be used with future claims. Training with old years and testing with new ones is the closest thing to real use.

**Why we give one result for each source:** a good average can hide a bad result. Synthetic claims are easier, so their score must not hide the score with real ones.

## Do they contain something to learn?

We trained a quick CatBoost with each source. The measure is **AUC**: take one claim with a problem and one without it. How often does the model give the higher risk to the right one? 0.50 is a coin toss and 1.00 is perfect.

| Source | Question | Tested with | AUC |
| --- | --- | --- | --- |
| 3. California IMR | Will the denial be overturned? | 5,991 cases, 2024 to 2026 | 0.72 |
| 5. Revenue Cycle | Will the service be denied? | Patients not used in training | 0.69 |
| 2. CERT | Will the claim have an error? | 75,029 claims, 2025 and 2026 | 0.72 |
| 6. DE-SynPUF | Will the line not be allowed? | Patients not used in training, one part of the file | 0.55 |

In CERT, 18.8% of the claims had an error. Among the 10% with the highest risk, 45.8% did: more than twice as many. That is useful for deciding what to review first, and it is far from perfect.

These are first measurements with one run each, not the results of ClaimShield. They say two things: **real claims contain something to learn, and they are much harder than DenialIQ.** DE-SynPUF has almost no signal, so its role is to teach structure and variety, not results.

### Recent data teaches more

We trained the same model with claims from different years and always tested it with 2026:

| Trained with | AUC in 2026 |
| --- | --- |
| 2012 to 2014 | 0.57 |
| 2016 to 2018 | 0.60 |
| 2020 to 2022 | 0.66 |
| **2023 to 2025** | **0.72** |

Rules, codes and habits change. **More data is not always better: recent data matters more**, and the model must be trained again when new files are published.

## Before you use the data

- **Sources 2, 3 and 4 are public government data.** They do not include names. Never try to discover who a person is.
- **California IMR has no license on its page.** Check its terms before you publish its texts or a dataset made from them.
- **Source 5 needs one step first:** [ask where it comes from](#why-we-must-ask-about-source-5). Always delete `Patient Number` before training.
- **Sources 7 and 8 include CPT codes**, which belong to the American Medical Association. Read and accept the terms on the download page.
- **Do not publish the downloaded files in this repository.** Keep them in a folder called `data`, which Git ignores here. Write down the link, the date and the steps to prepare them.
- **Claims from your work are different.** They are private and must never be used here, even without the name.

### Why we must ask about source 5

The Revenue Cycle page on Kaggle has no description. We do not know if the claims are real, changed or invented. The hospital names look fictitious and the amounts have many decimals, as if somebody had changed them. Those are signs, not proof.

| If the data is | The risk |
| --- | --- |
| Real, without permission or protection | We could expose people and use private medical data |
| Invented | The model could learn patterns that do not exist |

The MIT license does not solve this. It says that the person who uploaded the file allows its use. It does not prove that they had the right to share it.

| Until we have an answer | |
| --- | --- |
| **Yes** | Read it, learn the denial reasons, and experiment in a private notebook |
| **No** | Publish its rows, or publish a model trained with it |

You can send this in the **Discussion** tab of the dataset:

> *Hello. I would like to use this dataset in an open study project. Is the data real or synthetic? If it is real, how were the patients' identities protected, and do you have permission to share it? Thank you.*

- **If the answer is clear and safe,** write it down with the date and use the data in the final training.
- **If there is no answer,** keep it out of the published model and write down the reason. The other sources and your own examples must cover those reasons.

## Reviewed and left out

These Kaggle datasets looked useful, but their results are random or follow an artificial pattern.

| Dataset | What we found |
| --- | --- |
| [Healthcare claim Denials](https://www.kaggle.com/datasets/alibake/healthcare-claim-denials), 8,000 rows | AUC 0.51: the denial has no relation with the code, the payer or the specialty |
| [Enhanced Health Insurance Claims](https://www.kaggle.com/datasets/leandrenash/enhanced-health-insurance-claims-dataset), 4,500 rows | AUC 0.50, and the diagnosis codes are invented |
| [Synthetic Prior Authorization](https://www.kaggle.com/datasets/richardoneil67/synthetic-prior-authorization-dataset), 250,000 rows | Medicare is denied 70% of the time and the others 23%. The service makes no difference |

Training with random answers teaches the model to guess.

## Debate it with Claude

> *"Show me five real cases from CERT and five from California. For each one, ask me if ClaimShield could have detected the problem before the claim was sent, and challenge my answer."*

---

← [The output report](../1-model/output-report.md) · [All pages](../README.md) · [Two real cases](two-real-cases.md) →
