"""Practice training (story M-06): predict if a claim is denied with CatBoost.

Usage: python training/train_catboost.py with
       python training/train_catboost.py without
Add --reuse to measure the saved model again without training it.
"with" and "without" refer to the column documentation_completeness.
The test group is never used here. It is kept for the final comparison (M-09).
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from catboost import CatBoostClassifier, Pool
from sklearn.metrics import precision_recall_curve, roc_auc_score

DATA = Path(__file__).resolve().parent.parent / "data"
MIN_RECALL, MIN_PRECISION = 0.80, 0.50  # Goals written before training

# Everything the model may see. Answers and identifiers are left out on purpose.
CATEGORIES = [
    "payer_type", "provider_specialty", "place_of_service_code", "cpt_code", "modifier",
    "primary_icd10_dx", "claim_quarter", "prior_auth_required", "prior_auth_obtained",
]
NUMBERS = ["claim_year", "secondary_dx_count", "claim_amount_usd"]


def measure(y, alert):
    hits = int((alert & y).sum())
    return {"alerts": int(alert.sum()), "correct_alerts": hits,
            "missed_denials": int(y.sum()) - hits,
            "recall": round(hits / y.sum(), 4),
            "precision": round(hits / max(alert.sum(), 1), 4)}


def main(version, reuse):
    # 1. Join each claim with its group, and keep only paid and denied claims
    claims = pd.read_csv(DATA / "claims_main.csv", low_memory=False)
    split = pd.read_csv(DATA / "train_test_split.csv", usecols=["claim_id", "split"])
    table = claims.merge(split, on="claim_id", validate="1:1")
    table = table[table.outcome.isin(["paid", "denied"])]

    # 2. Choose the columns. An empty category is information, so it gets a name
    numbers = NUMBERS + (["documentation_completeness"] if version == "with" else [])
    columns = CATEGORIES + numbers
    table[CATEGORIES] = table[CATEGORIES].astype(object).where(table[CATEGORIES].notna(), "missing").astype(str)
    pools, answers = {}, {}
    for group in ("train", "val"):
        rows = table[table.split == group]
        answers[group] = (rows.outcome == "denied").to_numpy()
        pools[group] = Pool(rows[columns], answers[group].astype(int), cat_features=CATEGORIES)

    # 3. Train. It stops when the validation claims no longer improve
    model = CatBoostClassifier(iterations=1000, eval_metric="Logloss", random_seed=42,
                               thread_count=4, verbose=False, allow_writing_files=False)
    model_file = DATA / f"catboost_{version}.cbm"
    if reuse:
        model.load_model(str(model_file))
    else:
        model.fit(pools["train"], eval_set=pools["val"], early_stopping_rounds=50)
        model.save_model(str(model_file))

    # 4. Measure with validation claims
    y = answers["val"]
    score = model.predict_proba(pools["val"])[:, 1]
    precision, recall, limits = precision_recall_curve(y, score)
    best = int(np.where(recall[:-1] >= MIN_RECALL)[0][-1])  # Highest limit that reaches the recall goal
    at_goal = measure(y, score >= limits[best])
    importance = sorted(zip(columns, model.get_feature_importance()), key=lambda x: -x[1])
    result = {
        "version": version, "trees": model.tree_count_, "auc": round(roc_auc_score(y, score), 4),
        "limit_0.5": measure(y, score >= 0.5),
        "limit_for_recall_goal": {"limit": round(float(limits[best]), 4), **at_goal},
        "goals_met": bool(at_goal["recall"] >= MIN_RECALL and at_goal["precision"] >= MIN_PRECISION),
        "importance": {name: round(float(value), 1) for name, value in importance},
    }
    (DATA / f"result_{version}.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    options = sys.argv[1:]
    if not options or options[0] not in ("with", "without") or options[1:] not in ([], ["--reuse"]):
        sys.exit(__doc__)
    main(options[0], reuse="--reuse" in options)
