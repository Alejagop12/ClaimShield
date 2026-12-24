# Practice dataset

For the first training, use public synthetic claims. The goal is to learn the process, not to get a good model. ClaimShield itself is trained with [all the claim sources](claim-sources.md).

We will use [DenialIQ](https://www.kaggle.com/datasets/nudratabbas/denialiq-120k-medical-claims-x12-denial-codes), a dataset on Kaggle with 120,000 synthetic claims. You need a [Kaggle account](../3-training/accounts.md) to download it.

## What is inside

| File | Content | Do we use it? |
| --- | --- | --- |
| `claims_main.csv` | The claims and their outcomes | Yes |
| `train_test_split.csv` | The group of each claim: `train`, `val` or `test` | Yes |
| `denial_labels.csv` | Denial descriptions and recovery actions | Optional |
| `payer_rules (1).csv` | Authorization and time limits by payer | Later, to practice rules |
| `llm_finetune (1).jsonl` | Examples for training a language model | **No.** See the warning below |
| `data_dictionary.csv` | The meaning of each column | Read it first |

## What we found when we checked it

We examined the files on December 24, 2026. Always do this before training with somebody else's data.

| Finding | Evidence | Consequence |
| --- | --- | --- |
| **It has no CO-197** | 0 of 33,664 denied claims. Missing authorization uses CO-16, PR-204 and N-130 | It cannot teach our main example |
| **The outcome follows an almost fixed rule** | Among paid and denied claims, all with a documentation score below 0.70 were denied. None at 0.80 or above was denied | A model can look excellent by learning one number |
| **Diagnoses and procedures do not match** | Of 2,215 knee replacement claims, only 111 have knee arthritis as the main diagnosis. The most common one is type 2 diabetes, with 141 | It cannot teach medical necessity |
| **The file prepared for language models mixes the groups** | 10,151 of its 67,328 claims are in the test group | Training with it and then using that test would be cheating without knowing it |

Its license is CC BY-SA 4.0. You must credit the author. If you publish a modified version of the data, you must use the same license.

> **The lesson:** a dataset can be large, popular and clean, and still not be right for your problem.

## Build your three files

```mermaid
flowchart TD
    A["Download the two CSV files"] --> B["Join them by claim_id"]
    B --> C["Keep paid and denied claims"]
    C --> D["Choose a balanced sample"]
    D --> E["Create instruction, input and output"]
    E --> F["Check the rows"]
    F --> G["Export train, validation and test"]
```

1. **Download** `claims_main.csv` and `train_test_split.csv` from Kaggle.
2. **Join them.** In a spreadsheet, use a lookup by `claim_id` to add the `split` column to each claim.
3. **Filter.** In `outcome`, keep only `paid` and `denied`. Partial and pending claims add confusion to a first exercise.
4. **Choose a sample** with half paid and half denied in each group:

| Group | Rows |
| --- | --- |
| `train` | 1,000 |
| `val` | 200 |
| `test` | 200 |

5. **Create `instruction`** with the same sentence in every row: `Review this medical claim before submission. Will the payer deny it? Answer only with JSON.`
6. **Create `input`** by joining these columns with their names: `payer_type`, `provider_specialty`, `cpt_code`, `modifier`, `primary_icd10_dx`, `prior_auth_required`, `prior_auth_obtained`, `documentation_completeness` and `claim_amount_usd`. The number `documentation_completeness` is only for this practice. ClaimShield uses [a list of documents](../1-model/what-the-model-receives.md#the-list-of-documents) instead. Do not turn the number into `yes` or `no` answers: 0.25 does not say which document is missing, so we would be inventing it.
7. **Create `output`** as JSON:

| Field in `output` | Paid claim | Denied claim |
| --- | --- | --- |
| `expected_outcome` | `paid` | `denied` |
| `probable_codes` | Empty list | The value in `denial_reason_code` |
| `key_factors` | Empty list | The value in `denial_category` |
| `missing_evidence` | Empty list | Empty list. The dataset does not provide it |
| `recommended_action` | `submit_as_is` | `request_prior_auth` for `auth_missing`, `escalate_to_coding` for `coding_error`, and `correct_fields` for the others |

The last row is a simplification for practice. Your own examples must have the correct action for each case.

8. **Check** that `outcome`, `denial_reason_code` and `denial_category` do not appear in `input`.
9. **Export** three files: `train.csv`, `validation.csv` and `test.csv`.

If joining the columns in a spreadsheet is difficult, ask Claude to prepare the files and explain each step.

## An experiment worth doing

Train once with `documentation_completeness` and once without it. When we did it with CatBoost, the denials found fell from 100% to 25.5%. One column can make a model look much smarter than it is. [See the measurements](../1-model/choose-the-model.md#we-measured-nine-table-models)

## After practice

Continue with [your own examples](design-the-examples.md), starting with CO-197, and add [the other sources](claim-sources.md) one at a time. That is the work that will make ClaimShield useful.

---

← [Design the examples](design-the-examples.md) · [All pages](../README.md) · [How training works](../3-training/how-training-works.md) →
