# Train with Kaggle

> This page is for **language models**. For CatBoost and similar models, see [Train a tree model](train-a-tree-model.md).

Kaggle lends you a GPU with a weekly quota. It is useful for longer trainings and it can keep working after you close the browser.

Unlike [Colab with Unsloth Studio](train-with-colab.md), here you work with a **notebook** and some cells must be adapted. Claude can do it with you and explain each change.

```mermaid
flowchart TD
    A["Open a ready notebook"] --> B["Run it without changes"]
    B --> C["Understand each section"]
    C --> D["Upload your claims<br/>as a private dataset"]
    D --> E["Adapt the notebook with Claude"]
    E --> F["Short run: 60 steps"]
    F --> G{"Does it work?"}
    G -->|No| E
    G -->|Yes| H["Complete run in the background"]
    H --> I["Download or publish the model"]
```

## 1. Open a ready notebook

Choose the example that matches your base model:

| Base model | Notebook |
| --- | --- |
| Llama 3.2 3B | [Open in Kaggle](https://www.kaggle.com/notebooks/welcome?src=https://github.com/unslothai/notebooks/blob/main/nb/Kaggle-Llama3.2_%281B_and_3B%29-Conversational.ipynb&accelerator=nvidiaTeslaT4) |
| Granite 4.0 | [Open in Kaggle](https://www.kaggle.com/notebooks/welcome?src=https://github.com/unslothai/notebooks/blob/main/nb/Kaggle-Granite4.0.ipynb&accelerator=nvidiaTeslaT4) |
| Qwen3-4B | [Open in Kaggle](https://www.kaggle.com/notebooks/welcome?src=https://github.com/unslothai/notebooks/blob/main/nb/Kaggle-Qwen3_%284B%29-Instruct.ipynb&accelerator=nvidiaTeslaT4) |
| Qwen3.5-4B | [Open in Kaggle](https://www.kaggle.com/notebooks/welcome?src=https://github.com/unslothai/notebooks/blob/main/nb/Kaggle-Qwen3.5_%284B%29-GGUF_Conversational.ipynb&accelerator=nvidiaTeslaT4) |
| Another one | Look in [Unsloth's list](https://unsloth.ai/docs/get-started/unsloth-notebooks) or ask Claude to help you adapt one of these |

## 2. Prepare the session

In the settings of the notebook:

1. In **Accelerator**, choose a **GPU T4** option.
2. Turn **Internet** on, so it can download the model.
3. If the options are locked, complete the [phone verification](accounts.md#kaggle).

## 3. Run it once without changes

The notebook includes its own example data. Run the cells in order, from top to bottom, and read the text above each one. The goal is to recognize these sections:

| Section | What it does | Related page |
| --- | --- | --- |
| Installation | Prepares the tools | |
| Load the model | Downloads the base model | [Choose the model](../1-model/choose-the-model.md) |
| Add LoRA | Creates the small group of weights that will learn | [How training works](how-training-works.md#which-weights-are-trained) |
| Data | Loads and formats the examples | [Design the examples](../2-data/design-the-examples.md) |
| Train | Adjusts the weights | [Read the charts](read-the-charts.md) |
| Inference | Asks the model a question | [Test the model](test-the-model.md) |
| Save | Exports the result | [LM Studio and Ollama](../4-run-locally/lm-studio-and-ollama.md) |

## 4. Use your claims

1. In Kaggle, select **Create → New Dataset**.
2. Upload `train.csv` and `validation.csv`. Do not upload `test.csv` yet.
3. Set its visibility to **Private**.
4. In your notebook, select **Add Input** and add the dataset.

Then ask Claude to adapt three sections:

| Section | Change | What to verify |
| --- | --- | --- |
| Data | Load your files and convert the three columns to a conversation | Print one example and read it completely |
| Train | Use 60 steps first and epochs later | The chart goes down |
| Save | Turn on GGUF with `q4_k_m` | A file ending in `.gguf` appears |

A useful request is: *"Adapt the data section to my CSV files. Explain each block before you change it, and show me how to verify it."*

> A ClaimShield notebook with these changes is a pending task of stage 1. It will be created after the base model is chosen.

## 5. Run it in the background

When the short run works:

1. Select **Save Version → Save & Run All**.
2. Confirm that the GPU is on in the options.
3. You can close the browser. Kaggle continues working.
4. When it finishes, open the version and look for the files in **Output**.

## 6. Protect your quota

- Turn off the session when you finish. The time counts even if nothing is running.
- Prepare and check the data **without** a GPU. Turn it on only to train.
- Always do a short run before a long one.

## Control Kaggle from the terminal

This is optional. The [Kaggle CLI](https://github.com/Kaggle/kaggle-cli) works on Windows, Mac and Linux and needs Python.

| Command | What it does |
| --- | --- |
| `pip install kaggle` | Installs the tool |
| `kaggle auth login` | Connects your account through the browser |
| `kaggle quota` | Shows the GPU time you have left |
| `kaggle datasets download nudratabbas/denialiq-120k-medical-claims-x12-denial-codes --unzip` | Downloads the practice dataset |
| `kaggle kernels push -p my-notebook --accelerator NvidiaTeslaT4` | Uploads and runs the notebook in the folder `my-notebook` |
| `kaggle kernels status USERNAME/NOTEBOOK` | Shows if it is still running |
| `kaggle kernels logs USERNAME/NOTEBOOK` | Shows its messages |
| `kaggle kernels output USERNAME/NOTEBOOK -p results` | Downloads the results |

Kaggle calls notebooks "kernels" in these commands. To upload one, the folder also needs a small [settings file](https://github.com/Kaggle/kaggle-cli/blob/main/docs/kernels_metadata.md).

---

← [Train with Colab](train-with-colab.md) · [All pages](../README.md) · [Train from the terminal](train-from-terminal.md) →
