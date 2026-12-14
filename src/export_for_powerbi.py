import os

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

df = pd.read_csv("data/german_credit_clean.csv")

target_candidates = ["is_default", "default", "target", "class", "credit_risk"]
target = next((c for c in target_candidates if c in df.columns), None)
if target is None:
    raise SystemExit("Could not find the target column.")
if "age" not in df.columns:
    raise SystemExit("Could not find an age column.")

# 1 means default
y = (df[target] == df[target].max()).astype(int)
X = pd.get_dummies(df.drop(columns=[target]))

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
model.fit(X_train, y_train)
probs = model.predict_proba(X_test)[:, 1]

# applicant_id matches the ids MySQL assigned when the CSV was loaded
results = pd.DataFrame({
    "applicant_id": X_test.index + 1,
    "age": df.loc[X_test.index, "age"].to_numpy(),
    "actual_default": y_test.to_numpy(),
    "predicted_probability": probs,
})
results["age_group"] = results["age"].apply(
    lambda a: "Under 25" if a < 25 else "25 and over"
)
results["predicted_default"] = (results["predicted_probability"] >= 0.4).astype(int)


def outcome(row):
    if row["predicted_default"] == 1 and row["actual_default"] == 1:
        return "Caught defaulter"
    if row["predicted_default"] == 1 and row["actual_default"] == 0:
        return "Good applicant wrongly rejected"
    if row["predicted_default"] == 0 and row["actual_default"] == 1:
        return "Missed defaulter"
    return "Good applicant approved"


results["outcome"] = results.apply(outcome, axis=1)

# Summary table at several cutoffs
actual = results["actual_default"] == 1
good = ~actual
under = results["age_group"] == "Under 25"
older = ~under

rows = []
for cutoff in [0.2, 0.3, 0.4, 0.5, 0.6, 0.7]:
    flag = results["predicted_probability"] >= cutoff
    caught = (flag & actual).sum()
    rows.append({
        "cutoff": cutoff,
        "recall_pct": round(caught / actual.sum() * 100, 1),
        "precision_pct": round(caught / flag.sum() * 100, 1) if flag.sum() else 0,
        "rejection_rate_under_25_pct": round(flag[under].mean() * 100, 1),
        "rejection_rate_25_and_over_pct": round(flag[older].mean() * 100, 1),
        "wrongly_rejected_under_25_pct": round(flag[under & good].mean() * 100, 1),
        "wrongly_rejected_25_and_over_pct": round(flag[older & good].mean() * 100, 1),
    })
summary = pd.DataFrame(rows)

os.makedirs("exports", exist_ok=True)
results.to_csv("exports/test_predictions.csv", index=False, float_format="%.3f")
summary.to_csv("exports/threshold_summary.csv", index=False)

print(f"Test applicants: {len(results)} ({int(under.sum())} under 25)")
print(summary.to_string(index=False))