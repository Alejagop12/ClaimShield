# Create your accounts

You need three free accounts. Prepare them before the first training.

```mermaid
flowchart LR
    A["Kaggle<br/>Data and GPU"] --> B["Google Colab<br/>GPU"]
    B --> C["Hugging Face<br/>Store the model"]
```

| Account | What it is | What we use it for |
| --- | --- | --- |
| [Kaggle](https://www.kaggle.com) | A data science community with datasets and notebooks | Download the practice dataset and use a weekly GPU quota |
| [Google](https://accounts.google.com) | Your normal Google account | Use Colab, which runs notebooks on Google's computers |
| [Hugging Face](https://huggingface.co) | A website where people share AI models | Download the base model and store ClaimShield |

A **notebook** is a page that mixes text and blocks of code. You run each block with a button and see the result below it.

## Kaggle

1. Go to [kaggle.com](https://www.kaggle.com) and select **Register**. You can use your Google account.
2. Open your profile picture and go to **Settings**.
3. Complete **Phone verification**. Without it, you cannot use the GPU or the internet from your notebooks.
4. Create a new notebook to check that everything works. In its settings, look for **Accelerator** and confirm that a GPU appears.
5. Turn the session off when you finish.

**About the free quota:** it is usually around 30 GPU hours per week, and a session can last up to about 12 hours. Kaggle can change these limits, so check the quota shown in your account. The time counts while the GPU is on, even if you are not training.

## Google Colab

1. Open [colab.research.google.com](https://colab.research.google.com) and sign in.
2. Create a new notebook.
3. In **Runtime → Change runtime type**, choose **T4 GPU**.
4. Select **Connect**. If it connects, your account is ready.
5. In **Runtime**, choose **Disconnect and delete runtime**.

Free Colab [does not guarantee a GPU](https://research.google.com/colaboratory/faq.html) and its limits change with demand. The files in a session are temporary: they disappear when it ends.

## Hugging Face

1. Create an account. Choose the username with care, because it will be part of the address of your model: `username/ClaimShield`.
2. Go to **Settings → Access Tokens**.
3. Create a token with permission to **write**. A **token** is a key that lets a program use your account.
4. Save it in a password manager.
5. If you chose Llama or MedGemma as a base, open the model's page and accept its conditions.

> **Protect your tokens.** Anyone who has one can act as you. Never put it in GitHub, in a public notebook or in a screenshot. If it is exposed, delete it in Settings and create another.

## Which GPU service should I use?

| | Colab | Kaggle |
| --- | --- | --- |
| Best for | Your first training, with a visual tool | Longer or repeated trainings |
| Free GPU | Yes, not guaranteed | Yes, with a weekly quota |
| Works after closing the browser | Not in the free version | Yes, with **Save & Run All** |
| Needs programming | No, with Unsloth Studio | Some cells must be adapted |
| Terminal | Mac and Linux only | Windows, Mac and Linux |

**Start with Colab.** Move to Kaggle when you understand the process or when Colab has no GPU available.

## Checklist

- [ ] Kaggle shows my phone as verified.
- [ ] I can see a GPU in Kaggle and in Colab.
- [ ] My Hugging Face token is saved in a safe place.

---

← [How training works](how-training-works.md) · [All pages](../README.md) · [Train with Colab](train-with-colab.md) →
