"""Practice training (story M-06): predict the denial code with CatBoost.

It learns only from denied claims, because paid claims have no code.
Usage: python training/train_code_model.py
The test group is never used here. It is kept for the final comparison (M-09).
"""
import json

import numpy as np
import pandas as pd
from catboost import CatBoostClassifier, Pool

from train_catboost import CATEGORIES, DATA, NUMBERS

COLUMNS = CATEGORIES + NUMBERS  # Without documentation_completeness

# 1. Keep only denied claims, with their group
claims = pd.read_csv(DATA / "claims_main.csv", low_memory=False)
split = pd.read_csv(DATA / "train_test_split.csv", usecols=["claim_id", "split"])
table = claims.merge(split, on="claim_id", validate="1:1")
table = table[table.outcome == "denied"]
table[CATEGORIES] = table[CATEGORIES].astype(object).where(table[CATEGORIES].notna(), "missing").astype(str)
train, val = table[table.split == "train"], table[table.split == "val"]
print("Denied claims without a code:", int(table.denial_reason_code.isna().sum()))
print("Codes in training:\n" + train.denial_reason_code.value_counts(normalize=True).round(3).to_string())
print("Codes in each category:\n" + train.groupby("denial_category").denial_reason_code.unique().to_string())

# 2. Train one model that gives a probability to each code
model = CatBoostClassifier(loss_function="MultiClass", iterations=400, learning_rate=0.1, depth=5,
                           random_seed=42, thread_count=6, verbose=False, allow_writing_files=False)
model.fit(Pool(train[COLUMNS], train.denial_reason_code, cat_features=CATEGORIES),
          eval_set=Pool(val[COLUMNS], val.denial_reason_code, cat_features=CATEGORIES),
          early_stopping_rounds=30)
model.save_model(str(DATA / "catboost_code.cbm"))

# 3. Compare with always answering the most common codes
real = val.denial_reason_code.to_numpy()
chances = model.predict_proba(val[COLUMNS])
order = np.asarray(model.classes_)[np.argsort(-chances, axis=1)]
common = train.denial_reason_code.value_counts().index
hit = order[:, 0] == real
result = {
    "claims": len(val), "codes": len(model.classes_), "trees": model.tree_count_,
    "model_first_code": round(float(hit.mean()), 4),
    "baseline_first_code": round(float((real == common[0]).mean()), 4),
    "model_top_3": round(float((order[:, :3] == real[:, None]).any(axis=1).mean()), 4),
    "baseline_top_3": round(float(np.isin(real, common[:3]).mean()), 4),
    "importance": {n: round(float(v), 1) for n, v in
                   sorted(zip(COLUMNS, model.get_feature_importance()), key=lambda x: -x[1])},
}
(DATA / "result_code.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
print(json.dumps(result, indent=2))
missing_auth = val.prior_auth_obtained.eq("False").to_numpy()
for name, rows in (("authorization not obtained", missing_auth), ("other claims", ~missing_auth)):
    print(f"{name}: {rows.sum()} claims, first code correct {hit[rows].mean():.4f}, "
          f"most common code there {pd.Series(real[rows]).value_counts(normalize=True).iloc[0]:.4f}")
