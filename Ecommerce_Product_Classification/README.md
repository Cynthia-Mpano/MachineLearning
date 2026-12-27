# E-Commerce Product Category Classification

## 1. Project Overview

This project uses Machine Learning and Natural Language Processing (NLP) to automatically
classify e-commerce products into four categories based on their text descriptions.

The system predicts whether a product belongs to:
- **Books**
- **Clothing & Accessories**
- **Electronics**
- **Household**

The main goal is to help organise e-commerce products automatically, reducing the need for
manual categorisation.

---

## 2. Dataset

| Property | Value |
|---|---|
| Source | Kaggle — E-Commerce Text Classification Dataset |
| URL | https://www.kaggle.com/datasets/saurabhshahane/ecommerce-text-classification |
| Raw records | 50,425 |
| Records after cleaning | 27,802 |
| Features | Category, Text (product title + description) |
| Target variable | Category |

Data cleaning steps:

- Removed rows with missing product descriptions.
- Removed duplicate records.
- Converted text to lowercase.
- Removed punctuation and special characters.
- Normalised extra whitespace.

---

## 3. Technologies and Libraries

| Library | Purpose |
|---|---|
| Python 3 | Core language |
| Pandas | Data loading and manipulation |
| NumPy | Numerical operations |
| Scikit-learn | ML models, TF-IDF, evaluation metrics |
| Matplotlib | Charts and graphs |
| Seaborn | Heatmaps and styled charts |
| Joblib | Model serialisation |
| Jupyter Notebook | Interactive development and reporting |

---

## 4. Methodology

1. Load and explore the raw dataset.
2. Clean and preprocess text descriptions.
3. Split the dataset into training (80%) and testing (20%) sets.
4. Convert text to numerical features using TF-IDF (top 10,000 unigrams and bigrams).
5. Train three machine learning models: Naive Bayes, Logistic Regression, Linear SVM.
6. Evaluate and compare all three models using accuracy, precision, recall, and F1-score.
7. Save the best-performing model.
8. Test the model on new product descriptions.

---

## 5. Models and Results

Three machine learning algorithms were trained and evaluated on the same test set:

| Model | Accuracy | Precision | Recall | F1-Score |
|---|---:|---:|---:|---:|
| Multinomial Naive Bayes | ~93.6% | ~93.5% | ~93.6% | ~93.5% |
| Logistic Regression | ~95.2% | ~95.2% | ~95.2% | ~95.2% |
| **Linear SVM** | **~95.5%** | **~95.5%** | **~95.5%** | **~95.5%** |

> Exact values are printed at runtime and may vary slightly depending on the environment.

**Linear SVM** achieved the highest accuracy and was selected as the best model.

---

## 6. Model Testing

The saved model was tested using new product descriptions. Example predictions:

| Product Description | Predicted Category |
|---|---|
| Samsung Galaxy S23 smartphone 128GB Android | Electronics |
| Beautiful floral cotton kurti for women | Clothing & Accessories |
| The Complete Guide to Machine Learning | Books |
| Stainless steel pressure cooker 5 litre | Household |

---

## 7. Project Structure

```text
Ecommerce_Product_Classification/
├── data/
│   ├── raw/
│   │   └── ecommerceDataset.csv          # Raw dataset
│   └── dataset_source.txt                # Dataset origin and description
├── models/
│   ├── svm_model.pkl                     # Saved best model (Linear SVM)
│   └── tfidf_vectorizer.pkl              # Saved TF-IDF vectorizer
├── notebooks/
│   ├── 01_data_exploration.ipynb         # EDA notebook
│   └── 02_model_training_and_evaluation.ipynb  # Full pipeline notebook
├── results/
│   └── graphs/
│       ├── category_distribution.png
│       ├── text_length_distribution.png
│       ├── model_accuracy_comparison.png
│       ├── all_models_confusion_matrices.png
│       ├── multinomial_naive_bayes_confusion_matrix.png
│       ├── logistic_regression_confusion_matrix.png
│       ├── linear_svm_confusion_matrix.png
│       └── reports/
│           ├── Multinomial_Naive_Bayes_classification_report.txt
│           ├── Logistic_Regression_classification_report.txt
│           └── Linear_SVM_classification_report.txt
├── main.py                               # Complete Python pipeline script
├── requirements.txt                      # Python dependencies
└── README.md                             # This file
```

---

## 8. How to Run

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the Python script

```bash
python main.py
```

This will preprocess the data, train all three models, evaluate them, save charts and
reports, save the best model, and launch the interactive prediction prompt.

### Run the Jupyter Notebook

```bash
jupyter notebook notebooks/02_model_training_and_evaluation.ipynb
```

Run all cells from top to bottom for the complete pipeline with inline charts.
