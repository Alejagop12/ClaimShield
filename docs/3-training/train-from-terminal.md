# Train from the terminal

The **terminal** is a window where you write commands instead of using buttons. Google has an official tool, the [Colab CLI](https://github.com/googlecolab/google-colab-cli), to use Colab's GPUs from it.

**Use this path when a notebook already works** and you want to repeat it without doing every step by hand. Your first training is easier in [the browser](train-with-colab.md).

> **It works only on Mac and Linux.** On Windows, use the browser or the [Kaggle commands](train-with-kaggle.md#control-kaggle-from-the-terminal).

```mermaid
flowchart TD
    A["Reserve a GPU"] --> B["Run the notebook"]
    B --> C["Find the model file"]
    C --> D["Download it"]
    D --> E["Turn off the GPU"]
```

## Before you start

- A notebook that you already ran successfully in the browser. In these examples it is called `training.ipynb`.
- Python installed on your computer.
- Your Google account.

## Step by step

**1. Install the tool.** You do this only once.

```bash
pip install google-colab-cli
```

**2. Reserve a computer with a GPU.** The name `claimshield` identifies your session. The first time, a page opens so you can sign in.

```bash
colab new -s claimshield --gpu T4
```

**3. Run the notebook.** With `--timeout 0`, the tool waits as long as necessary. Without it, it stops after 30 seconds without messages, and a training can be silent for longer than that.

```bash
colab exec -s claimshield -f training.ipynb --timeout 0
```

**4. Look for the model.** The list shows the files on the remote computer. Look for the one ending in `.gguf`. If it is inside a folder, add the name of the folder to the command.

```bash
colab ls -s claimshield
```

**5. Download it.** Replace `REMOTE_FILE` with the path you found.

```bash
colab download -s claimshield REMOTE_FILE ClaimShield.gguf
```

**6. Turn off the GPU.** Do not skip this step.

```bash
colab stop -s claimshield
```

**7. Confirm that nothing is still on.**

```bash
colab sessions
```

## Useful commands

| Command | What it does |
| --- | --- |
| `colab status -s claimshield` | Shows the state of your session |
| `colab usage` | Shows your use of compute units |
| `colab url -s claimshield --open` | Opens the session in the browser |
| `colab upload -s claimshield LOCAL REMOTE` | Sends a file to the session |
| `colab log -s claimshield -o history.md` | Saves the history of what happened |
| `colab --help` | Shows all the commands |

## Which GPU can I ask for?

`T4` is the usual one in the free version. `L4`, `A100` and others are faster, but they depend on your plan and use paid units. A small model does not need the most powerful GPU. Start with `T4`.

## Can Claude do this for me?

Yes. Claude can run these commands and explain each one. Ask it to tell you **before** using a paid GPU and to confirm at the end that the session is off.

---

← [Train with Kaggle](train-with-kaggle.md) · [All pages](../README.md) · [Read the charts](read-the-charts.md) →
