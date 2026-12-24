# What the app does

The ClaimShield app is for a person in billing who wants to check a claim before sending it. They do not need to know anything about models, terminals or JSON.

It will work on **Windows and Mac**. **The first version has no username and no password:** you open it and use it.

> This page describes the design. The app is [stage 2](../../README.md#roadmap) and begins when the model passes its test.

## The path of a claim

```mermaid
flowchart TD
    A["Open the app"] --> B{"Is the model ready?"}
    B -->|No| C["Show how to install it"]
    C --> B
    B -->|Yes| D["Paste a claim or open a file"]
    D --> E{"Is the minimum<br/>data present?"}
    E -->|No| F["Show which fields are missing"]
    F --> D
    E -->|Yes| G["Check the claim"]
    G --> H["Show the summary and the JSON"]
    H --> I{"Needs a person?"}
    I -->|Yes| J["Highlight the reason for the review"]
    I -->|No| K["Copy or save the result"]
    J --> K
```

## Screen 1: prepare

It appears the first time, or when something is missing.

```text
┌──────────────────────────────────────────────────────────────┐
│  ClaimShield                                                 │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│   Let's prepare your computer                                │
│                                                              │
│   ✓  Ollama is installed                                     │
│   ●  ClaimShield model            Downloading  1.2 of 2.5 GB │
│   ○  Quick test                                              │
│                                                              │
│   You need the internet only for this step.                  │
│                                                              │
│                                               [ Cancel ]     │
└──────────────────────────────────────────────────────────────┘
```

## Screen 2: enter a claim

```text
┌──────────────────────────────────────────────────────────────┐
│  ClaimShield                                  ● Model ready  │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│   Check a claim before you send it                           │
│                                                              │
│  ┌────────────────────────────────────────────────────────┐  │
│  │ {                                                      │  │
│  │   "claim_id": "CLM-000123",                            │  │
│  │   "payer_type": "Commercial_HMO",                      │  │
│  │   "prior_auth_required": true,                         │  │
│  │   "prior_auth_obtained": false                         │  │
│  │ }                                                      │  │
│  └────────────────────────────────────────────────────────┘  │
│                                                              │
│   [ Open file ]    [ Use an example ]      [ Check claim ]   │
│                                                              │
│   Your claim stays on this computer.                         │
└──────────────────────────────────────────────────────────────┘
```

**Use an example** loads a synthetic claim, so a new person can try the app without looking for data.

## Screen 3: see the result

```text
┌──────────────────────────────────────────────────────────────┐
│  ← New claim                                    CLM-000123   │
├────────────────────────────┬─────────────────────────────────┤
│  HIGH RISK                 │  JSON                  [ Copy ] │
│  82.4%                     │  {                              │
│  $23,649.77 at risk        │    "claim_id": "CLM-000123",    │
│                            │    "denial_probability": 82.4,  │
│  DO THIS FIRST             │    "risk_level": "high",        │
│  Request prior             │    "probable_codes": [          │
│  authorization             │      {                          │
│                            │        "code": "CO-197",        │
│  LIKELY CODES              │        "probability": 0.64      │
│  CO-197  ████████░░░  64%  │      },                         │
│  CO-16   ███░░░░░░░░  21%  │      ...                        │
│                            │    ],                           │
│  FIELD TO CORRECT          │    "requires_human": true,      │
│  prior_auth_number: empty  │    ...                          │
│                            │  }                              │
│  MISSING DOCUMENTS         │                                 │
│  · Authorization approval  │                                 │
│  · Clinical notes          │                                 │
│                            │                                 │
│  ⚠ A person should review  │                   [ Save JSON ] │
└────────────────────────────┴─────────────────────────────────┘
```

- **Left, for people:** risk, money, next step, reasons and documents.
- **Right, for systems:** the [complete JSON](../1-model/output-report.md), ready to copy or save.

The first thing a person should see is **what to do**, not a technical score. Risk must also be written in words, not shown only with a color.

## What each part contains

| Part | Fields from the report |
| --- | --- |
| Header | `claim_id`, `risk_level`, `denial_probability`, `amount_at_risk`, `currency` |
| Next step | `recommended_action`, `requires_appeal_letter` |
| Codes | `probable_codes` |
| Reasons | `key_factors`, `top_explanations` |
| Corrections | `fields_to_correct`, `missing_evidence` |
| Dates | `appeal_window_days`, `appeal_deadline` |
| Review | `requires_human`, `review_status`, `model_confidence`, `uncertainty` |
| Details | `payer_id`, `rule_segment`, `input_hash`, `evaluated_at`, `model_version` |

## Messages when something fails

A good message says what happened and what to do.

| Situation | Message |
| --- | --- |
| Ollama is not installed | "ClaimShield needs Ollama to work on your computer. Install it and then select Try again." |
| The model is missing | "The ClaimShield model is not installed yet. Download it now? It uses about 2.5 GB." |
| The text is not valid | "We could not read this claim. Check line 4: a comma may be missing." |
| Data is missing | "Add the payer and the procedure to check this claim." |
| The model gives an invalid answer | "The result could not be read. Your claim was not changed. Try again." |
| Not enough memory | "There is not enough free memory. Close other programs and try again." |

The app must never fill in a missing result with an invented one.

## The first version

| Included | For later | Reason to wait |
| --- | --- | --- |
| Paste text or open a JSON file | PDF and scanned claims | Reading documents is a different problem |
| One claim at a time | A complete folder | First we must trust one result |
| Summary and JSON | Dashboards | They need stored data |
| Copy and save | Automatic history | It would store private data |
| No login | Users and roles | They are needed when a team shares the app |
| English | Other languages | First we define the content |

## What it means to have no login

It makes the app simple, but it has consequences:

- Anyone who can use the computer can open the app. Protect the computer with a password and disk encryption.
- The app cannot know **who** approved a claim. That is why version 1 shows that a review is needed, but does not record an approval.
- It must not save claims without asking.
- Before sharing it with a team or saving a history, we must add users.

## How we know it is finished

- [ ] It installs and opens on Windows and Mac.
- [ ] It does not ask for a username or password.
- [ ] After preparation, it works with the internet disconnected.
- [ ] The example shows a complete result.
- [ ] The JSON contains all the fields in the report.
- [ ] Every situation in the messages table was tested.
- [ ] It can be used with only the keyboard and with large text.
- [ ] A person from billing can use it without help.

The last point is the most important one. Give the app to somebody, do not explain anything, and watch.

---

← [Publish the model](../4-run-locally/publish-the-model.md) · [All pages](../README.md) · [How the app is built](how-the-app-is-built.md) →
