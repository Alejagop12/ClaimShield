# How the app is built

This page explains the parts of the app and the order to build them. It is a plan: the work begins after the model passes [its test](../3-training/test-the-model.md).

## The parts

```mermaid
flowchart TD
    A["Screen<br/>What the person sees"] --> B["Claim reader<br/>Checks the format and the minimum data"]
    B --> C["Payer rules<br/>Checks facts"]
    B --> D["Model connection<br/>Asks ClaimShield through Ollama"]
    C --> E["Report builder<br/>Joins both answers"]
    D --> E
    E --> F["Report check<br/>All fields present and valid?"]
    F -->|Yes| G["Show the result"]
    F -->|No| H["Show a clear error"]
```

| Part | Its job | Example |
| --- | --- | --- |
| **Screen** | Shows information and receives clicks | The **Check claim** button |
| **Claim reader** | Converts the text into fields and detects missing data | "The payer is missing" |
| **Payer rules** | Checks what can be known with certainty | "Authorization is required and the number is empty" |
| **Model connection** | Sends the question and receives the short answer | "Denied, CO-197" |
| **Report builder** | Joins everything and calculates the rest | Percentage, date and hash |
| **Report check** | Confirms that nothing is missing | "`risk_level` must be low, medium or high" |

**Why separate the parts?** If the payer changes a rule, we change only the rules. If you train a better model, we change only the model. It is the same principle as separating the steps of a process, so a change in one does not break the others.

## What happens when you select "Check claim"

```mermaid
sequenceDiagram
    actor P as Person
    participant A as App
    participant R as Rules
    participant O as Ollama and ClaimShield
    P->>A: Check claim
    A->>A: Read and validate the data
    A->>R: Which rules apply?
    R-->>A: Fields to correct and time limits
    A->>O: Claim and instruction
    O-->>A: Short answer and probabilities
    A->>A: Build and check the report
    A-->>P: Summary and JSON
```

Everything happens on the same computer. Ollama receives questions at a local address, `http://localhost:11434`. **Localhost** means "this computer".

If Maria chooses a table model such as CatBoost, it runs **inside the app** and does not need Ollama. If she chooses both families, the app asks both and joins their answers.

## The payer rules

Rules do not need AI. They can start as a table that you can read and correct:

| Payer | Procedure | Requires authorization | Days to submit | Days to appeal | Source | Checked on |
| --- | --- | --- | --- | --- | --- | --- |
| Example HMO | 27447 | Yes | 180 | 180 | Payer manual, page 12 | 2026-12-24 |

*Invented values.* The **source** and the **date** are necessary: a rule without them cannot be trusted, because payers change their policies.

**Payers are different.** The same procedure can need authorization with one payer and not with another. Exact differences go in this table. The model learns only the patterns that no written rule explains.

**What if the rule and the model disagree?** The app shows both, sets `requires_human` to `true` and explains the reason. It does not hide the conflict.

## Which technology?

This decision is not made yet. It should also be debated with Claude when stage 2 begins.

| Option | What it is | For | Against |
| --- | --- | --- | --- |
| [Electron](https://www.electronjs.org) | Apps made with web technology. It includes its own browser | One main language, a large community and many examples | Larger installer and more memory |
| [Tauri](https://tauri.app) | Apps made with web technology that use the system's browser | Smaller installer | Part of the work uses Rust, another language to learn |
| [Flutter](https://flutter.dev/multi-platform/desktop) | Google's tool for apps on several systems | The same project can later reach phones | It uses Dart, and its look is not based on web pages |

A useful detail for the debate: the model uses about 1 to 5 GB. Compared with that, saving 100 MB in the installer may matter less than having a simple project to learn from.

## The order of work

Each stage gives you something you can open and test.

```mermaid
flowchart TD
    A["1. Screens with a fixed example"] --> B["2. Read a real JSON file"]
    B --> C["3. Connect ClaimShield"]
    C --> D["4. Add the payer rules"]
    D --> E["5. Build the complete report"]
    E --> F["6. Prepare the model automatically"]
    F --> G["7. Create the Windows and Mac installers"]
    G --> H["8. Test with people"]
```

| Step | What you will learn | It is finished when |
| --- | --- | --- |
| 1. Screens | How an interface is made | You can move between screens with invented data |
| 2. Read files | What it means to validate data | An incomplete claim shows a clear message |
| 3. Connect the model | What an API is | The answer appears in the app |
| 4. Rules | The difference between a rule and a prediction | An empty authorization is always detected |
| 5. Report | How to join several sources | The JSON has all the fields |
| 6. Preparation | How to manage large downloads | A new computer can prepare itself |
| 7. Installers | How software is distributed | It opens on Windows and Mac |
| 8. Test with people | How to observe a user | Somebody completes the task without help |

An **API** is a way for one program to ask another for something. Here, the app asks Ollama.

## Create the installers

| | Windows | Mac |
| --- | --- | --- |
| File | `.exe` or `.msi` | `.dmg` |
| Where to build it | A Windows computer | A Mac computer |
| Signature | Without one, Windows can show a warning | Without Apple's signature and review, the system can block the app |
| Cost | Signing certificates or services have a price | Apple's program costs [99 USD a year](https://developer.apple.com/programs/whats-included/) |

A **digital signature** proves who made the app and that nobody changed it. You do not need to pay for it to learn or to test on your own computer. You will need it to share the app with the public.

## Tests

| Test | Example |
| --- | --- |
| A normal claim | It shows low risk and `submit_as_is` |
| Missing authorization | It shows the correct field and action |
| Incomplete claim | It asks for the data and does not call the model |
| Model turned off | It explains how to start it |
| Strange answer from the model | It shows an error, not an invented result |
| Same claim twice | It has the same `input_hash` |
| A reason without proof | It is not shown as a fact, and the claim goes to a person |
| Internet disconnected | It continues working |

## How to work with Claude

Ask for one step at a time. For example:

> *"Let's do step 1. Before writing code, explain which files you will create and what each one is for. When you finish, tell me how to open it and ask me to explain one part back to you."*

The [project rules](../../CLAUDE.md) already ask Claude to work this way.

---

← [What the app does](what-the-app-does.md) · [All pages](../README.md) · [Appeal letter model](../6-appeal-letter/notes.md) →
