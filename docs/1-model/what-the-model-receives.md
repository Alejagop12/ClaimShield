# What the model receives

**In the first version, ClaimShield does not receive the medical documents.** It does not open the folder of the patient, the PDF files or the scanned pages. It receives **the data of the claim**, and it can receive a short text.

Think of a person who checks a form before it is sent. They see the form and ask: *"Do you have the signed order?"* They do not read the complete medical history.

## Three things can go in

| What | Example | Is it necessary? | Who can use it |
| --- | --- | --- | --- |
| **1. The claim data** | Payer, procedure, diagnosis, amount, authorization | Yes | Table model and language model |
| **2. Which documents exist** | Physician order: yes. Authorization approval: no | Recommended | Table model, language model and rules |
| **3. A short note** | "Physical therapy for 8 weeks without improvement" | Optional | Only the language model |

```mermaid
flowchart TD
    A["Patient's documents<br/>Order, notes, approval"] --> B["A person checks them"]
    B --> C["Marks which ones exist:<br/>yes, no or unknown"]
    B -.->|Optional| D["Copies a short note"]
    E["Claim data<br/>Payer, codes, amount"] --> F["ClaimShield"]
    C --> F
    D -.-> F
    F --> G["Report: the risk,<br/>the reason and what is missing"]
```

The documents stay with the person. ClaimShield says **which one to look for**.

## The complete example

This is what goes in for the [knee replacement in the README](../../README.md#a-simple-example), with the three parts:

```json
{
  "claim_id": "CLM-000123",
  "payer_type": "Commercial_HMO",
  "cpt_code": "27447",
  "primary_icd10_dx": "M17.11",
  "prior_auth_required": true,
  "prior_auth_number": null,
  "claim_amount_usd": 23649.77,

  "documents": {
    "physician_order": "yes",
    "prior_auth_approval": "no",
    "clinical_notes": "unknown"
  },

  "note": "Knee pain for two years. Physical therapy for 8 weeks without improvement."
}
```

| Part | What ClaimShield can say |
| --- | --- |
| The claim data | "Authorization is required and the number is empty" |
| `prior_auth_approval`: `no` | "Request the approval before sending the claim" |
| `clinical_notes`: `unknown` | "I could not check the clinical notes. Confirm that you have them" |
| The note | "It mentions physical therapy. Attach the record that proves it" |

> **This is a proposal.** The parts `documents` and `note` are not in the README example yet. The practice dataset has only one number, `documentation_completeness`, with values such as 0.25. A real person does not know if a claim is "0.25 complete", but they can answer yes, no or unknown. **Maria and Juan decide it in story M-04.**

## Training and using are different moments

| | Training | Using |
| --- | --- | --- |
| **When** | Before, one time for each version | Every time a person checks a claim |
| **What it receives** | Thousands of claims **with the correct answer** | One claim **without the answer** |
| **What happens** | It changes its weights | It answers, and its weights do not change |
| **Comparison** | Studying solved exercises | Solving a new exercise |

The [public files](../2-data/claim-sources.md) are only for training and testing. The person who uses the app never needs them.

## What about the PDF files?

Reading a PDF is a **different problem**: a program must first find the text, and a scanned page can produce errors. If we mix both problems, we will not know which one failed.

| Version | How the documents enter |
| --- | --- |
| **First** | The person marks which documents exist and can paste a short note |
| **Later** | A document reader finds the text, a person confirms it, and ClaimShield receives the text |

## Check your understanding

1. A claim says `physician_order: unknown`. Should ClaimShield say that the order is missing?
2. Can a CatBoost model read the note?

<details>
<summary>See the answers</summary>

1. No. It should say that it was not checked and ask the person to confirm it.
2. Not directly. A table model uses columns. A language model can read the note.

</details>

---

← [Evaluate MedGemma](evaluate-medgemma.md) · [All pages](../README.md) · [The output report](output-report.md) →
