import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import precision_score, recall_score, roc_auc_score

df = pd.read_csv("data/german_credit_clean.csv")
print("Columns:", list(df.columns))

target_candidates = ["is_default", "default", "target", "class", "credit_risk"]
target = next((c for c in target_candidates if c in df.columns), None)
if target is None:
    raise SystemExit("Could not find the target column. Paste the Columns line above into the chat.")
if "age" not in df.columns:
    raise SystemExit("Could not find an age column. Paste the Columns line above into the chat.")

print("Target column:", target, "values:", df[target].value_counts().to_dict())

# 1 means default; if the file uses 1 and 2, the larger value is treated as default
y = (df[target] == df[target].max()).astype(int)
X = pd.get_dummies(df.drop(columns=[target]))

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

ages = df.loc[X_test.index, "age"].to_numpy()
under = ages < 25
older = ages >= 25
good = (y_test == 0).to_numpy()
print("Test set size:", len(y_test), "under 25:", int(under.sum()), "25 and over:", int(older.sum()))

models = {
    "Logistic regression": make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)),
    "Random forest": RandomForestClassifier(n_estimators=300, random_state=42),
}

for name, model in models.items():
    model.fit(X_train, y_train)
    proba = model.predict_proba(X_test)[:, 1]
    print("")
    print(f"{name}: ROC AUC {roc_auc_score(y_test, proba):.3f}")
    for t in [0.3, 0.4, 0.5, 0.6]:
        pred = proba >= t
        p = precision_score(y_test, pred)
        r = recall_score(y_test, pred)
        ru = pred[under].mean() * 100
        ro = pred[older].mean() * 100
        fu = pred[under & good].mean() * 100
        fo = pred[older & good].mean() * 100
        print(
            f"cutoff {t}: precision {p:.2f}, recall {r:.2f}, "
            f"rejected overall {pred.mean() * 100:.1f}%, under 25 {ru:.1f}%, 25 and over {ro:.1f}%, "
            f"good applicants wrongly rejected: under 25 {fu:.1f}%, 25 and over {fo:.1f}%"
        )
