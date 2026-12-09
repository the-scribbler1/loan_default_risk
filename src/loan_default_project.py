"""
Loan default prediction with a fairness check.
Dataset: German Credit (UCI), loaded from OpenML. Needs internet the first time.
Install: pip install pandas scikit-learn
"""

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.datasets import fetch_openml
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

# 1. Load and prepare the data
df = fetch_openml("credit-g", version=1, as_frame=True).frame.copy()
df["default"] = (df["class"] == "bad").astype(int)   # 1 = applicant defaulted
df = df.drop(columns=["class", "personal_status"])   # personal_status encodes sex, so drop it

# Save a copy so you can load it into SQL (MySQL) and Power BI later
df.to_csv("german_credit_clean.csv", index=False)

X = df.drop(columns="default")
y = df["default"]
numeric_cols = X.select_dtypes(include="number").columns.tolist()
categorical_cols = X.select_dtypes(exclude="number").columns.tolist()

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=42
)

preprocess = ColumnTransformer([
    ("num", StandardScaler(), numeric_cols),
    ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_cols),
])

# 2. Train two models and compare them
models = {
    "Logistic Regression": LogisticRegression(max_iter=1000, class_weight="balanced"),
    "Random Forest": RandomForestClassifier(
        n_estimators=300, class_weight="balanced", random_state=42
    ),
}

fitted = {}
for name, clf in models.items():
    pipe = Pipeline([("prep", preprocess), ("model", clf)])
    pipe.fit(X_train, y_train)
    probs = pipe.predict_proba(X_test)[:, 1]
    preds = (probs >= 0.5).astype(int)
    print(f"\n=== {name} ===")
    print("ROC AUC:", round(roc_auc_score(y_test, probs), 3))
    print(classification_report(y_test, preds, target_names=["repaid", "defaulted"]))
    fitted[name] = (pipe, probs)

# 3. Eligibility explainer: which factors push risk up or down (logistic regression)
lr_pipe = fitted["Logistic Regression"][0]
names = lr_pipe.named_steps["prep"].get_feature_names_out()
coefs = pd.Series(lr_pipe.named_steps["model"].coef_[0], index=names).sort_values()
print("\nFactors that LOWER predicted default risk:")
print(coefs.head(8))
print("\nFactors that RAISE predicted default risk:")
print(coefs.tail(8))

# 4. Fairness check by age group (under 25 vs 25 and over)
probs = fitted["Logistic Regression"][1]
audit = pd.DataFrame({
    "age_group": (X_test["age"] >= 25).map({True: "25 and over", False: "under 25"}),
    "actual_default": y_test.values,
    "rejected": (probs >= 0.5).astype(int),
})

summary = audit.groupby("age_group").apply(
    lambda g: pd.Series({
        "applicants": len(g),
        "rejection_rate": g["rejected"].mean(),
        # share of applicants who would have repaid but were rejected
        "good_applicants_wrongly_rejected": g.loc[g["actual_default"] == 0, "rejected"].mean(),
    })
)
print("\nFairness audit by age group:")
print(summary.round(3))
