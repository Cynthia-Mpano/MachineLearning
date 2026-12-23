
import os
import re
import joblib
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)


# ============================================================
# 1. PROJECT PATHS
# ============================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATASET_PATH = os.path.join(
    BASE_DIR, "data", "raw", "ecommerceDataset.csv"
)

MODEL_DIR = os.path.join(BASE_DIR, "models")
GRAPH_DIR = os.path.join(BASE_DIR, "results", "graphs")

os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(GRAPH_DIR, exist_ok=True)


# ============================================================
# 2. CLEAN PRODUCT DESCRIPTIONS
# ============================================================

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


# ============================================================
# 3. LOAD DATASET
# ============================================================

print("\n" + "=" * 60)
print(" E-COMMERCE PRODUCT CATEGORY CLASSIFICATION")
print("=" * 60)

if not os.path.exists(DATASET_PATH):
    raise FileNotFoundError(
        f"Dataset not found: {DATASET_PATH}"
    )

print("\nLoading dataset...")

data = pd.read_csv(
    DATASET_PATH,
    header=None,
    names=["Category", "Text"],
    encoding="utf-8",
    on_bad_lines="skip"
)

data = data.dropna(subset=["Category", "Text"]).copy()

data["Category"] = data["Category"].astype(str).str.strip()
data["Text"] = data["Text"].apply(clean_text)

data = data[
    (data["Category"] != "") &
    (data["Text"] != "")
].drop_duplicates().reset_index(drop=True)

print("\nDataset loaded successfully!")
print("Total records:", len(data))

print("\nProduct categories:")
print(data["Category"].value_counts())


# ============================================================
# 4. PREPARE TRAINING AND TESTING DATA
# ============================================================

X = data["Text"]
y = data["Category"]

print("\nSplitting dataset into training and testing data...")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# ============================================================
# 5. TF-IDF FEATURE EXTRACTION
# ============================================================

print("\nExtracting TF-IDF features...")

tfidf = TfidfVectorizer(
    max_features=10000,
    ngram_range=(1, 2),
    stop_words="english"
)

X_train_tfidf = tfidf.fit_transform(X_train)
X_test_tfidf = tfidf.transform(X_test)

print("Training features:", X_train_tfidf.shape)
print("Testing features:", X_test_tfidf.shape)


# ============================================================
# 6. TRAIN SVM CLASSIFIER
# ============================================================

print("\nTraining SVM classifier...")
print("Please wait...")

model = LinearSVC(
    C=1.0,
    random_state=42,
    max_iter=5000
)

model.fit(X_train_tfidf, y_train)

print("SVM training completed!")


# ============================================================
# 7. MODEL EVALUATION
# ============================================================

print("\n" + "=" * 60)
print(" MODEL EVALUATION RESULTS")
print("=" * 60)

y_pred = model.predict(X_test_tfidf)

accuracy = accuracy_score(y_test, y_pred)

precision = precision_score(
    y_test, y_pred, average="weighted", zero_division=0
)

recall = recall_score(
    y_test, y_pred, average="weighted", zero_division=0
)

f1 = f1_score(
    y_test, y_pred, average="weighted", zero_division=0
)

print(f"\nAccuracy:           {accuracy:.4f}")
print(f"Precision:          {precision:.4f}")
print(f"Recall:             {recall:.4f}")
print(f"F1-Score:           {f1:.4f}")

print("\nCLASSIFICATION REPORT")

print(
    classification_report(
        y_test,
        y_pred,
        zero_division=0
    )
)


# ============================================================
# 8. CONFUSION MATRIX
# ============================================================

print("\nGenerating confusion matrix...")

cm = confusion_matrix(
    y_test,
    y_pred,
    labels=model.classes_
)

plt.figure(figsize=(10, 7))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=model.classes_,
    yticklabels=model.classes_
)

plt.title("SVM Confusion Matrix")
plt.xlabel("Predicted Category")
plt.ylabel("Actual Category")
plt.tight_layout()

confusion_path = os.path.join(
    GRAPH_DIR, "svm_confusion_matrix.png"
)

plt.savefig(confusion_path, dpi=300)
plt.close()

print("Confusion matrix saved:", confusion_path)


# ============================================================
# 9. PERFORMANCE METRICS GRAPH
# ============================================================

metrics = {
    "Accuracy": accuracy,
    "Precision": precision,
    "Recall": recall,
    "F1-Score": f1
}

plt.figure(figsize=(9, 6))

bars = plt.bar(
    metrics.keys(),
    metrics.values()
)

plt.title("SVM Model Performance")
plt.ylabel("Score")
plt.ylim(0, 1.05)

for bar, value in zip(bars, metrics.values()):
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        value + 0.02,
        f"{value:.3f}",
        ha="center"
    )

plt.tight_layout()

metrics_path = os.path.join(
    GRAPH_DIR, "model_accuracy_comparison.png"
)

plt.savefig(metrics_path, dpi=300)
plt.close()

print("Performance graph saved:", metrics_path)


# ============================================================
# 10. SAVE TRAINED MODEL AND TF-IDF VECTORIZER
# ============================================================

model_path = os.path.join(
    MODEL_DIR, "svm_model.pkl"
)

tfidf_path = os.path.join(
    MODEL_DIR, "tfidf_vectorizer.pkl"
)

joblib.dump(model, model_path)
joblib.dump(tfidf, tfidf_path)

print("\nTrained model saved successfully!")
print("Model:", model_path)
print("Vectorizer:", tfidf_path)


# ============================================================
# 11. INTERACTIVE PRODUCT CATEGORY PREDICTION
# ============================================================

def predict_category(description):

    cleaned_description = clean_text(description)

    transformed_text = tfidf.transform(
        [cleaned_description]
    )

    prediction = model.predict(transformed_text)

    return prediction[0]


print("\n" + "=" * 60)
print(" INTERACTIVE PRODUCT CLASSIFICATION")
print("=" * 60)

print("\nYou can now test your trained SVM model.")

while True:

    description = input(
        "\nEnter product description (or type 'exit' to quit): "
    )

    if description.lower().strip() == "exit":
        print("\nThank you for using the classifier!")
        break

    if not description.strip():
        print("Please enter a product description.")
        continue

    category = predict_category(description)

    print("\nPredicted Category:", category)
