# Train with Colab

> This page is for **language models**. For CatBoost and similar models, see [Train a tree model](train-a-tree-model.md).

This is the path for your first training. You will use [Unsloth Studio](https://unsloth.ai/docs/new/studio), a free visual tool, inside Google Colab. You do not need to write code.

**Before you start:** [your accounts](accounts.md), your [three CSV files](../2-data/practice-dataset.md) and a [base model](../1-model/choose-the-model.md). For practice you can use any of your finalists: a practice run does not commit you to it.

```mermaid
flowchart TD
    A["Open the notebook"] --> B["Turn on the GPU"]
    B --> C["Open Unsloth Studio"]
    C --> D["Choose the base model"]
    D --> E["Load train.csv"]
    E --> F["Check the settings"]
    F --> G["Train 60 steps"]
    G --> H["Read the charts"]
    H --> I["Export as GGUF"]
    I --> J["Save it in Hugging Face"]
```

## 1. Open Unsloth Studio

1. Open the [official notebook](https://colab.research.google.com/github/unslothai/unsloth/blob/main/studio/Unsloth_Studio_Colab.ipynb) and sign in.
2. In **Runtime → Change runtime type**, select **T4 GPU**.
3. Select **Runtime → Run all**. Colab installs the tool. This can take several minutes.
4. When the button appears, open Studio. If the link gives an error, scroll down in the notebook: the same screen is there.
5. If it asks you to create a password, it is only for this tool. The ClaimShield app will not have one.

## 2. Choose the model and the method

| Field | Value | Why |
| --- | --- | --- |
| Model type | **Text** | Our claims are text |
| Model | Your base model. Look for the version published by `unsloth` | It is prepared for this tool |
| Method | **QLoRA** | Uses the least memory |

Do not choose a file that says **GGUF** here. That format is for using a model, not for training it.

If the model asks for permission (Llama or MedGemma), paste your Hugging Face token.

## 3. Load the examples

1. In **Dataset**, select **Local** and upload `train.csv`.
2. In format, choose `alpaca`. This format uses exactly our three columns: `instruction`, `input` and `output`.
3. Open the preview and read several rows.
4. Confirm that each column has the right role and that the JSON in `output` is complete.

If the tool lets you add an evaluation file, use `validation.csv`. You will then see a second chart, **Eval Loss**, which helps detect memorization. **Never load `test.csv` here.**

## 4. Check the settings

| Setting | First training | Next trainings |
| --- | --- | --- |
| Max steps | `60` | `0`, to use epochs |
| Epochs | Not used | `1`, then compare with `2` and `3` |
| Learning rate | `2e-4` | Change it only if the chart suggests it |
| Context length | `2048` | Increase it only for long claims |
| LoRA rank | `16` | The same |
| Batch size | `4` | `2` if there is not enough memory |
| Gradient accumulation | `8` | `16` if you reduce the batch to 2 |
| Train on completions | **On** | **On** |

**Train on completions** makes the model learn to write the answer, not to copy the claim. It is off by default.

The meaning of each setting is in [How training works](how-training-works.md#the-settings).

Press **Save** to keep the settings in a file. You will need them to repeat the training.

## 5. Train

1. Press **Start Training**.
2. Studio downloads the model, loads the data and then starts the steps.
3. Keep the browser tab open.
4. Watch the **Training Loss** chart. [Learn to read it](read-the-charts.md).

If something looks wrong, use **Stop Training**. **Stop & Save** keeps the progress. **Cancel** does not.

## 6. Export the model

1. Go to **Export** and select your training.
2. Select the last **checkpoint**, a saved copy of the model.
3. Choose **GGUF** and the `Q4_K_M` compression.
4. Choose **Push to Hub**, paste your token and write the name, for example `ClaimShield-practice`.
5. Keep it **private**.
6. Export also the **LoRA** adapter. It is small and lets you continue the work.
7. Open Hugging Face and confirm that the files are there.
8. In Colab, select **Runtime → Disconnect and delete runtime**.

Do not close Colab before step 7. Its files are temporary.

## 7. Write down what you did

Copy this table to a document and complete one row for each training.

| Run | Date | Base model | Data | Steps or epochs | Learning rate | Final loss | What I learned |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | | | | | | | |

Without this record, after five trainings you will not remember which change helped.

## If Colab interrupts the session

Free Colab gives priority to people who work directly in the notebook, and it [warns](https://research.google.com/colaboratory/faq.html) that sessions using a visual interface can end early. You have three options:

- Try at another time.
- [Use Kaggle](train-with-kaggle.md).
- Install [Unsloth Desktop](https://unsloth.ai/docs/desktop) if your computer is powerful enough. It also supports training on Mac.

## Next

[Read the charts](read-the-charts.md) and then [test the model](test-the-model.md). A completed training is not yet a good model.

---

← [Create your accounts](accounts.md) · [All pages](../README.md) · [Train with Kaggle](train-with-kaggle.md) →
