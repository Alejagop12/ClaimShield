# LM Studio and Ollama

> This page is for **language models**. A table model such as CatBoost does not work in these programs: it runs inside the app.

Both programs run ClaimShield on your computer. After the download, they do not need to send the claim to the internet.

| | LM Studio | Ollama |
| --- | --- | --- |
| What it is like | A chat program with windows and buttons | A service that works in the background and with commands |
| Best for | Trying the model by hand | Connecting the model to an app or an automation |
| We use it for | Your first tests | The ClaimShield app |

```mermaid
flowchart LR
    A["ClaimShield.gguf"] --> B["LM Studio<br/>Try it"]
    A --> C["Ollama<br/>Connect it"]
```

## Before you start

- The `.gguf` file you [exported](../3-training/train-with-colab.md#6-export-the-model).
- Free memory. The computer needs more than the size of the file: the model, the claim and the system all use memory.
- **Ollama** needs Windows 10 22H2 or newer, or macOS 14 or newer.

## Option 1: LM Studio

1. Install [LM Studio](https://lmstudio.ai) and open it once.
2. Download `ClaimShield.gguf` from Hugging Face.
3. Open a terminal in the folder with the file and write:

```bash
lms import ClaimShield.gguf
```

4. Answer the questions it shows.
5. Open a new chat and select the model.
6. In the settings, set the **temperature** to `0`.
7. Write the [question](#ask-the-model).

## Option 2: Ollama

1. Install [Ollama](https://ollama.com).
2. Create a folder and put `ClaimShield.gguf` in it.
3. In the same folder, create a text file called `Modelfile`, with no extension. It tells Ollama which file to use:

```text
FROM ./ClaimShield.gguf
PARAMETER temperature 0
```

4. Open a terminal in that folder. Register the model:

```bash
ollama create claimshield
```

5. Start it:

```bash
ollama run claimshield
```

6. Write the question. To exit, write `/bye`.

**What is temperature?** It controls how much variety there is in the answers. A high value is useful for creative writing. For claims we want answers that are as stable as possible, so we use `0`.

## Ask the model

Use **exactly** the same instruction as in training:

```text
Review this medical claim before submission. Will the payer deny it? Answer only with JSON.

payer: Commercial HMO | specialty: Orthopedic Surgery | procedure: 27447 | modifier: none | diagnosis: M17.11 | prior auth required: yes | prior auth obtained: no | documents: prior_auth_approval = no, clinical_notes = no, physician_order = unknown | amount: 23649.77 USD
```

It should return the short answer it learned:

```json
{"expected_outcome":"denied","probable_codes":["CO-197"],"key_factors":["no prior authorization"],"missing_evidence":["prior authorization approval","clinical notes","physician order"],"recommended_action":"request_prior_auth"}
```

This is the expected format, not a real result. The ClaimShield app will use this answer to create the [complete report](../1-model/output-report.md).

## Make sure it always returns JSON

Both programs can force the answer to follow a structure: [Ollama](https://docs.ollama.com/capabilities/structured-outputs) and [LM Studio](https://lmstudio.ai/docs/developer/openai-compat/structured-output). The app will use this option.

It guarantees that the **format** is correct. It does not guarantee that the **content** is true. A perfect JSON can contain a wrong code.

## The answers are different from the ones in training

Check in this order:

1. Is the instruction exactly the same?
2. Is the temperature `0`?
3. Do the fields have the same names and the same order?
4. Is the **chat format** correct? Each model has its own way of marking who is speaking. If it was lost in the export, the answers are strange or do not stop. See [Unsloth's guide](https://unsloth.ai/docs/basics/inference-and-deployment/saving-to-ollama).
5. Is the compression too strong? Compare with a `Q8_0` version, which is larger and keeps more detail.

---

← [Test the model](../3-training/test-the-model.md) · [All pages](../README.md) · [Publish the model](publish-the-model.md) →
