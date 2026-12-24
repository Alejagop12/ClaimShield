# Design the examples

The model learns from your examples, including their mistakes. This is where knowing how claims work matters more than knowing how to program.

```mermaid
flowchart TD
    A["Choose the situations to teach"] --> B["Write synthetic claims"]
    B --> C["Write the correct answer"]
    C --> D["Review them with the checklist"]
    D --> E["Divide them into three groups"]
    E --> F["Training: 70%"]
    E --> G["Validation: 15%"]
    E --> H["Test: 15%"]
```

Your examples are one part of the training. The other part comes from [the claim sources](claim-sources.md). Read cases there first: they show which situations you need to write.

## What one example looks like

Each example is one row in a spreadsheet, with three columns.

| Column | Content |
| --- | --- |
| `instruction` | The task. Use exactly the same text in every row |
| `input` | The claim, only with information known **before** it is sent |
| `output` | The correct answer, only as JSON |

**A claim that was denied**

```text
instruction: Review this medical claim before submission. Will the payer deny it? Answer only with JSON.
input: payer: Commercial PPO | specialty: Cardiology | procedure: EXAMPLE-01 | prior auth required: yes | prior auth number: none | documents: prior_auth_approval = no, clinical_notes = yes, physician_order = yes | amount: 18000 USD
```

```json
{"expected_outcome":"denied","probable_codes":["CO-197"],"key_factors":["no prior authorization"],"missing_evidence":["prior authorization approval"],"recommended_action":"request_prior_auth"}
```

**A claim that was paid**

```text
instruction: Review this medical claim before submission. Will the payer deny it? Answer only with JSON.
input: payer: Commercial PPO | specialty: Cardiology | procedure: EXAMPLE-01 | prior auth required: yes | prior auth number: AUTH-EXAMPLE | documents: prior_auth_approval = yes, clinical_notes = yes, physician_order = yes | amount: 18000 USD
```

```json
{"expected_outcome":"paid","probable_codes":[],"key_factors":[],"missing_evidence":[],"recommended_action":"submit_as_is"}
```

Look at the difference: only the authorization changed. Pairs like this teach the model **what matters**.

The `documents` part uses [the same names and the same three answers](../1-model/what-the-model-receives.md#the-list-of-documents) in every example: `yes`, `no` or `unknown`. Write `yes` or `no` only when the source says it. If it does not, write `unknown`.

## Why this answer is shorter than the full report

The model learns only the fields that require judgment. The app and the rules add the rest of the [output report](../1-model/output-report.md).

There is also **no percentage** in the examples. A past claim tells us that it was denied or paid. Nobody knows that it was "82.4% denied". If we write invented percentages, the model learns to invent them. We [calculate the percentage later](../3-training/test-the-model.md#from-an-answer-to-a-percentage).

## Situations to include

This is the starting list. The goal is to [cover as many denial reasons as possible](denial-reasons.md), so it must grow.

| Situation | Likely code | What the model should learn |
| --- | --- | --- |
| Authorization required and missing | CO-197 | Ask for the authorization |
| Authorization present and correct | None | Do not raise a false alarm |
| Authorization not required and empty | None | An empty field is not always a problem |
| Authorization for another service or provider | CO-284 or CO-296 | Having a number is not enough |
| Required field missing or incorrect | CO-16 | Identify the field |
| Procedure and modifier do not match | CO-4 | Correct it or ask a coder |
| Claim sent after the limit | CO-29 | Check the dates |
| Duplicate claim | CO-18 or OA-18 | Do not send it again without a reason |
| Medical need not supported | CO-50 | Identify the missing documents |
| A document marked `unknown` | None because of this alone | Ask the person to confirm it, and do not say that it is missing |
| Complete claim | None | Send it as it is |

Confirm the meaning of each code in the [official X12 list](https://x12.org/codes/claim-adjustment-reason-codes) before you create examples. The list has its own terms of use, so write short descriptions in your own words.

## Seven rules

1. **Include paid and denied claims.** If every example is denied, the model learns to always answer "denied".
2. **Do not reveal the answer.** The outcome, the denial code and the payment date do not exist before submission. Including them is called **data leakage**. The model looks perfect in testing and fails in real work.
3. **Be consistent.** Always use the same names. Do not mix `prior auth`, `PA` and `authorization no.` for the same field unless you want to teach those variations on purpose.
4. **Add variety.** Change payers, amounts, specialties and the order of difficulty. One thousand copies of the same case teach one case.
5. **Show the differences between payers.** Write pairs with the same claim and a different payer rule: one requires authorization and the other does not. Put the rule in `input`. If the model cannot see the difference, it can only guess.
6. **Every reason must have its proof.** Each reason in `output` must come from something written in `input`. If the claim does not say it, the answer cannot say it either.
7. **Keep related claims together.** If two rows are almost equal, put both in the same group. Otherwise the test includes a question that the model already saw.

## The three groups

| Group | Comparison | Use |
| --- | --- | --- |
| **Training** | Class exercises | The model learns from them |
| **Validation** | Practice exam | You use it to compare settings |
| **Test** | Final exam | You use it at the end. The model never trains with it |

If you look at the test, change the examples to pass it and repeat, it stops being an honest exam.

## How many examples?

There is no magic number. This is a practical starting plan:

| Round | Examples | Goal |
| --- | --- | --- |
| Practice | About 1,000 from a public dataset | Learn the complete process |
| Pilot | 300 to 500 that you designed and reviewed | See if the model learns the right cases |
| First version | Your examples **plus [all the sources](claim-sources.md)**, growing where validation shows errors | Learn from real cases too |

A few hundred correct and varied examples can teach more than thousands of confusing ones.

## Can Claude help me write them?

Yes. Ask for synthetic claims for **one situation at a time**, and ask Claude to explain why each one would be paid or denied. Then review every example. If you let one model create the data and nobody checks it, its mistakes become the "correct answers".

## Checklist before training

- [ ] Every claim is synthetic or comes from a [public source on our list](claim-sources.md).
- [ ] Every row says which source it comes from.
- [ ] Every row has the three columns.
- [ ] The instruction is identical in every row.
- [ ] Every output is valid JSON and has the same fields.
- [ ] No input reveals the result.
- [ ] There are paid and denied claims in each group.
- [ ] No claim appears in more than one group.
- [ ] I read at least 50 random rows myself.

---

← [Cover the denial reasons](denial-reasons.md) · [All pages](../README.md) · [Practice dataset](practice-dataset.md) →
