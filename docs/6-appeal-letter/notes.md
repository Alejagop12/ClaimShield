# Appeal letter model

**This is a later stage.** It is a different model with different data. It begins when the denial risk model and the app work. These notes keep the idea and explain why it comes last.

```mermaid
flowchart LR
    A["Denied claim"] --> B["Find the evidence"]
    B --> C["Write a draft"]
    C --> D["A person reviews<br/>and signs"]
```

## Two different problems

| | Denial risk | Appeal letter |
| --- | --- | --- |
| When it is used | Before sending the claim | After a denial |
| Question | Will it be denied, and why? | How do we show that it should be paid? |
| It receives | One claim | The denial, the claim, medical documents and the payer's policy |
| It returns | A short JSON | One or two pages of text |
| It needs to learn | To classify and detect | To argue using evidence |
| Examples | Claims with outcomes | Letters approved by experts |
| How to test it | Compare with the known outcome | An expert reviews each letter |
| The worst mistake | Missing a denial | Inventing a medical fact, a policy or a date |

One model could try to do both, but it would be harder to train, to test and to correct.

## How they connect

The report already contains what the letter will need:

| Field in the report | Use in the letter |
| --- | --- |
| `requires_appeal_letter` | Decides if the process begins |
| `probable_codes` | Suggests the type of argument. After the denial, the payer's **real** code is used |
| `missing_evidence` | List of documents to find |
| `appeal_deadline` | Limit date |
| `payer_id`, `rule_segment` | The payer's rules and format |

## Parts of a letter

1. Data of the claim and the denial.
2. What is being requested.
3. The reason the payer gave.
4. The facts, each with its document.
5. The rule or policy that supports the request.
6. List of attached documents.
7. Name and signature of the responsible person.

## Rules that are already decided

- **Every fact must come from a document.** If there is no evidence, the letter leaves a visible space to complete.
- **A person reviews and signs.** Nothing is sent automatically.
- **Data must be synthetic** in the examples and the tests.

## Questions for that moment

- Do we need to train a model, or are a template, the documents and good instructions enough? We should test the simple option first.
- Who will write or approve the example letters?
- Which types of denial have the best chance in an appeal?
- Do we need a larger model to write longer texts?

---

← [How the app is built](../5-app/how-the-app-is-built.md) · [All pages](../README.md) · [Plan the scientific paper](../7-paper/plan-the-paper.md) →
