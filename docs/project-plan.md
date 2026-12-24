# Project plan

The project is divided into **epics**, which are large goals, and **stories**, which are tasks you can finish. Each one is a GitHub issue that explains what is done, why, what you will learn and how to check it.

**This is a study repository.** A story ends when the work is ready **and** Maria can explain it in her own words.

```mermaid
flowchart TD
    A["Epic 1: Denial risk model<br/>START HERE"] --> B["Epic 2: Windows and Mac app"]
    A --> C["Epic 3: Scientific paper"]
    B --> D["Epic 4: Appeal letter model"]
```

The paper needs the results of the model. Its first stories, reading and choosing the question, can advance while you train.

## How to work on a story

```mermaid
flowchart TD
    A["Open the issue and read it"] --> B["Read the linked page"]
    B --> C["Copy the question for Claude"]
    C --> D["Do one step and<br/>understand why"]
    D --> E{"Are there steps left?"}
    E -->|Yes| D
    E -->|No| F["Check the result"]
    F --> G["Explain it in your own words"]
    G --> H["Write what you learned<br/>and close the issue"]
```

In Claude Code, you can begin with: *"Let's work on story M-01. Read the issue and explain it to me before doing anything."*

To remember the final goal, read [how ClaimShield can stand out](stand-out.md).

## Epic 1: Train the ClaimShield denial risk model

[Open the epic (#1)](https://github.com/Alejagop12/ClaimShield/issues/1)

**Goal:** Create a model that reads a claim and answers if it will probably be denied, why and what to do first.

**Finished when:** ClaimShield 1.0 passes the goals written before the test, runs on a normal computer, and Maria can explain how it was made.

**Data:** the model is trained with [all the claim sources](2-data/claim-sources.md), real and synthetic.

**When to begin:** Start here.

| Story | What you will learn | Issue |
| --- | --- | --- |
| **M-01** Prepare the workspace and the accounts | What a repository and a commit are. Which service does what. Why an access token is like a password | [#2](https://github.com/Alejagop12/ClaimShield/issues/2) |
| **M-02** Understand what a model and its weights are | What a token is. What weights are. Why a model can be wrong and sound sure | [#3](https://github.com/Alejagop12/ClaimShield/issues/3) |
| **M-03** Choose the model | The difference between a tree model and a language model. What a license permits. How to decide with criteria and weights | [#4](https://github.com/Alejagop12/ClaimShield/issues/4) |
| **M-04** Define the output and the success goals | The difference between recall and precision. Which mistakes cost more. Which fields come from the model, the rules or the app | [#5](https://github.com/Alejagop12/ClaimShield/issues/5) |
| **M-05** Build the practice dataset | How a table becomes training examples. What data leakage is. Why we need three separate groups | [#6](https://github.com/Alejagop12/ClaimShield/issues/6) |
| **M-06** Train a tree model with CatBoost | How a tree asks questions about the data. How each tree corrects the previous ones. How to read the importance of each column | [#42](https://github.com/Alejagop12/ClaimShield/issues/42) |
| **M-07** Complete the first fine-tuning | What fine-tuning and LoRA do. What an epoch, a step and a learning rate are. How to export a model | [#7](https://github.com/Alejagop12/ClaimShield/issues/7) |
| **M-08** Read the charts and explain the result | What the loss measures. How overfitting looks. Why we change only one thing at a time | [#8](https://github.com/Alejagop12/ClaimShield/issues/8) |
| **M-09** Test the practice model against simple alternatives | How to calculate recall and precision. What a baseline is. Why a perfect result can be suspicious | [#9](https://github.com/Alejagop12/ClaimShield/issues/9) |
| **M-10** Design the ClaimShield dataset | How to teach with pairs that change one detail. How to balance the situations. How to document a dataset | [#10](https://github.com/Alejagop12/ClaimShield/issues/10) |
| **M-11** Train and compare several versions | How to design an experiment. How to control variables. Why we repeat a training with another random seed | [#11](https://github.com/Alejagop12/ClaimShield/issues/11) |
| **M-12** Calibrate the denial percentage | The difference between a score and a probability. What calibration is. How to define low, medium and high risk | [#12](https://github.com/Alejagop12/ClaimShield/issues/12) |
| **M-13** Run the final model on your computer | What quantization does. What a chat format is. How to force a JSON structure | [#13](https://github.com/Alejagop12/ClaimShield/issues/13) |
| **M-14** Publish ClaimShield 1.0 | What a model card contains. How to credit the base and the data. How to explain limits | [#14](https://github.com/Alejagop12/ClaimShield/issues/14) |
| **M-15** Show ClaimShield and ask for support | How to turn a technical result into a clear story. How to compare with other projects honestly. How to answer difficult questions | [#43](https://github.com/Alejagop12/ClaimShield/issues/43) |

## Epic 2: Create the desktop app for Windows and Mac

[Open the epic (#15)](https://github.com/Alejagop12/ClaimShield/issues/15)

**Goal:** Create an app where a person gives a claim and receives the report, with no username or password in the first version.

**Finished when:** A person from billing installs the app and checks a claim without help.

**When to begin:** Begin after M-13. Story A-01 and the screens in A-02 can be done before.

| Story | What you will learn | Issue |
| --- | --- | --- |
| **A-01** Learn how a desktop app works and choose the technology | The parts of an app. What an API is. How to compare technologies | [#16](https://github.com/Alejagop12/ClaimShield/issues/16) |
| **A-02** Create the screens with a fixed example | How the files of an app are organized. What a component is. How to design from the user's task | [#17](https://github.com/Alejagop12/ClaimShield/issues/17) |
| **A-03** Read and validate a claim | What validation is. How JSON is structured. How to write useful error messages | [#18](https://github.com/Alejagop12/ClaimShield/issues/18) |
| **A-04** Connect the app to ClaimShield | What a local API is. What a request and a response are. How to handle waiting and errors | [#19](https://github.com/Alejagop12/ClaimShield/issues/19) |
| **A-05** Add the payer rules | When to use a rule and when to use a model. How to keep the source of a rule. What to do when they disagree | [#20](https://github.com/Alejagop12/ClaimShield/issues/20) |
| **A-06** Build the complete report | What a data contract is. What a hash is. How a percentage is calculated | [#21](https://github.com/Alejagop12/ClaimShield/issues/21) |
| **A-07** Prepare the model automatically | How large downloads are managed. How to verify a file. How to design a first use | [#22](https://github.com/Alejagop12/ClaimShield/issues/22) |
| **A-08** Create the Windows and Mac installers | What packaging is. What a digital signature is. Why each system has its own rules | [#23](https://github.com/Alejagop12/ClaimShield/issues/23) |
| **A-09** Test the app with people from billing | How to conduct a usability test. How to observe without helping. How to order the problems | [#24](https://github.com/Alejagop12/ClaimShield/issues/24) |
| **A-10** Publish version 1.0 of the app | What a version number means. What a release is. How to receive problem reports | [#25](https://github.com/Alejagop12/ClaimShield/issues/25) |
| **A-11** Order the claims by money at risk. *After version 1.0* | What an expected loss is. Why the highest percentage is not always the most urgent. How to combine money and dates | [#44](https://github.com/Alejagop12/ClaimShield/issues/44) |
| **A-12** Learn from the payer's answer. *After version 1.0* | How to measure a model after publishing it. Why a prevented denial is not a mistake. How to keep only the necessary data | [#45](https://github.com/Alejagop12/ClaimShield/issues/45) |

## Epic 3: Write a scientific paper with the training results

[Open the epic (#26)](https://github.com/Alejagop12/ClaimShield/issues/26)

**Goal:** Turn the experiments into a paper that others can read, question and repeat.

**Finished when:** The paper is submitted, its results can be repeated and both authors approved it.

**When to begin:** P-01 and P-02 can begin during Epic 1. Complete P-04 before the final test in M-11.

| Story | What you will learn | Issue |
| --- | --- | --- |
| **P-01** Learn how a scientific paper is built | The parts of a paper. How to read one without reading every line. How to separate evidence from opinion | [#27](https://github.com/Alejagop12/ClaimShield/issues/27) |
| **P-02** Define the research question | What a hypothesis is. What a research gap is. How to limit the scope | [#28](https://github.com/Alejagop12/ClaimShield/issues/28) |
| **P-03** Review the related work | How to search for papers. How to cite. How to build a comparison table | [#29](https://github.com/Alejagop12/ClaimShield/issues/29) |
| **P-04** Design the experiments for the paper | What a fair comparison is. What repetitions and seeds are. What a confidence interval is | [#30](https://github.com/Alejagop12/ClaimShield/issues/30) |
| **P-05** Run the final experiments and save the evidence | What reproducibility is. How to organize evidence. Why failed experiments also matter | [#31](https://github.com/Alejagop12/ClaimShield/issues/31) |
| **P-06** Analyze the results and create the figures | How to express uncertainty. How to choose a chart. How to study mistakes | [#32](https://github.com/Alejagop12/ClaimShield/issues/32) |
| **P-07** Write the paper | How to write each section. How to express limits. How to use AI in a responsible way | [#33](https://github.com/Alejagop12/ClaimShield/issues/33) |
| **P-08** Review and submit the paper | What peer review is. How to choose a conference or journal. How to answer criticism | [#34](https://github.com/Alejagop12/ClaimShield/issues/34) |

## Epic 4: Create the appeal letter model

[Open the epic (#35)](https://github.com/Alejagop12/ClaimShield/issues/35)

**Goal:** Create a second model that helps to write an appeal letter using only facts with evidence.

**Finished when:** An expert approves the drafts, and no fact appears without a source.

**When to begin:** Last epic. Begin after Epic 1 and Epic 2.

| Story | What you will learn | Issue |
| --- | --- | --- |
| **L-01** Understand what makes a good appeal letter | The parts of an appeal. How to turn an opinion into a criterion. Which mistakes are unacceptable | [#36](https://github.com/Alejagop12/ClaimShield/issues/36) |
| **L-02** Decide if we need to train another model | The difference between a template, RAG and fine-tuning. How to test an idea cheaply | [#37](https://github.com/Alejagop12/ClaimShield/issues/37) |
| **L-03** Choose the base model for the letters | What context length means. How needs change with the task | [#38](https://github.com/Alejagop12/ClaimShield/issues/38) |
| **L-04** Create the dataset of letters | How to connect a statement with its evidence. How to teach the model to leave a blank space | [#39](https://github.com/Alejagop12/ClaimShield/issues/39) |
| **L-05** Train and evaluate the letter model | How to evaluate free text. How to detect invented facts. What a blind evaluation is | [#40](https://github.com/Alejagop12/ClaimShield/issues/40) |
| **L-06** Add the letter to the app | How to design with human approval. How to show the source of a fact | [#41](https://github.com/Alejagop12/ClaimShield/issues/41) |

## Where to see your progress

Open an epic in GitHub. Its stories appear below the description, with a bar that shows how many are finished.

## If you need a new story

Use the **Learning story** template in [New issue](https://github.com/Alejagop12/ClaimShield/issues/new/choose). A story without the "why" is not complete.

---

[All pages](README.md)
