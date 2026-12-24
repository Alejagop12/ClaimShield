# Cover every denial reason we can

ClaimShield must recognize **as many denial reasons as possible**. The examples in this repository often use CO-197, missing authorization, because it is easy to understand. It is only the first example, not the goal.

## How many reasons exist?

The [official X12 list](https://x12.org/codes/claim-adjustment-reason-codes) had 298 active reason codes when we counted them on December 24, 2026. Not all of them are denials: some only explain a price difference.

A few reasons cause most of the denials. We counted 2,263 denial records in the [Revenue Cycle dataset](claim-sources.md):

| If ClaimShield knows | It covers |
| --- | --- |
| The 6 most frequent reasons | 50% of the denials |
| The 14 most frequent | 80% |
| The 21 most frequent | 90% |
| **The 29 most frequent** | **95%** |
| All 57 in that dataset | 100% |

These numbers come from one billing dataset whose origin is not confirmed. They help us to decide the order of the work. Other clinics and payers will have a different order.

**Our goal:** begin with the frequent reasons, reach 95%, and continue with the rest.

## The map of reasons

| Group | Codes | Part of those denials | What is needed to detect it |
| --- | --- | --- | --- |
| Missing or incorrect information | 16, 206, 207, 208 | 21.3% | The claim |
| Service not covered | 49, 96, 167, 204, 272 | 16.2% | Coverage rules |
| Services that cannot be billed together | 59, 97, 231, 234, 236, B15 | 13.3% | [NCCI rules](claim-sources.md) |
| Another payer is responsible | 22, 23, 109 | 8.7% | Information about other insurance |
| Duplicate or already paid | 18, B13 | 8.3% | Previous claims |
| Contract and price | 24, 45, 246, 256 | 6.9% | The contract |
| Documents not received | 163, 226, 227, 250, 251, 252 | 5.7% | The claim and its documents |
| Provider not eligible | 170, 183, 185, 242, B7 | 5.6% | Provider records |
| Patient not covered or not identified | 26, 27, 31, 200 | 4.4% | An eligibility check |
| Medical necessity or experimental | 50, 55, 150 | 2.7% | Diagnosis, notes and coverage rules |
| Limits and frequency | 35, 119, 151, 273, B14 | 2.4% | Rules and previous claims |
| Codes that do not match | 4 to 11, 146, 181, 182, 199 | 2.2% | The claim and code lists |
| Authorization or referral | 39, 197, 198, 284, 288, 296 | 0.8% | The claim and the payer's rules |
| Sent too late | 29 | 0% | Dates and the payer's limit |
| Others | | 1.4% | |

**Do not remove a group because its number is small here.** Authorization is 0.8% in this dataset and [10.8% in the Marketplace plans](claim-sources.md#what-real-denials-look-like). Each source sees a different part of reality.

## Why can we not promise 100%?

Some reasons **cannot be seen in the claim**. If the patient's insurance ended yesterday, no model can know it by reading the claim. Somebody must check it.

```mermaid
flowchart TD
    A["A denial reason"] --> B{"Can it be seen<br/>in the claim?"}
    B -->|Yes| C{"Is there an<br/>exact rule?"}
    C -->|Yes| D["A rule detects it"]
    C -->|No| E["The model estimates it"]
    B -->|No| F{"Do we have the<br/>missing information?"}
    F -->|Yes| C
    F -->|No| G["Say: not checked,<br/>and what is needed"]
```

This gives ClaimShield three honest answers for each reason:

| Answer | Example |
| --- | --- |
| **Problem found** | The authorization is missing |
| **Checked, no problem** | The procedures can be billed together |
| **Not checked** | Coverage was not verified. Check the patient's eligibility |

The third answer is as important as the others. A tool that stays silent makes people believe that everything is correct.

> **To decide in story M-04:** the [current report](../1-model/output-report.md) has no field for the reasons that were not checked. Maria and Juan can decide if they add one.

## The order of the work

| Step | Groups | Why now |
| --- | --- | --- |
| **1** | Information, codes, services billed together, authorization, late claims, documents, medical necessity | They can be studied with the claim and official or payer rules |
| **2** | Not covered, limits, duplicates | They also need coverage rules or previous claims |
| **3** | Coverage, another payer, provider, contract | They need information that is outside the claim |

## When is a reason "covered"?

Writing a code in a list is not covering it. We propose these conditions:

- [ ] It has examples in training, with claims that have the problem and similar claims that do not.
- [ ] It has at least 20 cases in the test.
- [ ] We publish how many it found and how many false alarms it produced.
- [ ] A person who knows billing reviewed the answers.

Publish the progress, even when it is low:

| Group | Examples | Test cases | Found | False alarms | Covered? |
| --- | --- | --- | --- | --- | --- |
| Missing or incorrect information | | | | | Not yet |
| | | | | | |

## Debate it with Claude

> *"Choose one group from the map. Give me three claims: one with the problem, one without it, and one where it cannot be known. I will say which is which."*

---

← [Two real cases](two-real-cases.md) · [All pages](../README.md) · [Design the examples](design-the-examples.md) →
