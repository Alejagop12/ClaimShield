# Common problems

Find what you see on the screen. If it is not here, copy the complete message and ask Claude: *"Explain what this error means before you fix it."*

## Accounts and GPU

| Problem | Cause | What to do |
| --- | --- | --- |
| Kaggle does not let me choose a GPU | The phone is not verified | Complete the [verification](3-training/accounts.md#kaggle) |
| Kaggle cannot download the model | Internet is off in the notebook | Turn it on in the settings |
| Colab says there is no GPU | High demand or your limit was reached | Try later or use Kaggle |
| Colab closed and I lost the files | Its storage is temporary | Repeat it and send the result to Hugging Face at the end |
| The base model asks for permission | It has special conditions | Accept them on its page and use your token |

## Data

| Problem | Cause | What to do |
| --- | --- | --- |
| The columns are not detected | They have other names | Use `instruction`, `input` and `output` |
| The JSON is divided into several columns | The CSV was not exported correctly | Export it again and check that text with commas is inside quotes |
| Strange characters appear | Wrong text encoding | Export as CSV UTF-8 |
| The preview cuts the answer | The context is too short | Increase the context length or shorten the claim |

## Training

| Problem | Cause | What to do |
| --- | --- | --- |
| `CUDA out of memory` | The GPU has no space | Batch size `2` and accumulation `16`. Then try context `1024` |
| The loss does not go down | Data format or learning rate | [Read the charts](3-training/read-the-charts.md#what-should-i-do) |
| The loss shows `NaN` | The calculation became unstable | Reduce the learning rate and check for empty rows |
| It is much slower than expected | It may be using the CPU | Confirm that the GPU is on |

## Answers

| Problem | Cause | What to do |
| --- | --- | --- |
| It always says "denied" | There are few paid claims | Balance the examples |
| It writes text around the JSON | It appears in the examples, or the format is not enforced | Clean the outputs and use structured output |
| It writes its reasoning first | The base has a thinking mode | Turn that mode off |
| It never stops writing | The chat format is wrong | See [LM Studio and Ollama](4-run-locally/lm-studio-and-ollama.md#the-answers-are-different-from-the-ones-in-training) |
| The test is almost perfect | Data leakage or repeated claims | Check the [examples](2-data/design-the-examples.md#seven-rules) |
| It is very slow on my computer | Not enough memory | Close programs or consider a smaller base |

## Git and GitHub

| Problem | Cause | What to do |
| --- | --- | --- |
| The terminal does not recognize `git` | Git is not installed, or VS Code was open during the installation | Install [Git](https://git-scm.com/downloads), then close VS Code completely and open it again |
| An AI tool appears as co-author | A tool added a credit line to the commit | Do not send it. Ask Claude to remove the line and follow [Rule 0](../CLAUDE.md) |
| GitHub rejects a large file | Model files are too big | Publish them on Hugging Face |
| I put a token in a file | It was saved by mistake | Delete the token in the service immediately and create another. Deleting the file is not enough |
