# Publish the model

When ClaimShield passes [your test](../3-training/test-the-model.md), you can share it on Hugging Face. Other people will then use it from Ollama or LM Studio.

```mermaid
flowchart TD
    A["The test meets your goals"] --> B["Read the license of the base"]
    B --> C["Upload the files as private"]
    C --> D["Write the model card"]
    D --> E["Download it and try it<br/>on another computer"]
    E --> F["Make it public"]
```

## Which files to upload

| File | For whom |
| --- | --- |
| GGUF, `Q4_K_M` | Most users |
| GGUF, `Q8_0` | Users with more memory who want less compression |
| LoRA adapter | People who want to study or continue the training |
| Model card | Everybody |

Model files do not go to GitHub. They are too large. GitHub keeps the documentation and the code, and Hugging Face keeps the model.

## The model card

The **model card** is the README of a model. It must say, at the beginning:

> **ClaimShield 1.0** is fine-tuned from **[base model]**.

Hugging Face also has a field called `base_model`, which creates a visible link to the original.

| Section | What to write |
| --- | --- |
| What it does | Estimates denial risk before a claim is sent |
| Base model | Its name, link and license |
| What it is not for | Automatic decisions, medical advice, or a guarantee of payment |
| Data | Every [source](../2-data/claim-sources.md) used, its license, and if it is real or synthetic |
| Training | Method, number of examples, epochs and date |
| Results | Your measures, the comparison and the number of test claims |
| Known problems | Payers, codes or situations where it fails |
| How to use it | The exact instruction and an example |
| Authors | Maria Alejandra Gómez Piedrahita and Juan Manuel Castillo Pinto |

Writing the known problems does not make the model look worse. It shows that you understand it.

## Licenses

There are three different licenses. Do not mix them:

| What | License |
| --- | --- |
| The code and documentation of this repository | Apache 2.0 |
| The base model | The one of the [candidate you choose](../1-model/choose-the-model.md#the-20-options) |
| The data | The one of each source. The practice dataset uses CC BY-SA 4.0 |

Some base licenses add conditions to the name or the use. Llama 3.2, for example, requires the published name to begin with "Llama". MedGemma prohibits automated decisions in healthcare and insurance and asks us to pass its terms on to the users.

## How people will use it

When it is public, Ollama will be able to download it directly from Hugging Face. In LM Studio, people will search for it by name. We will add the exact commands to the README after testing them with the published file.

## Checklist

- [ ] The base model is clearly named.
- [ ] I read its license and I follow its conditions.
- [ ] The results come from my test and include the mistakes.
- [ ] There is no private patient data, tokens or private paths.
- [ ] I downloaded the published file and it works.
- [ ] The authors are only Maria and Juan.

---

← [LM Studio and Ollama](lm-studio-and-ollama.md) · [All pages](../README.md) · [What the app does](../5-app/what-the-app-does.md) →
