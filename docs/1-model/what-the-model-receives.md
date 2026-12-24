# What the model receives

**In the first version, ClaimShield does not receive the medical documents.** It does not open the folder of the patient, the PDF files or the scanned pages. It receives **the data of the claim**, and it can receive a short text.

Think of a person who checks a form before it is sent. They see the form and ask: *"Do you have the signed order?"* They do not read the complete medical history.

## Three things can go in

| What | Example | Is it necessary? | Who can use it |
| --- | --- | --- | --- |
| **1. The claim data** | Payer, procedure, diagnosis, amount, authorization | Yes | Table model and language model |
| **2. Which documents exist** | Authorization approval: no. Physician order: unknown | Yes, and `unknown` is a valid answer | Table model, language model and rules |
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

This is what goes in for the [knee replacement in the README](../../README.md#a-simple-example):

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

| Part | What ClaimShield can say |
| --- | --- |
| The claim data | "Authorization is required and the number is empty" |
| `prior_auth_approval`: `no` | "Request the approval before sending the claim" |
| `clinical_notes`: `no` | "Get the clinical notes. They support the request" |
| `physician_order`: `unknown` | "I could not check the order. Confirm that you have it" |

## The list of documents

Each document has one of three answers:

| Answer | What it means | What ClaimShield does |
| --- | --- | --- |
| `yes` | A person looked and the document exists | It does not ask for it |
| `no` | A person looked and the document does not exist | It asks the person to **get** it |
| `unknown` | Nobody checked | It asks the person to **confirm** it. It never says that it is missing |

If a document is not in the list, ClaimShield treats it as `unknown`.

We begin with six names. Use them exactly like this in the examples, the model and the app:

| Name | Document |
| --- | --- |
| `prior_auth_approval` | The payer's approval before the service |
| `referral` | The referral from another doctor |
| `physician_order` | The signed order for the service |
| `clinical_notes` | The notes that explain why the patient needs it |
| `test_results` | Laboratory or imaging results |
| `previous_treatments` | The record of treatments already tried |

A `yes` means that the document exists. It does not mean that its content is enough.

**Why a list and not a number?** The practice dataset has one number, `documentation_completeness`, with values such as 0.25. A real person does not know if a claim is "0.25 complete", but they can answer yes, no or unknown. The list also says **which** document to look for.

**How does the model learn the list?** We did not find it in the [public sources](../2-data/claim-sources.md), so [your own examples](../2-data/design-the-examples.md) must teach it. A written rule can also use it without any training.

## The optional note

A person can also add a short text:

```json
{
  "note": "Knee pain for two years. Physical therapy for 8 weeks without improvement."
}
```

ClaimShield could answer: "It mentions physical therapy. Attach the record that proves it."

> **To decide in story M-04:** the list of documents is part of the input. The note is still a proposal, because only a language model can read it. Maria and Juan decide if the first version includes it.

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
