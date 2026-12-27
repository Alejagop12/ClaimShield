# Train a tree model

A tree model learns from a **table**. It does not need a GPU, and a training can take seconds or minutes. We will use CatBoost as the example, but the process is the same for the [other table models](../1-model/choose-the-model.md#family-1-table-models).

```mermaid
flowchart TD
    A["Prepare the table"] --> B["Choose the output to predict"]
    B --> C["Remove the columns<br/>that reveal the answer"]
    C --> D["Train"]
    D --> E["Test with new claims"]
    E --> F["See which columns decided"]
    F --> G{"Does it make sense<br/>to a billing expert?"}
    G -->|No| A
    G -->|Yes| H["Calibrate and save the model"]
```

## How it learns

1. The first tree asks a few questions and makes a prediction. It makes many mistakes.
2. The second tree studies those mistakes and corrects a part of them.
3. The third corrects what is left, and so on.
4. The final answer adds the contributions of all the trees.

**An example with one claim** *(invented numbers)*:

| Tree | Question that mattered | Risk after the tree |
| --- | --- | --- |
| Start | The average of all claims | 35% |
| 1 | Was the required authorization obtained? No | 60% |
| 2 | Is the payer an HMO? Yes | 71% |
| 3 | Is the amount above 20,000? Yes | 78% |
| ... | More small corrections | 82.4% |

## Three outputs, three models

| Model | Column to predict | What it returns | Field in the report |
| --- | --- | --- | --- |
| A. Denial | `outcome`, only paid or denied | A probability | `denial_probability` |
| B. Code | `denial_reason_code`, only denied claims | One probability for each code | `probable_codes` |
| C. Appeal | `appealable` | Yes or no | `requires_appeal_letter` |

**Why does model B learn only from denied claims?** Paid claims have no denial code. Model A answers "if", and model B answers "why".

**Is model C necessary?** In the practice dataset, no. Duplicates and late claims are never appealable, and all the other categories always are. If a rule gives the exact answer, use the rule.

## Prepare the table

Here you do not need the columns `instruction`, `input` and `output`. Each claim is a normal row.

| Type of column | Examples | What to do |
| --- | --- | --- |
| Categories | Payer, procedure, modifier, diagnosis | Tell CatBoost that they are categories. [It accepts them directly](https://catboost.ai/docs/en/features/categorical-features) |
| Numbers | Amount, number of diagnoses | Use them as numbers |
| Yes or no | Authorization required, authorization obtained | Use them as categories |
| Answers | Outcome, denial code, denial category | **Never use them as input** |
| Identifiers | `claim_id` | Remove them. They teach nothing |

**Keep the year of each claim.** Use it to separate training and test: [recent data teaches more](how-training-works.md#train-with-recent-data).

**Keep the payer when the source includes it.** It is how the model can learn that two payers treat the same claim differently.

**A procedure code is not a number.** 27447 is not "more" than 27130. If the model treats it as a quantity, it learns nonsense.

## Two ways to train it

### Without code: Orange

[Orange](https://orangedatamining.com/download/) is a free program for Windows and Mac. You connect boxes on the screen, as in a process diagram.

1. Open `train.csv` with the **File** box and mark the column to predict as the **target**.
2. Mark the answers and the identifiers as **skip** or **meta**, so the model does not see them.
3. Connect it to [Gradient Boosting](https://orangedatamining.com/widget-catalog/model/gradientboosting/) and select CatBoost if it is available in your installation.
4. Add a **Tree** and a **Logistic Regression** to compare.
5. Connect them to **Test and Score**, together with your test file.
6. Open **Confusion Matrix** to see the four types of result.

### With Claude

Ask for one part at a time:

> *"Let's train a CatBoost model that predicts if a claim is denied. Explain each block before writing it. First show me which columns you will use and why. Then help me check the result."*

## The main settings

| Setting | Meaning | If it is too high |
| --- | --- | --- |
| **Iterations** | Number of trees | It can memorize |
| **Depth** | Number of questions in each tree | It learns very specific cases |
| **Learning rate** | How much each tree corrects | It learns too fast and makes mistakes |

Begin with the default values. CatBoost can stop by itself when the validation claims no longer improve. This is called **early stopping**.

## Understand the decisions

A tree model can show how much each column influenced one claim. A common method is called [SHAP](https://catboost.ai/docs/en/concepts/shap-values). This is the origin of `impact` in the report:

```json
{"feature": "prior_auth_number is empty", "impact": 0.31, "source": "ml"}
```

- A positive number increases the risk and a negative one reduces it.
- It explains **what the model used**. It does not prove the real cause of the denial.
- The unit must be documented, because it is not always a percentage.

**Always look at the importance of the columns before celebrating.** In our practice test, one column had 98.6% of the importance. The model was not smart: it had [found the trick](../1-model/choose-the-model.md#we-measured-nine-table-models).

## Our practice results

Maria trained these models on December 27, 2026 with [DenialIQ](../2-data/practice-dataset.md), which is synthetic. All the numbers come from the **validation** group, one run each. The test group was not used: it is kept for story M-09. Validation also decided when to stop the training and the alert limit, so these numbers can be slightly optimistic.

### Model A: will it be denied?

14,397 claims, 4,965 of them denied. The [goals](test-the-model.md#goals-for-the-practice-model) were 80% recall and 50% precision.

| Option | Alerts | Recall | Precision | Goals met |
| --- | --- | --- | --- | --- |
| Rule: authorization required and missing | 788 | 15.9% | 100% | No |
| CatBoost with `documentation_completeness` | 4,965 | 100% | 100% | Yes, but misleading |
| CatBoost without it, limit 0.5 | 1,259 | 25.4% | 100% | No |
| CatBoost without it, limit lowered to reach 80% recall | 10,584 | 80.0% | 37.5% | No |

- With `documentation_completeness`, that column had 99.1% of the importance.
- Without it, `prior_auth_obtained` had 94.0%, as Maria predicted. The AUC was 0.65.
- In 471 claims, authorization was not required but was marked as not obtained. All were denied. This looks like an artifact of the synthetic data.

### Model B: with which code?

4,965 denied claims and 15 possible codes, without `documentation_completeness`.

| | CatBoost | Always the most common codes |
| --- | --- | --- |
| The first code is correct | 18.0% | 12.3% |
| The correct code is in the first three | 48.2% | 35.0% |

When the authorization was not marked as missing, CatBoost was correct in 15.0% of the claims, the same as repeating one code. The columns do not contain the evidence for the other reasons, such as previous claims or coverage dates.

### Output C: is an appeal letter needed?

**Decision by Maria, December 27, 2026: use a rule, not a model.**

| Denial category | `requires_appeal_letter` |
| --- | --- |
| Duplicate or late claim | `"no"` |
| All the others | `"yes"` |

**Still open:**

- The rule needs the denial reason, and model B is usually wrong about it. For now, use the rule only with a confirmed reason.
- Real cases can have exceptions. For example, a late claim may be appealed with proof that it was sent on time. The exceptions are not defined yet.

### Repeat it

```text
python training/train_catboost.py with
python training/train_catboost.py without
python training/train_code_model.py
```

Put `claims_main.csv` and `train_test_split.csv` in the `data` folder first. We used Python 3.12, CatBoost 1.2.10, pandas 3.1.2 and scikit-learn 1.10.0.

## From the tree model to the app

A tree model is a small file. It does not go to Ollama or LM Studio. The app loads it directly. CatBoost can [save it in several formats](https://catboost.ai/docs/en/concepts/python-reference_catboost_save_model). We will choose one after deciding the technology of the app, and check that both give the same results.

The percentage must also be [calibrated and tested](test-the-model.md#from-an-answer-to-a-percentage).

## Check your understanding

1. Why do we train model B only with denied claims?
2. The model gives 80% of the importance to the denial code when it predicts a denial. What happened?
3. When would you add a language model?

<details>
<summary>See the answers</summary>

1. Only denied claims have a code.
2. Data leakage. The code exists only after the payer's answer.
3. When important information is in notes, or when we need written reasons, Ollama or LM Studio.

</details>

---

← [How training works](how-training-works.md) · [All pages](../README.md) · [Create your accounts](accounts.md) →
