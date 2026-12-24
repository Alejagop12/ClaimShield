# Choose the base model

**Maria, this decision is yours.** The model we publish will be called **ClaimShield**. To create it, we need an existing open model as a starting point. That starting point is the **base model**, and it has not been chosen yet.

This page gives you 10 candidates, the arguments for and against each one, and a method to decide. At the end you will write your choice and your reasons.

## ClaimShield and its base

```mermaid
flowchart LR
    A["Base model<br/>You choose it"] --> B["Training<br/>with claims"]
    B --> C["ClaimShield<br/>Our model"]
```

We will always say which base we used, in the README and on the model's page. For example: *"ClaimShield 1.0, fine-tuned from [base model]"*. It is honest, it lets others repeat the work, and most licenses ask for some form of credit.

## How to decide

You already know this process: it is like selecting software for a client. First the requirements, then the candidates, then a test.

```mermaid
flowchart TD
    A["1. Decide what matters most"] --> B["2. Read the 10 candidates"]
    B --> C["3. Discard the ones that<br/>break a requirement"]
    C --> D["4. Debate the rest with Claude"]
    D --> E["5. Choose three finalists"]
    E --> F["6. Give the same 10 claims<br/>to the three"]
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

## The 10 candidates

They are ordered by number of weights, **not by quality**.

| # | Model | Made by | License | Weights | 4-bit file | Published | Unsloth example |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Qwen3-1.7B](https://huggingface.co/Qwen/Qwen3-1.7B) | Alibaba | Apache 2.0 | 2.0 B | 1.1 GB | Apr 2025 | Not for this size |
| 2 | [SmolLM3-3B](https://huggingface.co/HuggingFaceTB/SmolLM3-3B) | Hugging Face | Apache 2.0 | 3.1 B | 1.9 GB | Jul 2025 | Not found |
| 3 | [Llama 3.2 3B Instruct](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) | Meta | Llama 3.2 | 3.2 B | 2.0 GB | Sep 2024 | Yes, Kaggle and Colab |
| 4 | [Granite 4.0 Micro](https://huggingface.co/ibm-granite/granite-4.0-micro) | IBM | Apache 2.0 | 3.4 B | 2.1 GB | Sep 2025 | Yes, Kaggle and Colab |
| 5 | [Phi-4-mini-instruct](https://huggingface.co/microsoft/Phi-4-mini-instruct) | Microsoft | MIT | 3.8 B | 2.5 GB | Feb 2025 | Only for the larger Phi-4 |
| 6 | [Ministral 3 3B Instruct](https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512) | Mistral AI | Apache 2.0 | 3.9 B | 2.2 GB | Oct 2025 | Yes, with images |
| 7 | [Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507) | Alibaba | Apache 2.0 | 4.0 B | 2.5 GB | Aug 2025 | Yes, Kaggle and Colab |
| 8 | [MedGemma 1.5 4B](https://huggingface.co/google/medgemma-1.5-4b-it) | Google | Google's health AI terms | 4.3 B | 2.5 GB | Jan 2026 | Not found |
| 9 | [Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B) | Alibaba | Apache 2.0 | 4.7 B | 2.7 GB | Feb 2026 | Yes, Kaggle and Colab |
| 10 | [Gemma 4 E4B](https://huggingface.co/google/gemma-4-E4B-it) | Google | Apache 2.0 | 8.0 B | 5.0 GB | Mar 2026 | Yes, Colab |

*B means billion. Checked on December 24, 2026 on Hugging Face and in [Unsloth's notebooks](https://github.com/unslothai/notebooks). "Not found" means that we did not find a specific example, not that training is impossible. All 10 have a version published by Unsloth and a GGUF file for Ollama or LM Studio.*

## The debate: for and against

### 1. Qwen3-1.7B

- **For:** the smallest download. It leaves more memory free on older computers and is quick to train, so you can experiment more.
- **Against:** fewer weights can make it harder to handle a claim with several problems. It can also write its reasoning before the answer, and that mode must be turned off.
- **Ask yourself:** is it more important that it runs everywhere, or that it understands difficult cases?

### 2. SmolLM3-3B

- **For:** its authors published much more than the weights, including information about its data and training. It is a good model to study.
- **Against:** we did not find a ready Unsloth example. It also has a reasoning mode that must be controlled.
- **Ask yourself:** how much do you value being able to see how the base model was made?

### 3. Llama 3.2 3B Instruct

- **For:** very well known, with many tutorials and a ready example.
- **Against:** it is the oldest of the ten and you must request access. Its [license](https://www.llama.com/llama3_2/license/) requires showing "Built with Llama" and putting "Llama" at the beginning of the name of a published model. **We could not call it only "ClaimShield".**
- **Ask yourself:** is its popularity worth changing the project's name?

### 4. Granite 4.0 Micro

- **For:** designed by IBM for business tasks, with an open license, a small file and a ready example.
- **Against:** it has a smaller community than Llama or Qwen, so you may find fewer answers to a problem.
- **Ask yourself:** is a business focus closer to billing than a medical focus?

### 5. Phi-4-mini-instruct

- **For:** the MIT license is short and permissive. Its size is in the middle of the group.
- **Against:** the ready example we found is for the larger Phi-4, so the process needs to be checked first.
- **Ask yourself:** are you comfortable solving a few more technical details with Claude?

### 6. Ministral 3 3B Instruct

- **For:** recent, small and with an open license. It can also read images.
- **Against:** the ready examples use images, while our first version uses only text. We would have to adapt them.
- **Ask yourself:** will we read scanned claims in the future, or is this an ability we do not need?

### 7. Qwen3-4B-Instruct-2507

- **For:** it answers directly, without a reasoning mode. It has ready text examples for both Kaggle and Colab. Its authors report [83.4 on IFEval](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507#performance), a test of following instructions.
- **Against:** there is already a newer Qwen generation. It has no specific medical training that we know of.
- **Ask yourself:** for a first project, do you prefer the easier path or the newest model?

### 8. MedGemma 1.5 4B

- **For:** Google adapted it to medical text and images. It may understand diagnoses and clinical notes better.
- **Against:** it has its own [terms of use](https://developers.google.com/health-ai-developer-foundations/terms), which must be read before publishing. Many denials depend on administrative rules, not on medicine.
- **Ask yourself:** of the denials you know, how many needed clinical knowledge and how many were administrative?

### 9. Qwen3.5-4B

- **For:** newer than number 7, with an open license and almost the same size.
- **Against:** [Unsloth warns](https://github.com/unslothai/notebooks/blob/main/nb/Kaggle-Qwen3_5_%284B%29-Decision.ipynb) that on the free T4 GPU it must use a slower number format, so each experiment will take longer. It also writes its reasoning before answering by default, and that mode must be turned off.
- **Ask yourself:** would you wait longer for each training to have a newer base?

### 10. Gemma 4 E4B

- **For:** recent, open license, and it accepts text, images and audio.
- **Against:** twice the download of most candidates. We would carry image and audio abilities that the first version does not use.
- **Ask yourself:** do your users have computers with enough memory?

## Debate it with Claude

Open the project with Claude Code. Claude has instructions to **discuss the options with you and not choose for you**. These questions are a good start:

- "Defend Granite and then attack it. Which argument is stronger?"
- "I think the medical model is the obvious choice. Try to change my mind."
- "My users have laptops with 8 GB of memory. Which candidates should I discard?"
- "Explain the license of MedGemma with an example of something I could not do."
- "What would I lose if I choose the smallest one?"

Disagree with Claude when your experience tells you something different. You know the claims process.

## If your priority is...

| Priority | Look first at | The price you pay |
| --- | --- | --- |
| Learning with the fewest obstacles | 3, 4, 7 | They are not the newest, and number 3 has naming conditions |
| Running on simple computers | 1, 2, 4 | Possibly less ability in difficult cases |
| Medical language | 8 | Special terms and no ready example |
| Using the newest generation | 9, 10 | Slower training or more memory |
| The simplest license | 5 (MIT), or any with Apache 2.0 | None by itself. Check the other criteria |
| Reading images later | 6, 8, 9, 10 | More complexity than we need today |

There is no candidate that wins every row. That is why it is a decision.

## Try three finalists

Do this **before training**. It takes little effort and shows you their real behavior.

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
Base model chosen:
The three finalists were:
The main reason:
What I give up with this choice:
What result would make me change it:
```

After deciding, ask Claude to update the README and the model's page with the name of the base.

## The decision is not permanent

The data, the test and the report format do not depend on the base model. If the first one does not work well, you can train another with the same files and compare them. This is a normal part of the work.

## Three questions people will ask you

**Why not use ChatGPT or Claude through the internet?**
Large models can be very good at this task. But each claim would leave the computer, each use would have a cost, and real patient data would require the right agreement with the provider. You would also not learn to train a model.

**Why not a classic prediction model, such as XGBoost?**
It is a serious option. For data in columns, it is smaller, faster and usually easier to calibrate. A language model can also read notes and explain reasons. The final product could use both, and the [report](output-report.md) is ready for that.

**Why not train a model from zero?**
It would need far more data, computers and money. Starting from a base uses what it already learned.

---

← [What is a model?](what-is-a-model.md) · [All pages](../README.md) · [The output report](output-report.md) →
