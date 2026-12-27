
import os
import re
import joblib
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
import seaborn as sns
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix,
)

matplotlib.use("Agg")


# ============================================================
# 1. PROJECT PATHS
# ============================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATASET_PATH = os.path.join(
    BASE_DIR, "data", "raw", "ecommerceDataset.csv"
)

MODEL_DIR = os.path.join(BASE_DIR, "models")
GRAPH_DIR = os.path.join(BASE_DIR, "results", "graphs")
REPORT_DIR = os.path.join(BASE_DIR, "results", "graphs", "reports")

os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(GRAPH_DIR, exist_ok=True)
os.makedirs(REPORT_DIR, exist_ok=True)


# ============================================================
# 2. TEXT CLEANING
# ============================================================

def clean_text(text):
    """Lowercase, remove punctuation, and strip extra whitespace."""
    text = str(text).lower()
    text = re.sub(r"[^a-zA-Z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


# ============================================================
# 3. LOAD AND PREPROCESS DATASET
# ============================================================

print("\n" + "=" * 60)
print(" E-COMMERCE PRODUCT CATEGORY CLASSIFICATION")
print("=" * 60)

if not os.path.exists(DATASET_PATH):
    raise FileNotFoundError(f"Dataset not found: {DATASET_PATH}")

print("\nLoading dataset...")

data = pd.read_csv(
    DATASET_PATH,
    header=None,
    names=["Category", "Text"],
    encoding="utf-8",
    on_bad_lines="skip",
)

data = data.dropna(subset=["Category", "Text"]).copy()
data["Category"] = data["Category"].astype(str).str.strip()
data["Text"] = data["Text"].apply(clean_text)

data = (
    data[(data["Category"] != "") & (data["Text"] != "")]
    .drop_duplicates()
    .reset_index(drop=True)
)

print(f"\nDataset loaded and cleaned successfully!")
print(f"Total records after cleaning: {len(data)}")

print("\nProduct category distribution:")
print(data["Category"].value_counts())


# ============================================================
# 4. TRAIN / TEST SPLIT
# ============================================================

X = data["Text"]
y = data["Category"]

print("\nSplitting dataset into training (80%) and testing (20%) sets...")

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

print(f"Training samples : {len(X_train)}")
print(f"Testing  samples : {len(X_test)}")


# ============================================================
# 5. TF-IDF FEATURE EXTRACTION
# ============================================================

print("\nExtracting TF-IDF features (unigrams + bigrams, top 10 000)...")

tfidf = TfidfVectorizer(
    max_features=10000,
    ngram_range=(1, 2),
    stop_words="english",
)

X_train_tfidf = tfidf.fit_transform(X_train)
X_test_tfidf  = tfidf.transform(X_test)

print(f"Training feature matrix : {X_train_tfidf.shape}")
print(f"Testing  feature matrix : {X_test_tfidf.shape}")


# ============================================================
# 6. DEFINE AND TRAIN ALL THREE MODELS
# ============================================================

models = {
    "Multinomial Naive Bayes": MultinomialNB(alpha=0.1),
    "Logistic Regression":     LogisticRegression(
                                    max_iter=1000,
                                    random_state=42,
                                    solver="lbfgs",
                                ),
    "Linear SVM":              LinearSVC(
                                    C=1.0,
                                    random_state=42,
                                    max_iter=5000,
                                ),
}

results = {}

print("\n" + "=" * 60)
print(" TRAINING AND EVALUATING ALL MODELS")
print("=" * 60)

for name, clf in models.items():
    print(f"\n--- {name} ---")
    print("Training...")
    clf.fit(X_train_tfidf, y_train)

    y_pred = clf.predict(X_test_tfidf)

    acc  = accuracy_score(y_test, y_pred)
    prec = precision_score(y_test, y_pred, average="weighted", zero_division=0)
    rec  = recall_score(y_test, y_pred, average="weighted", zero_division=0)
    f1   = f1_score(y_test, y_pred, average="weighted", zero_division=0)

    results[name] = {
        "model":     clf,
        "y_pred":    y_pred,
        "Accuracy":  acc,
        "Precision": prec,
        "Recall":    rec,
        "F1-Score":  f1,
    }

    print(f"Accuracy  : {acc:.4f}")
    print(f"Precision : {prec:.4f}")
    print(f"Recall    : {rec:.4f}")
    print(f"F1-Score  : {f1:.4f}")

    report_text = classification_report(y_test, y_pred, zero_division=0)
    print("\nClassification Report:")
    print(report_text)

    # Save per-model classification report to file
    safe_name = name.replace(" ", "_")
    report_path = os.path.join(REPORT_DIR, f"{safe_name}_classification_report.txt")
    with open(report_path, "w") as fh:
        fh.write(f"Classification Report — {name}\n")
        fh.write("=" * 60 + "\n")
        fh.write(report_text)
    print(f"Report saved: {report_path}")


# ============================================================
# 7. MODEL COMPARISON TABLE
# ============================================================

print("\n" + "=" * 60)
print(" MODEL COMPARISON SUMMARY")
print("=" * 60)

comparison_df = pd.DataFrame(
    {
        name: {
            "Accuracy":  results[name]["Accuracy"],
            "Precision": results[name]["Precision"],
            "Recall":    results[name]["Recall"],
            "F1-Score":  results[name]["F1-Score"],
        }
        for name in results
    }
).T

comparison_df = comparison_df.map(lambda x: round(x, 4))
print(comparison_df.to_string())

best_model_name = comparison_df["Accuracy"].idxmax()
print(f"\nBest model by accuracy: {best_model_name}  "
      f"({comparison_df.loc[best_model_name, 'Accuracy']:.4f})")


# ============================================================
# 8. CONFUSION MATRIX FOR EACH MODEL
# ============================================================

print("\nGenerating confusion matrices...")

for name, res in results.items():
    clf    = res["model"]
    y_pred = res["y_pred"]

    cm = confusion_matrix(y_test, y_pred, labels=clf.classes_)

    fig, ax = plt.subplots(figsize=(10, 7))
    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues",
        xticklabels=clf.classes_,
        yticklabels=clf.classes_,
        ax=ax,
    )
    ax.set_title(f"Confusion Matrix — {name}")
    ax.set_xlabel("Predicted Category")
    ax.set_ylabel("Actual Category")
    plt.tight_layout()

    safe_name = name.replace(" ", "_").lower()
    cm_path = os.path.join(GRAPH_DIR, f"{safe_name}_confusion_matrix.png")
    plt.savefig(cm_path, dpi=150)
    plt.close(fig)
    print(f"  Saved: {cm_path}")


# ============================================================
# 9. MODEL COMPARISON CHART (all models, all metrics)
# ============================================================

print("\nGenerating model comparison chart...")

metric_names  = ["Accuracy", "Precision", "Recall", "F1-Score"]
model_names   = list(results.keys())
x             = np.arange(len(metric_names))
bar_width     = 0.22
offsets       = np.linspace(-(bar_width * (len(model_names)-1) / 2),
                             (bar_width * (len(model_names)-1) / 2),
                             len(model_names))

fig, ax = plt.subplots(figsize=(11, 6))

for i, (mname, offset) in enumerate(zip(model_names, offsets)):
    values = [results[mname][m] for m in metric_names]
    bars = ax.bar(x + offset, values, bar_width, label=mname)
    for bar, val in zip(bars, values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            val + 0.005,
            f"{val:.3f}",
            ha="center",
            va="bottom",
            fontsize=7,
        )

ax.set_title("Model Performance Comparison")
ax.set_ylabel("Score")
ax.set_ylim(0, 1.12)
ax.set_xticks(x)
ax.set_xticklabels(metric_names)
ax.legend(loc="lower right")
plt.tight_layout()

comparison_path = os.path.join(GRAPH_DIR, "model_accuracy_comparison.png")
plt.savefig(comparison_path, dpi=150)
plt.close(fig)
print(f"Comparison chart saved: {comparison_path}")


# ============================================================
# 10. SAVE BEST MODEL AND TF-IDF VECTORIZER
# ============================================================

best_clf = results[best_model_name]["model"]

model_path = os.path.join(MODEL_DIR, "svm_model.pkl")
tfidf_path = os.path.join(MODEL_DIR, "tfidf_vectorizer.pkl")

joblib.dump(best_clf, model_path)
joblib.dump(tfidf,    tfidf_path)

print(f"\nBest model  ({best_model_name}) saved : {model_path}")
print(f"TF-IDF vectorizer saved             : {tfidf_path}")


# ============================================================
# 11. INTERACTIVE PRODUCT CATEGORY PREDICTION
# ============================================================

def predict_category(description):
    """Predict the category of a product from its text description."""
    cleaned = clean_text(description)
    vec     = tfidf.transform([cleaned])
    return best_clf.predict(vec)[0]


print("\n" + "=" * 60)
print(" INTERACTIVE PRODUCT CLASSIFICATION")
print("=" * 60)
print(f"\nUsing best model: {best_model_name}")
print("Type a product description and press Enter to classify it.")

while True:
    description = input("\nEnter product description (or 'exit' to quit): ")

    if description.lower().strip() == "exit":
        print("\nThank you for using the classifier!")
        break

    if not description.strip():
        print("Please enter a product description.")
        continue

    category = predict_category(description)
    print(f"\nPredicted Category: {category}")
