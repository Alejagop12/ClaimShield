# Make ClaimShield stand out

The goal is that a person sees ClaimShield for one minute, understands why it matters and wants to support it. That requires a clear idea, and proof that it works.

> **The idea in one sentence:** ClaimShield checks a medical claim before it is sent, shows what may be denied and how to fix it, proves it with public tests, and works on your own computer.

## The problem

In a 2026 survey by Experian Health, most providers said that they recover only [50% to 70% of the revenue from denied claims](https://www.hfma.org/revenue-cycle/state-of-claims-2026-an-uphill-battle-to-reduce-denials/). In the Marketplace plans, insurers denied [15.7% of the in-network claims in 2025](2-data/claim-sources.md#what-real-denials-look-like).

Preventing a denial is better than fighting it.

## What already exists

We looked on December 24, 2026. This is not a complete list.

| Project | What it does | What we can learn |
| --- | --- | --- |
| [Experian AI Advantage](https://www.experian.com/blogs/healthcare/ai-advantage-transforming-claim-denials-management/) | Commercial product that predicts denials from historical payments | The need is real. It is a closed product |
| [ClaimGuard-AI](https://github.com/priyanshshahh/ClaimGuard-AI) | Open project trained with **real** Medicare CERT data. It reports an AUC of 0.735 | It is the closest one and a good reference to beat |
| [ClaimSense](https://github.com/BGVRkReddy18/claimsense), [DenialGuard](https://github.com/vedantdubey2407/denialguard) and others | Open projects that predict denials with **synthetic** claims | A good score with invented claims does not prove much |
| [HICRIC](https://arxiv.org/abs/2508.03718) | Research that predicts the result of appeals with real cases from California and New York | A public test that others can repeat |
| [InsClaimBench](https://arxiv.org/abs/2610.09671) | Research test with synthetic files of car, property and health insurance | A model can get the parts right and the final decision wrong |

**Never say that we are the first or the only one.** Somebody will find another project and stop believing the rest. Our difference is to do these five things **together**.

## Five promises and their proof

A promise without proof is advertising.

| Promise | The proof we must show |
| --- | --- |
| **1. It is tested with real claims** | Results with public claims from the newest years, separate for each source |
| **2. It covers many reasons** | A public [table of the reasons](2-data/denial-reasons.md) that it detects and the ones it does not |
| **3. It explains and proves** | Each reason points to a field or a sentence in the claim |
| **4. It says when it does not know** | It lists what was not checked and sends unclear cases to a person |
| **5. The claim stays with you** | The app works with the internet disconnected |

## Ten improvements

The first five came from the review of the data. The other five are new.

| # | Improvement | Why: the evidence | Where |
| --- | --- | --- | --- |
| 1 | **Cover as many reasons as possible** | 29 reasons cover 95% of the denials in one dataset. [See the map](2-data/denial-reasons.md) | [M-10](https://github.com/Alejagop12/ClaimShield/issues/10) |
| 2 | **Write examples for the reasons that are missing in the data** | DenialIQ has no CO-197, and Revenue Cycle has only 14 rows for missing authorization | [M-10](https://github.com/Alejagop12/ClaimShield/issues/10) |
| 3 | **Use rules for exact checks** | A time limit or two incompatible codes do not need a prediction | [M-10](https://github.com/Alejagop12/ClaimShield/issues/10) |
| 4 | **Test with real claims from new years** | Synthetic scores can be close to 100% because of one column | [M-11](https://github.com/Alejagop12/ClaimShield/issues/11) |
| 5 | **Keep the questions separate** | "Denied", "with an error" and "appeal won" are different answers | [M-10](https://github.com/Alejagop12/ClaimShield/issues/10) |
| 6 | **Train with recent data and repeat every year** | Testing with 2026, the AUC was 0.57 with data from 2012 to 2014, and 0.72 with 2023 to 2025 | [How training works](3-training/how-training-works.md#train-with-recent-data) · [M-11](https://github.com/Alejagop12/ClaimShield/issues/11) |
| 7 | **Learn the differences between payers** | Among 122 large Marketplace insurers, the lowest denied 2.5% of the claims. Half of them were between 12% and 21% | [Test by payer](3-training/test-the-model.md#test-what-the-average-hides) · [M-11](https://github.com/Alejagop12/ClaimShield/issues/11) |
| 8 | **Show proof and admit doubt** | In a quick test, 2.3% of the claims with the lowest risk had an error, and 45.9% of those with the highest. The middle is not clear, so a person must decide | [Proof](1-model/output-report.md#every-reason-needs-its-proof) and [doubt](3-training/test-the-model.md#when-the-model-should-say-i-am-not-sure) · [M-12](https://github.com/Alejagop12/ClaimShield/issues/12), [A-06](https://github.com/Alejagop12/ClaimShield/issues/21) |
| 9 | **Order the work by money, not only by risk** | A 40% risk on $20,000 matters more than 90% on $50. Multiply the risk by the amount | [The app](5-app/what-the-app-does.md#order-the-work-by-money) · [A-11](https://github.com/Alejagop12/ClaimShield/issues/44) |
| 10 | **Learn from the payer's answer** | The app can save, on the computer, if the claim was paid or denied. Then we know if ClaimShield was right | [The app](5-app/what-the-app-does.md#learn-from-the-payers-answer) · [A-12](https://github.com/Alejagop12/ClaimShield/issues/45) |

Improvements 6 and 8 were measured with Medicare CERT, one run each. Improvement 7 uses the Marketplace file for 2025.

## The 60-second demonstration

People support what they can see. This is the scene to build:

```mermaid
flowchart TD
    A["Disconnect the internet"] --> B["Open a claim<br/>for a knee replacement"]
    B --> C["ClaimShield shows: high risk,<br/>$23,649.77, authorization missing"]
    C --> D["Click on the reason:<br/>it shows the empty field"]
    D --> E["Add the authorization"]
    E --> F["Check again:<br/>the risk goes down"]
    F --> G["Show the public results,<br/>including the failures"]
```

The step that convinces is the second check. It shows that ClaimShield does not only predict: it helps to **fix the claim**. The demonstration must use the real model. Never record a simulated result as if it were real.

## A public test that anyone can repeat

This can be the most valuable contribution of the project, even for people who never install the app.

| Publish | Why |
| --- | --- |
| The sources, the years and the steps to prepare them | Another person can build the same test |
| The result for each source and each reason | An average hides the weak parts |
| The result of a simple rule and of other open models | It shows if ClaimShield really helps |
| The mistakes, with examples | It gives confidence and shows where to improve |

To compare with ClaimGuard-AI, use the same rows: it reports the 2024 file, with one result for each service. Our quick measurement of 0.72 used complete claims from 2025 and 2026, so **the two numbers cannot be compared yet**.

## Who can support it, and what they need to see

| Person | They will ask | What we ask them for |
| --- | --- | --- |
| Billing or coding specialist | Does it find problems that I know? | To review answers and suggest reasons |
| Clinic or billing company | Does it save money and protect the data? | To test the app with fictional claims |
| Researcher | Can I repeat the result? | To question the method |
| Developer | Can I use the JSON in my system? | To try it and report problems |
| Investor or institution | What is the proof and who needs it? | A conversation, after the test |

## Before asking for support

- [ ] The model passes the goals written before the test.
- [ ] The results with real claims are public.
- [ ] The demonstration uses the real model and lasts one minute.
- [ ] A billing specialist who is not in the project tried it.
- [ ] The README says what it cannot do.
- [ ] Maria can explain the project in 30 seconds, without technical words.

## Practice your explanation

```text
Today, when a clinic sends a claim:
The problem is:
ClaimShield does this:
We know that it works because:
It still cannot:
I need your help with:
```

> *"Claude, you are the director of a billing company and you do not trust AI. Listen to my explanation and ask me the five hardest questions."*

---

← [All pages](README.md) · [Project plan](project-plan.md) →
