from flask import Flask, render_template, request
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, classification_report
)

app = Flask(__name__)

# ------------------------------------------------------------
# 1. SMALL, SYNTHETIC EDUCATIONAL DATASET
# Features: weekly practice hours and attendance percentage.
# Label: 0 = Needs Improvement, 1 = Pass.
# This is illustrative data, not real student records.
# ------------------------------------------------------------
DATA = [
    (0, 45, 0), (1, 50, 0), (2, 55, 0), (1, 62, 0),
    (3, 48, 0), (2, 68, 0), (4, 52, 0), (3, 60, 0),
    (5, 45, 0), (4, 64, 0), (2, 40, 0), (6, 50, 0),
    (1, 75, 0), (5, 58, 0), (3, 70, 0), (6, 60, 0),
    (4, 72, 1), (5, 75, 1), (6, 78, 1), (7, 70, 1),
    (8, 74, 1), (7, 82, 1), (9, 80, 1), (8, 88, 1),
    (10, 85, 1), (9, 92, 1), (11, 90, 1), (12, 95, 1),
    (6, 86, 1), (7, 90, 1), (5, 82, 1), (8, 68, 1),
    (10, 72, 1), (4, 80, 1), (3, 78, 1), (9, 65, 1),
    (0, 35, 0), (2, 48, 0), (11, 76, 1), (12, 80, 1),
]
df = pd.DataFrame(DATA, columns=["practice_hours", "attendance", "result"])
FEATURES = ["practice_hours", "attendance"]
X = df[FEATURES]
y = df["result"]
LABELS = ["Needs Improvement", "Pass"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

MODELS = {
    "k-NN": Pipeline([
        ("scaler", StandardScaler()),
        ("classifier", KNeighborsClassifier(n_neighbors=3))
    ]),
    "Decision Tree": DecisionTreeClassifier(max_depth=3, random_state=42),
    "Naive Bayes": GaussianNB()
}

# Train once on application startup and evaluate on the same held-out test set.
RESULTS = {}
for name, model in MODELS.items():
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    cm = confusion_matrix(y_test, pred, labels=[0, 1])
    RESULTS[name] = {
        "accuracy": round(accuracy_score(y_test, pred) * 100, 1),
        "precision": round(precision_score(y_test, pred, zero_division=0) * 100, 1),
        "recall": round(recall_score(y_test, pred, zero_division=0) * 100, 1),
        "f1": round(f1_score(y_test, pred, zero_division=0) * 100, 1),
        "cm": cm.tolist(),
        "predictions": pred.tolist(),
    }

BEST_MODEL = max(RESULTS, key=lambda name: RESULTS[name]["f1"])

def create_tree_image():
    """Create a Decision Tree diagram for the web page."""
    tree_model = MODELS["Decision Tree"]
    fig, ax = plt.subplots(figsize=(15, 7))
    plot_tree(
        tree_model,
        feature_names=["Practice hours", "Attendance (%)"],
        class_names=LABELS,
        filled=True,
        rounded=True,
        impurity=False,
        proportion=False,
        fontsize=9,
        ax=ax
    )
    ax.set_title("Decision Tree learned from the training subset", fontsize=14, pad=18)
    fig.tight_layout()
    fig.savefig(os.path.join(app.root_path, "static", "decision_tree.png"), dpi=150, bbox_inches="tight")
    plt.close(fig)

create_tree_image()

def build_context(prediction=None, entered=None, error=None):
    model_names = list(RESULTS.keys())
    return {
        "results": RESULTS,
        "model_names": model_names,
        "best_model": BEST_MODEL,
        "test_count": len(X_test),
        "train_count": len(X_train),
        "dataset_count": len(df),
        "pass_count": int((y == 1).sum()),
        "improve_count": int((y == 0).sum()),
        "chart_accuracy": [RESULTS[n]["accuracy"] for n in model_names],
        "chart_f1": [RESULTS[n]["f1"] for n in model_names],
        "confusion_matrices": {n: RESULTS[n]["cm"] for n in model_names},
        "prediction": prediction,
        "entered": entered or {"practice_hours": "6", "attendance": "80"},
        "error": error,
    }

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    entered = {"practice_hours": "6", "attendance": "80"}
    error = None

    if request.method == "POST":
        entered = {
            "practice_hours": request.form.get("practice_hours", "").strip(),
            "attendance": request.form.get("attendance", "").strip(),
        }
        try:
            hours = float(entered["practice_hours"])
            attendance = float(entered["attendance"])
            if not (0 <= hours <= 12):
                raise ValueError("Practice hours must be between 0 and 12.")
            if not (0 <= attendance <= 100):
                raise ValueError("Attendance must be between 0 and 100.")

            sample = pd.DataFrame([[hours, attendance]], columns=FEATURES)
            predictions = {}
            probabilities = {}
            for name, model in MODELS.items():
                value = int(model.predict(sample)[0])
                predictions[name] = LABELS[value]
                if hasattr(model, "predict_proba"):
                    probabilities[name] = round(float(np.max(model.predict_proba(sample)[0])) * 100, 1)
                else:
                    probabilities[name] = None

            prediction = {
                "hours": hours,
                "attendance": attendance,
                "models": predictions,
                "probabilities": probabilities,
            }
        except ValueError as exc:
            error = str(exc) if str(exc) else "Enter valid numeric values."

    return render_template("index.html", **build_context(prediction, entered, error))

if __name__ == "__main__":
    app.run(debug=True)
