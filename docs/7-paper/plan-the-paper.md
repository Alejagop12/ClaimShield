# Plan the scientific paper

The paper will present what we learned from the trainings. It must answer one question with evidence that other people can check.

You do not wait until the end to think about it. **The way you record each training decides if you will have a paper.**

```mermaid
flowchart TD
    A["Read what others did"] --> B["Write one question"]
    B --> C["Write a hypothesis<br/>that could be wrong"]
    C --> D["Plan the experiments<br/>and record the date"]
    D --> E["Run them and save everything"]
    E --> F["Analyze the results<br/>and the mistakes"]
    F --> G["Write"]
    G --> H["Ask for criticism"]
    H --> I{"Are there serious problems?"}
    I -->|Yes| J["Correct the text or<br/>repeat the experiment"]
    J --> H
    I -->|No| K["Submit"]
```

## Report and paper are different

| | Project report | Scientific paper |
| --- | --- | --- |
| Question | What did we do? | What do we know now that we did not know before? |
| Results | The final ones | All the planned ones, including the bad ones |
| Reader | A client or a team | A person who will try to find a mistake |
| Method | A summary | Enough detail to repeat it |

## Possible questions

These are ideas to debate. Maria and Juan will choose.

1. How much does training a small local model improve denial detection, compared with the same model without training and with a simple rule?
2. How many reviewed examples are necessary before the improvement becomes small?
3. Does a base model with medical knowledge detect administrative denials better than a general one?
4. How much quality is lost when the model is compressed to run on a laptop?

Question 3 is related to a doubt you will have when you [choose the base model](../1-model/choose-the-model.md). A practical doubt can be a good research question.

## Begin by reading these

| Work | Why it matters to us |
| --- | --- |
| [HICRIC](https://arxiv.org/abs/2508.03718) | It predicts the result of real appeals, with cases from California and New York |
| [InsClaimBench](https://arxiv.org/abs/2610.09671) | It tests language models with insurance claims, step by step |
| [Deep Claim](https://arxiv.org/abs/2007.06229) | It predicts the payer's answer with private claims from two health systems |
| [ClaimGuard-AI](https://github.com/priyanshshahh/ClaimGuard-AI) | An open project, not a paper, trained with Medicare CERT |

For each one, write: what question it answers, which data it uses and what it does not solve.

## The parts

| Part | The question it answers | When to write it |
| --- | --- | --- |
| Method | How did we do it? | First |
| Results | What happened? | Second |
| Discussion and limits | What does it mean, and what does it not mean? | Third |
| Related work | What did others do? | During the reading |
| Introduction | Why does it matter? | Almost at the end |
| Abstract | What is the complete idea in a few lines? | Last |

## A fair comparison

| Rule | Reason |
| --- | --- |
| All the options use the same test claims | Otherwise, one can receive an easier exam |
| The main measure is chosen before the test | It prevents choosing the one that looks best |
| The test is not used to adjust the model | It would stop being new |
| Each training is repeated with several seeds | One good result can be luck |
| The simple rule is included | It proves whether the model is necessary |

A **seed** is a number that controls the random part of the training. Changing it shows if the result is stable.

## What to save for each run

- [ ] Date, person and the question it answers.
- [ ] Base model and its exact version.
- [ ] Data version and number of examples in each group.
- [ ] All the settings and the seed.
- [ ] Type of GPU and duration.
- [ ] Charts and final loss.
- [ ] Every answer to the test, not only the average.
- [ ] Problems and changes to the plan.

## Limits we already know

- **Synthetic claims are not real claims.** The paper must give separate results for synthetic claims and for the [real public ones](../2-data/claim-sources.md). It cannot say that the model will reduce denials in a hospital.
- **The practice dataset has an [almost fixed rule](../2-data/practice-dataset.md#what-we-found-when-we-checked-it).** It must not be the main evidence.
- **We write the examples and the correct answers.** Another expert must review them, because our own ideas can influence the result.

## Authors and AI tools

The only authors are Maria Alejandra Gómez Piedrahita and Juan Manuel Castillo Pinto. An AI tool cannot be an author, because it cannot be responsible for the work.

Some journals and conferences ask the authors to **declare** if they used AI tools. A declaration is not authorship. Read the rules of the venue before submitting and follow them.

Also verify every reference by opening it. AI tools can invent papers that look real.

---

← [Appeal letter model](../6-appeal-letter/notes.md) · [All pages](../README.md) · [Project plan](../project-plan.md)
