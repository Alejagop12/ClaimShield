# Learn and build ClaimShield

These pages explain how ClaimShield is built, from the first idea to the app. They are written for Maria and for anyone who is new to machine learning. You do not need to know how to program to begin.

**Ready to work?** Open the [project plan](project-plan.md). It divides everything into small stories that tell you what to do and why.

**Want to know where we are going?** Read [how ClaimShield can stand out](stand-out.md): the idea, ten improvements and the demonstration.

Read the pages in order the first time. Later, use them as a reference.

```mermaid
flowchart TD
    A["1. Model<br/>What it is and which one to use"] --> B["2. Data<br/>Claims with correct answers"]
    B --> C["3. Training<br/>Teach the model and test it"]
    C --> D{"Is it better than<br/>a simple rule?"}
    D -->|"No: improve the examples"| B
    D -->|Yes| E["4. Run it locally<br/>Ollama and LM Studio"]
    E --> F["5. App<br/>Windows and Mac"]
    F --> G["6. Appeal letter<br/>A second model, later"]
```

## Stage 1: the denial risk model

| Page | What you will be able to do |
| --- | --- |
| **1. Model** | |
| [What is a model?](1-model/what-is-a-model.md) | Explain weights, tokens and probabilities |
| [Choose the model](1-model/choose-the-model.md) | Compare 20 options from two families, debate them and **make the decision** |
| [Evaluate MedGemma](1-model/evaluate-medgemma.md) | Investigate if a medical model has a real advantage |
| [What the model receives](1-model/what-the-model-receives.md) | Know what goes in, and what happens with the medical documents |
| [The output report](1-model/output-report.md) | Understand every field in the JSON |
| **2. Data** | |
| [Read the claims](2-data/claim-sources.md) | Open eight sources, read real cases and know **how each one is used in the training** |
| [Two real cases](2-data/two-real-cases.md) | Follow two real claims from the original file to the answer |
| [Cover the denial reasons](2-data/denial-reasons.md) | See the map of reasons and decide the order to teach them |
| [Design the examples](2-data/design-the-examples.md) | Write examples that teach the right lesson |
| [Practice dataset](2-data/practice-dataset.md) | Build your first three files from public synthetic claims |
| **3. Training** | |
| [How training works](3-training/how-training-works.md) | Explain fine-tuning, LoRA, loss and each setting |
| [Train a tree model](3-training/train-a-tree-model.md) | Train CatBoost and understand its decisions |
| [Create your accounts](3-training/accounts.md) | Get access to free GPUs |
| [Train with Colab](3-training/train-with-colab.md) | Complete your first training without programming |
| [Train with Kaggle](3-training/train-with-kaggle.md) | Use the weekly GPU quota |
| [Train from the terminal](3-training/train-from-terminal.md) | Repeat a training with commands |
| [Read the charts](3-training/read-the-charts.md) | Tell a healthy training from a bad one |
| [Test the model](3-training/test-the-model.md) | Decide with evidence if the model is good enough |
| **4. Run it locally** | |
| [LM Studio and Ollama](4-run-locally/lm-studio-and-ollama.md) | Use the model on your own computer |
| [Publish the model](4-run-locally/publish-the-model.md) | Share it responsibly |

## Stage 2: the app

| Page | What you will be able to do |
| --- | --- |
| [What the app does](5-app/what-the-app-does.md) | Describe every screen, message and limit |
| [How the app is built](5-app/how-the-app-is-built.md) | Understand its parts and the order to build them |

## Proposals to analyze

These are ideas, not decisions. Maria analyzes them and accepts, changes or rejects each part.

| Proposal | Status |
| --- | --- |
| [Juan proposes: distill five models to create ClaimShield](proposals/juan-five-teachers.md) | Waiting for Maria's analysis |

## The scientific paper

| Page | What you will be able to do |
| --- | --- |
| [Plan the paper](7-paper/plan-the-paper.md) | Turn the trainings into evidence that others can check |

## Stage 3: later

| Page | What you will be able to do |
| --- | --- |
| [Appeal letter model](6-appeal-letter/notes.md) | Know what is planned and why it comes last |

## When you need help

- [Glossary](glossary.md): short definitions.
- [Common problems](troubleshooting.md): what to try when something fails.
- **Claude:** open this repository with Claude Code. The [project rules](../CLAUDE.md) tell Claude to explain what it does and why, so you learn while you build. If an explanation is not clear, say "explain it more simply" or "give me an example with a claim".

> **The safety rule for every page:** use only synthetic claims or the [public sources on our list](2-data/claim-sources.md). Never upload private patient data to GitHub, Kaggle, Colab or Hugging Face.
