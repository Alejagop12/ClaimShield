# Glossary

## Claims

| Word | Meaning |
| --- | --- |
| **Appeal** | A formal request for the payer to review a denial |
| **CARC** | Claim Adjustment Reason Code. The number that explains why a payment was changed or denied, such as 197 |
| **Claim** | The request for payment that a provider sends to a payer |
| **CO** | Contractual Obligation. The group before the number in CO-197. In general, the patient is not billed for that amount |
| **CPT** | Codes that identify medical procedures. They belong to the American Medical Association |
| **Denial** | The payer's decision not to pay a claim or a service |
| **ICD-10** | Codes that identify diagnoses |
| **Modifier** | Two characters that add information to a procedure |
| **NPI** | The number that identifies a healthcare provider in the United States |
| **Payer** | The insurer or program that pays |
| **PHI** | Protected Health Information: health data that can be linked to a person |
| **Prior authorization** | The payer's approval before a service |

## Models and training

| Word | Meaning |
| --- | --- |
| **Adapter** | The small group of weights trained with LoRA |
| **Base model** | The model we start from |
| **Batch** | The examples processed at the same time |
| **Boosting** | Building many small trees, where each one corrects mistakes of the previous ones |
| **Calibration** | Adjusting the percentages so they match reality |
| **CatBoost** | A tree model that works well with categories |
| **Checkpoint** | A saved copy during training |
| **Data leakage** | When the input reveals the answer |
| **AUC** | How often the model gives a higher risk to the claim that has the problem. 0.50 is a coin toss and 1.00 is perfect |
| **CERT** | The Medicare program that reviews a sample of claims to find payment errors |
| **Dataset** | A collection of examples |
| **Epoch** | A complete pass through the examples |
| **Fine-tuning** | Training an existing model for a specific task |
| **GGUF** | The file format used by Ollama and LM Studio |
| **GPU** | A processor that does many calculations at once |
| **Inference** | Using a trained model to get an answer |
| **Learning rate** | How much the weights change in each step |
| **LoRA / QLoRA** | Methods to train a small group of weights. QLoRA also compresses the frozen model |
| **Loss** | The measure of the error during training |
| **Overfitting** | Memorizing the examples instead of learning |
| **Precision** | The part of the alerts that are correct |
| **Prompt** | The text we send to the model |
| **Quantization** | Storing the weights with fewer bits to save space |
| **Recall** | The part of the real denials that the model finds |
| **SHAP** | A method to measure how much each column influenced a prediction |
| **Step** | One adjustment of the weights |
| **Table model** | A model that learns from columns instead of text |
| **Token** | A small piece of text |
| **VRAM** | The memory of the GPU |
| **Weights** | The numbers that define how a model answers |

## Programming

| Word | Meaning |
| --- | --- |
| **API** | A way for one program to ask another for something |
| **Commit** | A saved change in Git, with an author and a message |
| **CSV** | A simple table saved as text |
| **Hash** | A short code calculated from some content. If the content changes, the hash changes |
| **JSON** | A text format with field names and values |
| **Localhost** | Your own computer |
| **Notebook** | A page with text and code that runs in blocks |
| **Repository** | The folder of the project with its history |
| **Terminal** | A window to write commands |
| **Token (access)** | A key that lets a program use your account. It is not the same as a text token |
