# Two real cases

These cases are real and public. They do not include information that identifies the patient. We follow each one from the original file to the answer of ClaimShield.

## Case 1: a laboratory bills Medicare

A laboratory did four blood tests and billed them in one claim. It is claim `2639519` in the 2026 file of [Medicare CERT](https://data.cms.gov/provider-compliance/fee-for-service-error-rate-improper-payment/medicare-fee-for-service-comprehensive-error-rate-testing).

| Code | Test | Review decision | Error |
| --- | --- | --- | --- |
| 80053 | Metabolic panel | Agree | |
| **80061** | **Cholesterol and triglycerides** | **Disagree** | **Insufficient Documentation** |
| 84443 | Thyroid | Agree | |
| 85025 | Complete blood count | Agree | |

**What happened:** the documents were not enough to support the cholesterol test. The file does not say which document had the problem. A typical example, [according to CMS](https://www.cms.gov/files/document/introduction-comprehensive-error-rate-testing-cert-program.pdf), is that the order for the test is missing.

**What the model can learn:** some tests have this problem more often. We counted the independent laboratories in the files from 2024 to 2026:

| Test | Reviewed | With an error |
| --- | --- | --- |
| 80061, cholesterol | 195 | **31.3%** |
| 84443, thyroid | 319 | 19.7% |
| 85025, blood count | 491 | 16.1% |
| 80053, metabolic panel | 477 | 10.5% |

These are percentages of the reviewed sample, not of all the laboratories in the country.

### What goes in and what comes out

| Moment | The model receives | The answer |
| --- | --- | --- |
| **Training** | Part B, clinical laboratory, codes 80053, 80061, 84443 and 85025 | We give it the answer: 80061, insufficient documentation |
| **Using** | A new claim from a laboratory with the code 80061 | It answers: "This test often has documentation problems. Confirm that you have the signed order" |

**The limit:** the claim does not show if the order exists. ClaimShield can warn, but it cannot say that the order is missing, unless the person marks it. [See how the documents enter](../1-model/what-the-model-receives.md)

## Case 2: an injection in the knee

It is case `MN26-46926` in the [California file](https://data.chhs.ca.gov/dataset/independent-medical-review-imr-determinations-trend).

| | |
| --- | --- |
| **Patient** | Man, 41 to 50 years old, with osteoarthritis and chronic pain |
| **Requested** | A Durolane injection in the knee |
| **The health plan** | Denied it for medical necessity |
| **The independent doctor** | Decided **in favor of the patient** (overturned) |

**Why the denial was overturned:** medication and physical therapy did not work, and a similar treatment had helped in the other knee.

**What the model can learn:** which facts support a treatment. ClaimShield could say: *"Attach the record of the treatments that did not work and the result of the previous injection."*

### What goes in and what comes out

The original text mixes the **facts** and the **decision**. We must separate them:

| Part of the text | Where it goes |
| --- | --- |
| "has tried and failed conservative treatments, including medications and physical therapy" | `input`: it is a fact that was known before |
| "experienced benefit from prior viscosupplementation in the other knee" | `input`: it is a fact that was known before |
| "is medically necessary" and "the denial should be overturned" | `output`: it is the answer |

If the decision stays in `input`, the model copies it and learns nothing. If the facts are not in `input`, the model must invent the reasons.

**The limit:** from 2020 to 2026, the file has 656 cases of this type of injection, and 97.9% were decided in favor of the patient. This does not mean that 98% of all these denials are wrong. The file has only the cases that a patient took to an independent review. Also, a model could get a high score by always answering "overturned". That is why we compare it with [a simple rule](../3-training/test-the-model.md#compare-it-with-two-alternatives).

## Compare them

| | Case 1 | Case 2 |
| --- | --- | --- |
| Type of problem | Administrative: a document | Clinical: was the treatment necessary? |
| Who decided | A Medicare reviewer | An independent doctor |
| What prevents it | Check the documents before sending | Explain the patient's history with evidence |
| Which model helps more | A table model can find the pattern | A language model can read the facts |

**What is missing in both:** the payer's name, the amount, the dates and the exact diagnosis code. These files do not publish them. That is why the example in the README is synthetic, and why ClaimShield needs [several sources](claim-sources.md) and [your own examples](design-the-examples.md).

## Your turn

Choose one more case from each file and complete this:

```text
Case number:
What was billed or requested:
What the problem was:
Facts known before sending (input):
Decision (output):
What ClaimShield should ask the person:
```

Then ask Claude: *"Check if I left part of the answer inside the input."*

---

← [Read the claims](claim-sources.md) · [All pages](../README.md) · [Cover the denial reasons](denial-reasons.md) →
