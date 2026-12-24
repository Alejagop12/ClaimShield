# Read the charts

During training you will see charts that change live. They tell you if the model is learning. They do not tell you if it is useful: for that, you [test it](test-the-model.md).

## The most important one: loss

The **loss** measures the error. The horizontal line shows the steps and the vertical line shows the size of the error. **Lower is better.**

```text
Loss
 high │●
      │ ●●
      │   ●●
      │     ●●●
      │        ●●●●●●●●●●●●●
  low └────────────────────────  Steps
      Learning fast   Improving little
```

A healthy training goes down quickly at first and then more slowly. Small jumps are normal, because each step uses different claims. Look at the general direction, not at each point.

There is no universal "good number". Compare the loss only between trainings that use the same data and the same base model.

## The second one: validation loss

It appears if you provide validation claims. The model does not learn from them, so they show how it behaves with something new.

```text
Loss
 high │●○
      │ ●●○○
      │    ●●●○○○          ○○○○   ○ validation
      │         ●●●○○○○○○○○
      │             ●●●●●
  low │                  ●●●●●●   ● training
      └────────────────────────  Steps
                     ↑
             It starts memorizing here
```

When training continues to go down and validation goes up, the model is **memorizing**. The best version is near the point where they separate.

## What should I do?

```mermaid
flowchart TD
    A{"Does the training<br/>loss go down?"} -->|No| B["Check the data format<br/>and the learning rate"]
    A -->|Yes| C{"Does the validation<br/>loss also go down?"}
    C -->|"Yes, both"| D["Continue or test the model"]
    C -->|"No, it goes up"| E["Overfitting: use fewer epochs<br/>or more varied examples"]
    C -->|I do not have it| F["Decide with the test results"]
```

| What you see | Likely cause | First thing to try |
| --- | --- | --- |
| It goes down and becomes flat | Normal learning | Test the model |
| It does not move | Wrong columns, or the learning rate is too low | Check the dataset preview |
| It jumps strongly | The learning rate is too high | Change `2e-4` to `1e-4` |
| It suddenly goes up very high, or shows `NaN` | The calculation became unstable | Stop and reduce the learning rate |
| It is almost zero after a few steps | Repeated examples, or the answer is in the input | Look for [data leakage](../2-data/design-the-examples.md#seven-rules) |
| Validation goes up | Memorization | Fewer epochs |

## The other charts

| Chart | What it shows | What is normal |
| --- | --- | --- |
| **Learning rate** | The size of the adjustments | It rises for a few steps and then goes down. This is planned |
| **Gradient norm** | The strength of the correction in each step | It moves up and down. Pay attention to very large peaks |
| **GPU memory (VRAM)** | The space in use | It is high but does not reach the limit |
| **GPU utilization** | How busy the GPU is | High during training |

## An example

> *Training loss went from 1.80 to 0.35. Validation went from 1.75 to 0.60 at step 90 and then rose to 0.82 at step 180.*

The numbers are invented. What do they tell us? The model improved until about step 90 and then began to memorize. The next experiment should be shorter, or have more variety. Continuing with the same data would probably make it worse.

## Practice with Claude

Give Claude a screenshot of your chart and say: *"First ask me what I see. Then tell me if I am right."* Explaining it yourself is the best way to learn.

---

← [Train from the terminal](train-from-terminal.md) · [All pages](../README.md) · [Test the model](test-the-model.md) →
