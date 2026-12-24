# The output report

Every claim produces one JSON report. **JSON** is a text format that both people and programs can read. Each line has a field name and a value.

This page is the reference for the format. The values are examples, not results from a trained model.

## The complete report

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

## Who fills in each part

```mermaid
flowchart TD
    A["Claim"] --> B["Model<br/>outcome, codes, factors,<br/>evidence, action"]
    A --> C["Payer rules<br/>fields to correct,<br/>appeal window"]
    B --> D["App<br/>percentage, risk level,<br/>confidence, review"]
    C --> D
    D --> E["Audit data<br/>hash, date, version"]
    E --> F["Complete JSON report"]
```

## Main fields

| Field | Type | Meaning | Filled in by |
| --- | --- | --- | --- |
| `claim_id` | string | Identifies the claim | Claim |
| `denial_probability` | number, 0 to 100 | Chance that the payer denies the claim | App, from the model's internal probability |
| `risk_level` | `low`, `medium`, `high` | A quick way to order the work | App |
| `probable_codes` | array of objects | Most likely denial codes, in order | Model and app |
| `requires_appeal_letter` | `"yes"` or `"no"` | Whether a letter would be needed if the payer denies the claim | Rules |
| `key_factors` | array of strings | Main reasons in plain words | Model |
| `model_version` | string | Which model produced the report | App |

**About the code probabilities.** Each one answers: "if this claim is denied, how likely is this code?" In the example, CO-197 has 0.64 and CO-16 has 0.21. The remaining 0.15 belongs to other codes. These values go from 0 to 1, while `denial_probability` goes from 0 to 100.

## Operational fields

These fields turn a prediction into something a billing team can act on.

| Field | Type | Why it matters | Filled in by |
| --- | --- | --- | --- |
| `amount_at_risk`, `currency` | number, string | 82.4% on a $40 claim does not have the same priority as on an $18,000 claim | Claim |
| `recommended_action` | enum | Says what to do next, more precisely than "appeal" | Model, checked by rules |
| `fields_to_correct` | array of objects | Gives the exact field, its current value and the rule violated | Rules |
| `missing_evidence` | array of strings | Lists documents to get (marked `no`) or to confirm (marked `unknown`) in [the input](what-the-model-receives.md#the-list-of-documents) | Model, checked by rules |
| `model_confidence`, `uncertainty` | number, 0 to 1 | Separates a solid 82% from an 82% based on incomplete data or a new payer. `uncertainty` is 1 minus the confidence | App |
| `appeal_window_days`, `appeal_deadline` | integer, date | Prevents losing an appeal because the time ran out | Rules |
| `payer_id`, `rule_segment` | string | CO-197 and CO-16 patterns change by payer, contract and plan | Claim and rules |
| `top_explanations` | array of objects | Shows what influenced the result, how much and where it came from | Model and rules |
| `requires_human`, `review_status` | boolean, string | Sends unclear medical or coding cases to a review queue | App |
| `input_hash`, `evaluated_at` | string, ISO 8601 date | Supports audits and detects a claim evaluated again after a correction | App |

## Allowed values

**`recommended_action`**

| Value | Use it when | Example |
| --- | --- | --- |
| `request_prior_auth` | Authorization is required and missing | `prior_auth_number` is empty |
| `correct_fields` | Data is missing or incorrect | `npi_rendering` has the wrong number of digits |
| `submit_as_is` | No relevant problem was found | Complete, low-risk claim |
| `escalate_to_coding` | A coding specialist must decide | It is not clear if modifier 25 is justified |

**`source` in `top_explanations`**

| Value | Meaning |
| --- | --- |
| `ml` | A scoring model found the signal and measured its impact |
| `deterministic_rule` | A written rule was applied. The same claim always gives the same result |
| `llm_extractor` | The language model found the information in a text |

**`review_status`:** `not_required`, `pending`, `approved` or `corrected`.

## Decisions that need care

- **`impact`:** a value such as `0.31` means that the signal increased the risk score. A table model, such as [CatBoost](../3-training/train-a-tree-model.md), can measure it. If ClaimShield uses only a language model, the value will be `null`. A language model asked for this number would invent it.
- **`appeal_deadline`:** it is `null` before submission, because the time to appeal starts with the denial. When there is a denial date, a rule adds the days in `appeal_window_days`. The 180 in the example is not a general rule: each payer defines its own window.
- **`model_confidence`:** we will not ask the model "how sure are you?" The app will calculate it from facts: whether important fields are empty, and whether this payer and procedure appeared in the training data.
- **`risk_level`:** we can begin with low below 30, medium from 30 to 59.9, and high from 60. These limits are a proposal. They must be reviewed with test results and the real cost of a mistake.
- **`requires_human`:** we can begin with `true` when the confidence is below 0.75, the action is `escalate_to_coding`, or the model and the rules disagree.

## Every reason needs its proof

A person must be able to check each reason in the claim. The current fields already allow it:

| Reason in `key_factors` | Proof in the report |
| --- | --- |
| No prior authorization | `fields_to_correct` shows `prior_auth_number` with the value `null` |
| The payer requires it | `top_explanations` shows the source `deterministic_rule` |
| The notes do not mention an approval | `top_explanations` shows the source `llm_extractor`. It needs a text, so it appears only when the person adds a note |

If a reason has no proof in the claim or in a rule, the app must not show it as a fact. It sets `requires_human` to `true`.

## Check your understanding

1. Two claims have a probability of 82.4. One is for $40 and the other for $18,000. Which fields help you order them?
2. Why is `appeal_deadline` empty in the example?

<details>
<summary>See the answers</summary>

1. `amount_at_risk` and `currency`, together with the confidence and the deadline.
2. The claim has not been denied yet, so the time to appeal has not started.

</details>

---

← [What the model receives](what-the-model-receives.md) · [All pages](../README.md) · [Read the claims](../2-data/claim-sources.md) →
