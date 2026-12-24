# Choose the model

**Maria, this decision is yours.** The model we publish will be called **ClaimShield**. This page gives you **20 options from two families**, the arguments for and against them, and a method to decide. At the end you will write your choice and your reasons.

## First decision: which family?

| | Table models (options 1 to 10) | Language models (options 11 to 20) |
| --- | --- | --- |
| Example | CatBoost, a tree model | Qwen, Granite, Gemma |
| What it reads | Columns: payer, code, amount, authorization | Text: notes, letters, or columns written as text |
| How it learns | From zero, with our claims | It already knows language, and we [fine-tune](../3-training/how-training-works.md) it |
| Hardware to train | A normal computer | A GPU |
| Denial percentage | Its natural output. It must still be checked | It has to be obtained and corrected |
| Reasons | Measures the impact of each column | Writes them in words, but can invent them |
| Clinical notes | Does not understand them directly | Reads them |
| Works in Ollama and LM Studio | **No** | **Yes** |
| Works in our app | Yes, inside the app | Yes, through Ollama |

There is a third path: **use both.**

```mermaid
flowchart TD
    A["Claim"] --> B["Table model<br/>Percentage, code and<br/>impact of each column"]
    A --> C["Language model<br/>Reads notes, writes reasons<br/>and missing documents"]
    A --> D["Payer rules<br/>Verifiable facts"]
    B --> E["ClaimShield report"]
    C --> E
    D --> E
```

The report was designed with a place for the three: `ml`, `deterministic_rule` and `llm_extractor` in `top_explanations`.

| Path | You win | You give up |
| --- | --- | --- |
| **Only a table model** | Simple, fast and easy to measure | Ollama, LM Studio and reading notes |
| **Only a language model** | One model that reads, answers and works in Ollama and LM Studio | A simple percentage and exact impacts |
| **Both** | Each one does what it does best | Two models to train, test and maintain |

You can begin with one and add the other later.

## How a tree model thinks

A tree asks questions about the claim, one after another, until it reaches an answer:

```mermaid
flowchart TD
    A{"Is authorization required?"} -->|No| B{"Is the modifier correct?"}
    A -->|Yes| C{"Was it obtained?"}
    C -->|No| D["High risk"]
    C -->|Yes| B
    B -->|No| E["Medium risk"]
    B -->|Yes| F["Low risk"]
```

Nobody writes these questions. The model finds them in the examples. **CatBoost** builds many small trees, and each new tree corrects part of the mistakes of the previous ones. This is called **boosting**.

For ClaimShield we would train **one model for each output**:

| Model | Question | Type of answer |
| --- | --- | --- |
| A | Will it be denied? | A probability |
| B | With which code? | One probability for each code |
| C | Would it need an appeal letter? | Yes or no |

Before training model C, check if a rule is enough. In the practice dataset, the answer depends completely on the denial category: duplicates and late claims are marked as not appealable, and all the others as appealable. A two-line rule gives the same answer. [How to train a tree model](../3-training/train-a-tree-model.md)

## ClaimShield and what it is built from

- With a **language model**, we begin with an existing open model, called the **base model**: *"ClaimShield 1.0, fine-tuned from [base model]"*.
- With a **table model**, there is no base. We choose a method and train it from zero: *"ClaimShield 1.0, built with CatBoost"*.

We will always say it in the README and on the model's page.

## How to decide

You already know this process: it is like selecting software for a client. First the requirements, then the candidates, then a test.

```mermaid
flowchart TD
    A["1. Decide what matters most"] --> B["2. Choose a family<br/>and read its options"]
    B --> C["3. Discard the ones that<br/>break a requirement"]
    C --> D["4. Debate the rest with Claude"]
    D --> E["5. Choose three finalists"]
    E --> F["6. Test the three<br/>with the same claims"]
    F --> G["7. Score them"]
    G --> H["8. Write your decision<br/>and your reasons"]
```

## What to look at

| Criterion | Question | Why it matters for ClaimShield |
| --- | --- | --- |
| **License** | May we change it, publish it and call it ClaimShield? | A wrong license can stop the project at the end |
| **Size** | Will it run on an office laptop? | Claims should stay on the user's computer |
| **Training** | Does it fit on a free GPU? Is there an example to follow? | You need to be able to repeat the training many times |
| **Following instructions** | Does it return exactly the format we ask for? | A program must be able to read the JSON every time |
| **Knowledge** | Does it know medical or administrative language? | It can help, but it must be proved with claims |
| **Age and support** | Is it recent? Do people still use it? | It is easier to find help and tools |

**About size:** more weights can mean better answers, but also more memory and slower responses. The "4-bit file" is the compressed version that users would download. See [why size matters](what-is-a-model.md#why-does-the-size-matter).

## The 20 options

### Family 1: table models

They are for claims in columns. All of them can be trained on a normal computer, except TabPFN, which works better with a GPU.

| # | Model | License | How it works | For | Against |
| --- | --- | --- | --- | --- | --- |
| 1 | [CatBoost](https://catboost.ai/docs/en/features/categorical-features) | Apache 2.0 | Trees that correct each other | Accepts categories such as payer or code directly, with little preparation | Slower to train than numbers 2 and 3 in our test |
| 2 | [XGBoost](https://xgboost.readthedocs.io/en/stable/) | Apache 2.0 | Trees that correct each other | Very well known, with many examples | Categories usually need more preparation |
| 3 | [LightGBM](https://lightgbm.readthedocs.io/en/stable/) | MIT | Trees that correct each other | Very fast with many claims | Can memorize when there are few examples |
| 4 | [HistGradientBoosting](https://scikit-learn.org/stable/modules/ensemble.html) | BSD 3-Clause | Trees that correct each other | Included in scikit-learn, the most used learning library | Fewer special options |
| 5 | [Random Forest](https://scikit-learn.org/stable/modules/ensemble.html) | BSD 3-Clause | Many independent trees that vote | Easy to understand and hard to configure badly | Large files, and its percentages usually need correction |
| 6 | [Extra Trees](https://scikit-learn.org/stable/modules/ensemble.html) | BSD 3-Clause | Like number 5, with more randomness | Can memorize less in some cases | Can miss a precise limit |
| 7 | [Decision tree](https://scikit-learn.org/stable/modules/tree.html) | BSD 3-Clause | One single tree | You can draw it and read every decision | Usually weaker, and changes a lot with new data |
| 8 | [Explainable Boosting Machine](https://interpret.ml/docs/ebm.html) | MIT | Small trees for each column | Shows the exact effect of each column | Fewer people use it |
| 9 | [TabPFN](https://github.com/PriorLabs/TabPFN) | Code: Apache 2.0. Recent weights: **non-commercial** | A network already trained to understand tables | Designed to work with few examples | The license limits the use, and it is slow without a GPU |
| 10 | [Logistic regression](https://scikit-learn.org/stable/modules/linear_model.html) | BSD 3-Clause | Adds points for each signal. It is not a tree | The minimum that any other model must beat | Does not find combinations by itself |

### We measured nine table models

We trained them with DenialIQ, our practice dataset: 67,276 claims to train and 14,370 different ones to test, only paid or denied. We used standard or simple settings, one run each, on December 24, 2026. TabPFN was not tested.

| Model | Denials found **with** the documentation score | Denials found **without** it | Precision without it |
| --- | --- | --- | --- |
| CatBoost | 100% | 25.5% | 99.9% |
| XGBoost | 100% | 26.4% | 94.3% |
| LightGBM | 100% | 25.5% | 99.9% |
| HistGradientBoosting | 100% | 25.5% | 100% |
| Random Forest | 100% | 25.5% | 100% |
| Extra Trees | 96.4% | 25.6% | 99.7% |
| Decision tree, 5 levels | 100% | 25.6% | 99.7% |
| Explainable Boosting Machine | 100% | 25.5% | 100% |
| Logistic regression | 100% | 25.5% | 100% |
| *Rule: authorization required and missing* | *15.5%* | *15.5%* | *100%* |

**What does it teach us?**

1. **100% is not good news.** One column, `documentation_completeness`, almost decides the result. In CatBoost it had 98.6% of the importance. Even a small tree finds it.
2. **Without that column, all the models are almost equal.** The limit is in the data, not in the method.
3. **The code is much harder.** CatBoost chose the correct code in 17% of the denied claims. Always answering the most common code gives 12%.
4. **This dataset cannot tell us which model is best.** Our [own examples](../2-data/design-the-examples.md) can.

A language model would find the same limits in these data. We have not measured it.

### Family 2: language models

They are ordered by number of weights, **not by quality**. They are for text and they work in Ollama and LM Studio.

| # | Model | Made by | License | Weights | 4-bit file | Published | Unsloth example |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 11 | [Qwen3-1.7B](https://huggingface.co/Qwen/Qwen3-1.7B) | Alibaba | Apache 2.0 | 2.0 B | 1.1 GB | Apr 2025 | Not for this size |
| 12 | [SmolLM3-3B](https://huggingface.co/HuggingFaceTB/SmolLM3-3B) | Hugging Face | Apache 2.0 | 3.1 B | 1.9 GB | Jul 2025 | Not found |
| 13 | [Llama 3.2 3B Instruct](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) | Meta | Llama 3.2 | 3.2 B | 2.0 GB | Sep 2024 | Yes, Kaggle and Colab |
| 14 | [Granite 4.0 Micro](https://huggingface.co/ibm-granite/granite-4.0-micro) | IBM | Apache 2.0 | 3.4 B | 2.1 GB | Sep 2025 | Yes, Kaggle and Colab |
| 15 | [Phi-4-mini-instruct](https://huggingface.co/microsoft/Phi-4-mini-instruct) | Microsoft | MIT | 3.8 B | 2.5 GB | Feb 2025 | Only for the larger Phi-4 |
| 16 | [Ministral 3 3B Instruct](https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512) | Mistral AI | Apache 2.0 | 3.9 B | 2.2 GB | Oct 2025 | Yes, with images |
| 17 | [Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507) | Alibaba | Apache 2.0 | 4.0 B | 2.5 GB | Aug 2025 | Yes, Kaggle and Colab |
| 18 | [MedGemma 1.5 4B](https://huggingface.co/google/medgemma-1.5-4b-it) | Google | Google's health AI terms | 4.3 B | 2.5 GB | Jan 2026 | Not found |
| 19 | [Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B) | Alibaba | Apache 2.0 | 4.7 B | 2.7 GB | Feb 2026 | Yes, Kaggle and Colab |
| 20 | [Gemma 4 E4B](https://huggingface.co/google/gemma-4-E4B-it) | Google | Apache 2.0 | 8.0 B | 5.0 GB | Mar 2026 | Yes, Colab |

*B means billion. Checked on December 24, 2026 on Hugging Face and in [Unsloth's notebooks](https://github.com/unslothai/notebooks). "Not found" means that we did not find a specific example, not that training is impossible. All 10 have a version published by Unsloth and a GGUF file for Ollama or LM Studio.*

## The debate: for and against

### Table models, 1 to 10

- **The best argument for:** a claim is already a table. For this type of data, these models are a natural first choice: small, fast, and able to measure the impact of each column, such as `"impact": 0.31`.
- **The best argument against:** they do not read clinical notes, and they do not work in Ollama or LM Studio, which is one of the goals of the project.
- **CatBoost, XGBoost or LightGBM?** They belong to the same group. CatBoost is comfortable for claims because almost everything is a category: payer, code, modifier, specialty. The other two have larger communities.
- **When to prefer a simple one?** Use number 7, 8 or 10 if explaining each decision to an auditor is more important than a small improvement.
- **Ask yourself:** is the information that decides a denial in the columns or in the notes?

### 11. Qwen3-1.7B

- **For:** the smallest download. It leaves more memory free on older computers and is quick to train, so you can experiment more.
- **Against:** fewer weights can make it harder to handle a claim with several problems. It can also write its reasoning before the answer, and that mode must be turned off.
- **Ask yourself:** is it more important that it runs everywhere, or that it understands difficult cases?

### 12. SmolLM3-3B

- **For:** its authors published much more than the weights, including information about its data and training. It is a good model to study.
- **Against:** we did not find a ready Unsloth example. It also has a reasoning mode that must be controlled.
- **Ask yourself:** how much do you value being able to see how the base model was made?

### 13. Llama 3.2 3B Instruct

- **For:** very well known, with many tutorials and a ready example.
- **Against:** it is the oldest of the language models here and you must request access. Its [license](https://www.llama.com/llama3_2/license/) requires showing "Built with Llama" and putting "Llama" at the beginning of the name of a published model. **We could not call it only "ClaimShield".**
- **Ask yourself:** is its popularity worth changing the project's name?

### 14. Granite 4.0 Micro

- **For:** designed by IBM for business tasks, with an open license, a small file and a ready example.
- **Against:** it has a smaller community than Llama or Qwen, so you may find fewer answers to a problem.
- **Ask yourself:** is a business focus closer to billing than a medical focus?

### 15. Phi-4-mini-instruct

- **For:** the MIT license is short and permissive. Its size is in the middle of the group.
- **Against:** the ready example we found is for the larger Phi-4, so the process needs to be checked first.
- **Ask yourself:** are you comfortable solving a few more technical details with Claude?

### 16. Ministral 3 3B Instruct

- **For:** recent, small and with an open license. It can also read images.
- **Against:** the ready examples use images, while our first version uses only text. We would have to adapt them.
- **Ask yourself:** will we read scanned claims in the future, or is this an ability we do not need?

### 17. Qwen3-4B-Instruct-2507

- **For:** it answers directly, without a reasoning mode. It has ready text examples for both Kaggle and Colab. Its authors report [83.4 on IFEval](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507#performance), a test of following instructions.
- **Against:** there is already a newer Qwen generation. It has no specific medical training that we know of.
- **Ask yourself:** for a first project, do you prefer the easier path or the newest model?

### 18. MedGemma 1.5 4B

- **For:** Google adapted it to medical text and images. It may understand diagnoses and clinical notes better.
- **Against:** it has its own [terms of use](https://developers.google.com/health-ai-developer-foundations/terms), which must be read before publishing. Many denials depend on administrative rules, not on medicine.
- **New:** [MedGemma 2](https://huggingface.co/google/medgemma-2-E4B-it) was published in December 2026. It is larger, and Google reports better results. **[Evaluate both versions on their own page](evaluate-medgemma.md)** before you decide.
- **Ask yourself:** of the denials you know, how many needed clinical knowledge and how many were administrative?

### 19. Qwen3.5-4B

- **For:** newer than number 17, with an open license and almost the same size.
- **Against:** [Unsloth warns](https://github.com/unslothai/notebooks/blob/main/nb/Kaggle-Qwen3_5_%284B%29-Decision.ipynb) that on the free T4 GPU it must use a slower number format, so each experiment will take longer. It also writes its reasoning before answering by default, and that mode must be turned off.
- **Ask yourself:** would you wait longer for each training to have a newer base?

### 20. Gemma 4 E4B

- **For:** recent, open license, and it accepts text, images and audio.
- **Against:** twice the download of most candidates. We would carry image and audio abilities that the first version does not use.
- **Ask yourself:** do your users have computers with enough memory?

## Debate it with Claude

Open the project with Claude Code. Claude has instructions to **discuss the options with you and not choose for you**. These questions are a good start:

- "Defend CatBoost against a language model. Then defend the opposite."
- "Do I need one family or both for the first version?"
- "I think the medical model is the obvious choice. Try to change my mind."
- "My users have laptops with 8 GB of memory. Which candidates should I discard?"
- "Explain the license of MedGemma with an example of something I could not do."
- "What would I lose if I choose the smallest one?"

Disagree with Claude when your experience tells you something different. You know the claims process.

## If your priority is...

| Priority | Look first at | The price you pay |
| --- | --- | --- |
| A percentage and the impact of each column | 1, 2, 3, 8 | They do not read notes |
| Explaining each decision to an auditor | 7, 8, 10 | Possibly less ability with complex combinations |
| Training without a GPU | 1 to 8, and 10 | You do not learn fine-tuning |
| Working in Ollama and LM Studio | 11 to 20 | The percentage needs more work |
| Reading notes and writing reasons | 11 to 20 | They can invent. They must be checked |
| Learning fine-tuning with fewer obstacles | 13, 14, 17 | They are not the newest, and number 13 has naming conditions |
| Running on simple computers | 1 to 8, 10, 11, 12 | Fewer language abilities |
| Medical language | 18 | Special terms and no ready example |
| Reading images later | 16, 18, 19, 20 | More complexity than we need today |
| Using all the parts of the report | One from each family | Two models to maintain |

There is no option that wins every row. That is why it is a decision.

## Try three finalists

**Table models** cannot answer before training, but they train in seconds or minutes. Train your finalists with the same data and [compare them](../3-training/train-a-tree-model.md).

**Language models** can be tried **before training**:

1. Install [LM Studio](https://lmstudio.ai) and download the 4-bit version of your three finalists.
2. Prepare 10 synthetic claims: five that should be paid and five that should be denied.
3. Give each model exactly the same instruction and the same claims. Set the temperature to `0`.
4. Write down what happens:

| Question | Finalist A | Finalist B | Finalist C |
| --- | --- | --- | --- |
| Valid JSON answers, out of 10 | | | |
| Correct outcomes, out of 10 | | | |
| Reasons that make sense to you, out of 10 | | | |
| Seconds for each answer | | | |
| Memory used on your computer | | | |

They have not been trained yet, so expect mistakes. Ten claims are not enough to prove which one is best. They are enough to discover that a model is too slow, ignores the format or does not understand the task.

## Score them with your own priorities

Give each criterion an importance from 1 to 5. Then score each finalist from 1 to 5, multiply and add.

| Criterion | Importance | A | B | C |
| --- | --- | --- | --- | --- |
| License | | | | |
| Runs on the user's computer | | | | |
| Easy to train | | | | |
| Follows the JSON format | | | | |
| Understands claims | | | | |
| **Total** | | | | |

**Example:** if the license has importance 5 and model A gets a 4, it adds 20 points. If the winner surprises you, do not change the scores to fix it. Ask what criterion is missing.

## Write your decision

Copy this at the end of the page and complete it.

```text
Date:
Path chosen (table, language or both):
Model or models chosen:
The three finalists were:
The main reason:
What I give up with this choice:
What result would make me change it:
```

After deciding, ask Claude to update the README and the model's page with the name of the model.

## The decision is not permanent

The data, the test and the report format do not depend on the model. If the first one does not work well, you can train another with the same files and compare them. This is a normal part of the work.

## Three questions people will ask you

**Why not use ChatGPT or Claude through the internet?**
Large models can be very good at this task. But each claim would leave the computer, each use would have a cost, and real patient data would require the right agreement with the provider. You would also not learn to train a model.

**Why not use only CatBoost?**
It is a serious option and it may be enough if everything is in columns. But it does not read notes and does not run in Ollama or LM Studio. If those goals matter, you need a language model, alone or together with CatBoost.

**Why not train a language model from zero?**
It would need far more data, computers and money. Starting from a base uses what it already learned.

---

← [What is a model?](what-is-a-model.md) · [All pages](../README.md) · [Evaluate MedGemma](evaluate-medgemma.md) →
