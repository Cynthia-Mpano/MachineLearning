# -*- coding: utf-8 -*-
"""
Generate the project report PDF for:
E-Commerce Product Category Classification
"""

import os
from fpdf import FPDF
from fpdf.enums import XPos, YPos

BASE   = os.path.dirname(os.path.abspath(__file__))
PROJ   = os.path.join(BASE, "Ecommerce_Product_Classification")
GRAPHS = os.path.join(PROJ, "results", "graphs")
OUT    = os.path.join(BASE, "224006517_224004498.pdf")

# colour palette (R, G, B)
DARK_BLUE  = (31,  73, 125)
MID_BLUE   = (68, 114, 196)
LIGHT_BLUE = (189, 215, 238)
WHITE      = (255, 255, 255)
BLACK      = (0,   0,   0)
GREY_TEXT  = (60,  60,  60)
LIGHT_GREY = (245, 245, 245)


class PDF(FPDF):
    def header(self):
        if self.page_no() == 1:
            return
        self.set_fill_color(*DARK_BLUE)
        self.rect(0, 0, 210, 12, "F")
        self.set_font("Helvetica", "B", 9)
        self.set_text_color(*WHITE)
        self.set_y(2)
        self.cell(0, 8, "E-Commerce Product Category Classification", align="C")
        self.set_text_color(*BLACK)
        self.ln(10)

    def footer(self):
        if self.page_no() == 1:
            return
        self.set_y(-13)
        self.set_draw_color(*MID_BLUE)
        self.set_line_width(0.4)
        self.line(15, self.get_y(), 195, self.get_y())
        self.set_font("Helvetica", "", 8)
        self.set_text_color(100, 100, 100)
        self.cell(0, 8, "Page " + str(self.page_no()), align="C")
        self.set_text_color(*BLACK)

    def section_title(self, text):
        self.ln(4)
        self.set_fill_color(*DARK_BLUE)
        self.set_text_color(*WHITE)
        self.set_font("Helvetica", "B", 12)
        self.cell(0, 9, "  " + text,
                  new_x=XPos.LMARGIN, new_y=YPos.NEXT, fill=True)
        self.set_text_color(*BLACK)
        self.ln(2)

    def sub_title(self, text):
        self.ln(3)
        self.set_font("Helvetica", "B", 11)
        self.set_text_color(*MID_BLUE)
        self.cell(0, 7, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.set_text_color(*BLACK)
        self.ln(1)

    def body(self, text, indent=0):
        self.set_font("Helvetica", "", 10.5)
        self.set_text_color(*GREY_TEXT)
        self.set_left_margin(15 + indent)
        self.set_right_margin(15)
        self.set_x(15 + indent)
        self.multi_cell(0, 6, text)
        self.set_left_margin(15)
        self.set_right_margin(15)
        self.set_text_color(*BLACK)
        self.ln(1)

    def bullet(self, text):
        self.set_font("Helvetica", "", 10.5)
        self.set_text_color(*GREY_TEXT)
        self.set_x(20)
        self.cell(5, 6, "-")
        self.set_x(26)
        self.multi_cell(169, 6, text)
        self.set_text_color(*BLACK)

    def kv(self, key, value):
        self.set_font("Helvetica", "B", 10.5)
        self.set_text_color(*DARK_BLUE)
        self.cell(55, 6, key)
        self.set_font("Helvetica", "", 10.5)
        self.set_text_color(*GREY_TEXT)
        self.cell(0, 6, value, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.set_text_color(*BLACK)

    def table_header(self, cols, widths):
        self.set_fill_color(*DARK_BLUE)
        self.set_text_color(*WHITE)
        self.set_font("Helvetica", "B", 9.5)
        for col, w in zip(cols, widths):
            self.cell(w, 7, col, border=1, align="C", fill=True)
        self.ln()
        self.set_text_color(*BLACK)

    def table_row(self, cells, widths, bold_first=False, shade=False):
        self.set_fill_color(*LIGHT_GREY)
        for i, (cell, w) in enumerate(zip(cells, widths)):
            if i == 0 and bold_first:
                self.set_font("Helvetica", "B", 9.5)
            else:
                self.set_font("Helvetica", "", 9.5)
            self.cell(w, 6.5, cell, border=1, align="C", fill=shade)
        self.ln()

    def insert_image(self, path, w=170, caption=""):
        if os.path.exists(path):
            x = (210 - w) / 2
            self.image(path, x=x, w=w)
            if caption:
                self.set_font("Helvetica", "I", 9)
                self.set_text_color(100, 100, 100)
                self.cell(0, 5, caption, align="C",
                          new_x=XPos.LMARGIN, new_y=YPos.NEXT)
                self.set_text_color(*BLACK)
            self.ln(3)


# =============================================================
# BUILD PDF
# =============================================================
pdf = PDF(orientation="P", unit="mm", format="A4")
pdf.set_margins(15, 20, 15)
pdf.set_auto_page_break(auto=True, margin=18)
pdf.set_title("E-Commerce Product Category Classification")
pdf.set_author("Ishimwe Mpano Cynthia")


# -------------------------------------------------------------
# PAGE 1 - COVER
# -------------------------------------------------------------
pdf.add_page()

pdf.set_fill_color(*DARK_BLUE)
pdf.rect(0, 0, 210, 60, "F")

pdf.set_y(10)
pdf.set_font("Helvetica", "B", 22)
pdf.set_text_color(*WHITE)
pdf.cell(0, 10, "E-Commerce Product",
         align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.cell(0, 10, "Category Classification",
         align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.set_font("Helvetica", "", 13)
pdf.cell(0, 9, "Machine Learning Project Report",
         align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

pdf.set_fill_color(*MID_BLUE)
pdf.rect(0, 60, 210, 4, "F")
pdf.set_text_color(*BLACK)

# student info box
pdf.set_fill_color(*LIGHT_BLUE)
pdf.set_draw_color(*MID_BLUE)
pdf.set_line_width(0.5)
pdf.rect(30, 75, 150, 65, "FD")
pdf.set_y(82)
pdf.set_font("Helvetica", "B", 11)
pdf.set_text_color(*DARK_BLUE)
pdf.cell(0, 8, "Student Information",
         align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.set_draw_color(*MID_BLUE)
pdf.line(40, pdf.get_y(), 170, pdf.get_y())
pdf.ln(3)

info = [
    ("Student Name:",     "Ishimwe Mpano Cynthia"),
    ("Registration No.:", "224006517"),
    ("Partner Reg. No.:", "224004498"),
    ("Project Topic:",    "E-Commerce Product Category Classification"),
    ("Submission Date:",  "December 2026"),
]
for label, value in info:
    pdf.set_x(40)
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_text_color(*DARK_BLUE)
    pdf.cell(50, 7, label)
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(*GREY_TEXT)
    pdf.cell(0, 7, value, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.set_text_color(*BLACK)

pdf.set_y(155)
pdf.set_font("Helvetica", "B", 12)
pdf.set_text_color(*DARK_BLUE)
pdf.cell(0, 8, "Abstract",
         align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.set_draw_color(*MID_BLUE)
pdf.line(60, pdf.get_y(), 150, pdf.get_y())
pdf.ln(3)

pdf.set_font("Helvetica", "", 10.5)
pdf.set_text_color(*GREY_TEXT)
pdf.set_left_margin(20)
pdf.set_right_margin(20)
pdf.multi_cell(0, 6.5,
    "This project addresses the automatic classification of e-commerce products "
    "into four categories - Books, Clothing & Accessories, Electronics, and "
    "Household - using Natural Language Processing (NLP) and supervised machine "
    "learning. A publicly available dataset of 50,425 product descriptions was "
    "cleaned to yield 27,715 unique records. TF-IDF vectorisation was applied to "
    "convert text into numerical features, and three classifiers were trained and "
    "compared: Multinomial Naive Bayes (94.52%), Logistic Regression (95.27%), and "
    "Linear Support Vector Machine (95.65%). Linear SVM achieved the highest accuracy "
    "and was selected as the final model. The system is able to classify unseen "
    "product descriptions with high reliability."
)
pdf.set_left_margin(15)
pdf.set_right_margin(15)
pdf.set_text_color(*BLACK)


# -------------------------------------------------------------
# PAGE 2 - TABLE OF CONTENTS
# -------------------------------------------------------------
pdf.add_page()
pdf.section_title("Table of Contents")

toc = [
    ("1.",  "Introduction",                        "3"),
    ("2.",  "Problem Statement",                   "3"),
    ("3.",  "Objectives",                          "3"),
    ("4.",  "Dataset Description and Source",      "4"),
    ("5.",  "Data Preprocessing",                  "4"),
    ("6.",  "Methodology",                         "5"),
    ("7.",  "Implementation",                      "6"),
    ("8.",  "Results",                             "7"),
    ("9.",  "Discussion",                          "9"),
    ("10.", "Conclusion",                          "10"),
    ("11.", "Recommendations",                     "10"),
    ("12.", "References",                          "11"),
]
pdf.set_font("Helvetica", "", 11)
for num, title, page in toc:
    pdf.set_text_color(*DARK_BLUE)
    pdf.cell(12, 8, num)
    pdf.set_text_color(*GREY_TEXT)
    pdf.cell(155, 8, title)
    pdf.set_text_color(*DARK_BLUE)
    pdf.cell(0, 8, page, align="R",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_draw_color(200, 200, 200)
    pdf.set_line_width(0.1)
    pdf.line(15, pdf.get_y(), 195, pdf.get_y())
pdf.set_text_color(*BLACK)


# -------------------------------------------------------------
# PAGE 3 - INTRO / PROBLEM / OBJECTIVES
# -------------------------------------------------------------
pdf.add_page()

pdf.section_title("1. Introduction")
pdf.body(
    "The rapid growth of e-commerce platforms has resulted in millions of products "
    "being listed online every day. Manually assigning the correct category to each "
    "product is a time-consuming and error-prone task. Automating this process using "
    "Natural Language Processing (NLP) and machine learning reduces operational costs, "
    "improves consistency, and enhances the shopping experience for customers."
)
pdf.body(
    "This project builds a text classification system that reads a product description "
    "and predicts its category. The system was trained on a real-world e-commerce "
    "dataset and evaluated using standard classification metrics."
)

pdf.section_title("2. Problem Statement")
pdf.body(
    "E-commerce platforms struggle to categorise large volumes of products accurately "
    "and efficiently. Incorrect categories lead to poor searchability, reduced customer "
    "satisfaction, and lower conversion rates. The challenge is to build a machine "
    "learning model that can automatically and reliably classify a product into the "
    "correct category based solely on its text description."
)

pdf.section_title("3. Objectives")
for obj in [
    "Collect and explore a suitable e-commerce product dataset.",
    "Clean and preprocess the raw text data for machine learning.",
    "Extract numerical features from product descriptions using TF-IDF.",
    "Train and compare three classification algorithms: Multinomial Naive Bayes, "
    "Logistic Regression, and Linear Support Vector Machine (SVM).",
    "Evaluate each model using accuracy, precision, recall, and F1-score.",
    "Select the best-performing model and deploy it for interactive prediction.",
    "Document the entire process in a reproducible Jupyter Notebook and Python script.",
]:
    pdf.bullet(obj)


# -------------------------------------------------------------
# PAGE 4 - DATASET + PREPROCESSING
# -------------------------------------------------------------
pdf.add_page()

pdf.section_title("4. Dataset Description and Source")
pdf.kv("Name:",   "E-Commerce Text Classification Dataset")
pdf.kv("Source:", "Kaggle")
pdf.kv("URL:",
       "https://www.kaggle.com/datasets/saurabhshahane/"
       "ecommerce-text-classification")
pdf.kv("Format:", "CSV, two columns (Category, Text)")
pdf.ln(2)

pdf.sub_title("4.1 Raw Dataset Statistics")
rows = [
    ["Total Records",       "50,425"],
    ["Total Columns",       "2"],
    ["Missing Values",      "1 (in the Text column)"],
    ["Duplicate Rows",      "22,622"],
    ["Records After Clean", "27,715"],
]
pdf.table_header(["Property", "Value"], [100, 80])
for i, r in enumerate(rows):
    pdf.table_row(r, [100, 80], shade=(i % 2 == 0))
pdf.ln(3)

pdf.sub_title("4.2 Category Distribution (after cleaning)")
rows2 = [
    ["Household",              "10,557", "38.1%"],
    ["Books",                  "6,204",  "22.4%"],
    ["Clothing & Accessories", "5,652",  "20.4%"],
    ["Electronics",            "5,302",  "19.1%"],
    ["Total",                  "27,715", "100%"],
]
pdf.table_header(["Category", "Count", "Proportion"], [90, 50, 40])
for i, r in enumerate(rows2):
    pdf.table_row(r, [90, 50, 40], shade=(i % 2 == 0))
pdf.ln(3)

img_dist = os.path.join(GRAPHS, "category_distribution.png")
if os.path.exists(img_dist):
    pdf.insert_image(img_dist, w=165,
        caption="Figure 1 - Category distribution (bar chart and pie chart)")

pdf.section_title("5. Data Preprocessing")
pdf.body(
    "The raw dataset required several cleaning steps before it could be used for "
    "model training. The following transformations were applied in sequence:"
)
for s in [
    "Removed rows with missing Category or Text values (1 row removed).",
    "Stripped leading and trailing whitespace from category labels.",
    "Converted all product descriptions to lowercase.",
    "Removed punctuation, special characters, and non-alphanumeric symbols "
    "using regular expressions.",
    "Collapsed multiple consecutive whitespace characters into a single space.",
    "Removed duplicate rows (22,622 duplicates removed), retaining only "
    "unique records.",
    "Filtered out any rows where Category or cleaned Text was empty.",
]:
    pdf.bullet(s)
pdf.ln(2)
pdf.body(
    "After preprocessing, 27,715 clean records remained out of the original "
    "50,425, representing a 45% reduction primarily due to duplicate removal."
)


# -------------------------------------------------------------
# PAGE 5 - METHODOLOGY
# -------------------------------------------------------------
pdf.add_page()

pdf.section_title("6. Methodology")

pdf.sub_title("6.1 Train / Test Split")
pdf.body(
    "The cleaned dataset was split into a training set (80%, 22,172 records) and a "
    "testing set (20%, 5,543 records). Stratified splitting was used to ensure each "
    "category was represented proportionally in both sets. A fixed random seed (42) "
    "was set for reproducibility."
)

pdf.sub_title("6.2 Feature Extraction - TF-IDF")
pdf.body(
    "Text descriptions were converted into numerical feature vectors using "
    "Term Frequency-Inverse Document Frequency (TF-IDF) vectorisation with the "
    "following configuration:"
)
for item in [
    "Maximum features: 10,000 (top terms by TF-IDF score).",
    "N-gram range: (1, 2) - unigrams and bigrams.",
    "English stop words removed (e.g. 'the', 'is', 'at').",
]:
    pdf.bullet(item)
pdf.body(
    "The resulting feature matrices had shapes of (22,172 x 10,000) for training "
    "and (5,543 x 10,000) for testing. Only the training set was used to fit the "
    "vectoriser; the test set was transformed using the fitted vocabulary to prevent "
    "data leakage."
)

pdf.sub_title("6.3 Classification Algorithms")

pdf.set_font("Helvetica", "B", 10.5)
pdf.set_text_color(*DARK_BLUE)
pdf.cell(0, 7, "Multinomial Naive Bayes (MNB)",
         new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.set_text_color(*BLACK)
pdf.body(
    "A probabilistic classifier based on Bayes' theorem with the assumption of "
    "feature independence. Well-suited to text classification with TF-IDF features "
    "because all feature values are non-negative. Configured with Laplace smoothing "
    "parameter alpha = 0.1.",
    indent=5
)

pdf.set_font("Helvetica", "B", 10.5)
pdf.set_text_color(*DARK_BLUE)
pdf.cell(0, 7, "Logistic Regression (LR)",
         new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.set_text_color(*BLACK)
pdf.body(
    "A linear model that estimates class probabilities using the logistic "
    "function. Extended to multi-class classification using the one-vs-rest "
    "strategy via the lbfgs solver. Configured with max_iter = 1,000.",
    indent=5
)

pdf.set_font("Helvetica", "B", 10.5)
pdf.set_text_color(*DARK_BLUE)
pdf.cell(0, 7, "Linear Support Vector Machine (Linear SVM)",
         new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.set_text_color(*BLACK)
pdf.body(
    "A margin-based classifier that finds the optimal hyperplane separating "
    "classes. LinearSVC was used for efficiency on large sparse feature matrices. "
    "Configured with C = 1.0 and max_iter = 5,000. SVMs perform strongly on "
    "high-dimensional text data.",
    indent=5
)

pdf.sub_title("6.4 Evaluation Metrics")
pdf.body("Each model was evaluated on the held-out test set using:")
metrics_desc = [
    ("Accuracy:",   "Overall proportion of correctly classified samples."),
    ("Precision:",  "Proportion of predicted positives that are truly positive "
                    "(weighted average across classes)."),
    ("Recall:",     "Proportion of actual positives that were correctly identified "
                    "(weighted average)."),
    ("F1-Score:",   "Harmonic mean of precision and recall (weighted average)."),
]
for name, desc in metrics_desc:
    pdf.set_font("Helvetica", "B", 10.5)
    pdf.set_text_color(*DARK_BLUE)
    pdf.set_x(20)
    pdf.cell(32, 6, name)
    pdf.set_font("Helvetica", "", 10.5)
    pdf.set_text_color(*GREY_TEXT)
    pdf.multi_cell(0, 6, desc)
pdf.set_text_color(*BLACK)


# -------------------------------------------------------------
# PAGE 6 - IMPLEMENTATION
# -------------------------------------------------------------
pdf.add_page()

pdf.section_title("7. Implementation")

pdf.sub_title("7.1 Technology Stack")
tech = [
    ("Language",      "Python 3.10"),
    ("Data handling", "Pandas, NumPy"),
    ("ML library",    "Scikit-learn 1.x"),
    ("Visualisation", "Matplotlib, Seaborn"),
    ("Serialisation", "Joblib"),
    ("Notebooks",     "Jupyter Notebook"),
]
pdf.table_header(["Component", "Library / Tool"], [80, 100])
for i, (k, v) in enumerate(tech):
    pdf.table_row([k, v], [80, 100], shade=(i % 2 == 0))
pdf.ln(3)

pdf.sub_title("7.2 Project Structure")
pdf.set_font("Courier", "", 9)
pdf.set_text_color(*GREY_TEXT)
structure = (
    "Ecommerce_Product_Classification/\n"
    "  data/raw/\n"
    "    ecommerceDataset.csv          Dataset (50,425 raw records)\n"
    "    dataset_source.txt            Kaggle source URL\n"
    "  models/\n"
    "    svm_model.pkl                 Saved best model (Linear SVM)\n"
    "    tfidf_vectorizer.pkl          Saved TF-IDF vectoriser\n"
    "  notebooks/\n"
    "    01_data_exploration.ipynb     EDA notebook\n"
    "    02_model_training_and_evaluation.ipynb\n"
    "  results/graphs/\n"
    "    model_accuracy_comparison.png\n"
    "    multinomial_naive_bayes_confusion_matrix.png\n"
    "    logistic_regression_confusion_matrix.png\n"
    "    linear_svm_confusion_matrix.png\n"
    "    reports/  (3 x classification_report.txt)\n"
    "  main.py\n"
    "  requirements.txt"
)
pdf.set_left_margin(18)
pdf.multi_cell(0, 5, structure)
pdf.set_left_margin(15)
pdf.set_text_color(*BLACK)
pdf.ln(2)

pdf.sub_title("7.3 Pipeline Summary")
for i, s in enumerate([
    "Load CSV dataset with pandas; skip malformed lines.",
    "Drop nulls, deduplicate, clean text with regex.",
    "Stratified 80/20 train/test split (random_state=42).",
    "Fit TF-IDF vectoriser on training data; transform both splits.",
    "Train Multinomial Naive Bayes, Logistic Regression, and Linear SVM.",
    "Compute accuracy, precision, recall, F1; print classification reports.",
    "Generate and save confusion matrix PNG for each model.",
    "Generate and save model comparison bar chart.",
    "Save best model and TF-IDF vectoriser as .pkl files.",
    "Interactive loop: user enters description -> model predicts category.",
], 1):
    pdf.set_font("Helvetica", "", 10.5)
    pdf.set_text_color(*GREY_TEXT)
    pdf.set_x(20)
    pdf.cell(8, 6, str(i) + ".")
    pdf.multi_cell(0, 6, s)
pdf.set_text_color(*BLACK)


# -------------------------------------------------------------
# PAGE 7 - RESULTS
# -------------------------------------------------------------
pdf.add_page()

pdf.section_title("8. Results")

pdf.sub_title("8.1 Model Comparison")
pdf.body(
    "All three models were trained on the same 22,172-record training set and "
    "evaluated on the same 5,543-record test set. Results are shown below:"
)
pdf.table_header(
    ["Model", "Accuracy", "Precision", "Recall", "F1-Score"],
    [72, 28, 28, 28, 24]
)
for i, r in enumerate([
    ["Multinomial Naive Bayes", "94.52%", "94.57%", "94.52%", "94.51%"],
    ["Logistic Regression",     "95.27%", "95.30%", "95.27%", "95.27%"],
    ["Linear SVM (best)",       "95.65%", "95.65%", "95.65%", "95.65%"],
]):
    pdf.table_row(r, [72, 28, 28, 28, 24], bold_first=True, shade=(i % 2 == 0))
pdf.ln(3)

pdf.insert_image(
    os.path.join(GRAPHS, "model_accuracy_comparison.png"), w=170,
    caption="Figure 2 - Model performance comparison (all metrics)"
)

pdf.sub_title("8.2 Per-Class Results - Linear SVM (Best Model)")
pdf.body(
    "Precision, recall, and F1-score for each category on the test set "
    "using the best model (Linear SVM):"
)
pdf.table_header(
    ["Category", "Precision", "Recall", "F1-Score", "Support"],
    [72, 28, 28, 28, 24]
)
for i, r in enumerate([
    ["Books",                  "0.96", "0.94", "0.95", "1,241"],
    ["Clothing & Accessories", "0.97", "0.98", "0.97", "1,131"],
    ["Electronics",            "0.94", "0.94", "0.94", "1,060"],
    ["Household",              "0.95", "0.97", "0.96", "2,111"],
    ["Weighted avg",           "0.96", "0.96", "0.96", "5,543"],
]):
    pdf.table_row(r, [72, 28, 28, 28, 24], shade=(i % 2 == 0))
pdf.ln(3)

pdf.sub_title("8.3 Confusion Matrices")
pdf.body(
    "Confusion matrices show the number of correct and incorrect predictions "
    "per category. Diagonal cells represent correct predictions."
)
for safe, label, fig_n in [
    ("multinomial_naive_bayes", "Multinomial Naive Bayes", 3),
    ("logistic_regression",     "Logistic Regression",     4),
    ("linear_svm",              "Linear SVM",              5),
]:
    img = os.path.join(GRAPHS, safe + "_confusion_matrix.png")
    pdf.insert_image(img, w=130,
        caption="Figure " + str(fig_n) + " - Confusion Matrix: " + label)


# -------------------------------------------------------------
# PAGE - DISCUSSION
# -------------------------------------------------------------
pdf.add_page()

pdf.section_title("9. Discussion")

pdf.sub_title("9.1 Overall Performance")
pdf.body(
    "All three models achieved strong classification performance, with accuracy "
    "scores ranging from 94.52% to 95.65%. This demonstrates that TF-IDF features "
    "combined with linear classifiers are well-suited for e-commerce product "
    "categorisation. The high scores across all metrics indicate that the models "
    "generalise well to unseen product descriptions."
)

pdf.sub_title("9.2 Model Comparison Analysis")
pdf.body(
    "Multinomial Naive Bayes achieved 94.52% accuracy. As a probabilistic model "
    "with a strong independence assumption, it performs well on text data but is "
    "slightly limited by its inability to capture correlations between features. "
    "It is the fastest model to train and serves as a solid baseline."
)
pdf.body(
    "Logistic Regression improved accuracy to 95.27%. Its ability to learn feature "
    "weights without the independence assumption of Naive Bayes allows it to model "
    "more complex patterns in the data, explaining the improvement."
)
pdf.body(
    "Linear SVM achieved the best performance across all metrics at 95.65% accuracy. "
    "SVMs are particularly effective on high-dimensional sparse data such as TF-IDF "
    "feature matrices because they maximise the margin between classes. The consistent "
    "scores across precision, recall, and F1 indicate a well-balanced classifier with "
    "no significant bias towards any single category."
)

pdf.sub_title("9.3 Per-Category Analysis")
pdf.body(
    "Clothing & Accessories achieved the highest F1-score (0.97) across all models, "
    "suggesting that product descriptions in this category contain highly distinctive "
    "vocabulary such as fabric types, clothing sizes, and fashion terms."
)
pdf.body(
    "Electronics had the lowest recall (0.94 for SVM), which may be explained by "
    "some overlap in vocabulary with Household appliances (e.g. 'power', 'cable', "
    "'wireless'). Books and Household were also classified reliably."
)

pdf.sub_title("9.4 Limitations")
for lim in [
    "The dataset contains products primarily from one e-commerce platform and may "
    "not generalise to platforms with different naming conventions.",
    "Only four categories are classified. Real-world platforms may have hundreds "
    "of categories, making the task significantly harder.",
    "The current model uses bag-of-words features and does not consider word order "
    "or semantic meaning (no embeddings or transformer models were used).",
    "Duplicate removal reduced the dataset by 45%, which may introduce bias if "
    "certain products were disproportionately duplicated.",
]:
    pdf.bullet(lim)


# -------------------------------------------------------------
# PAGE - CONCLUSION + RECOMMENDATIONS
# -------------------------------------------------------------
pdf.add_page()

pdf.section_title("10. Conclusion")
pdf.body(
    "This project successfully demonstrated the application of NLP and supervised "
    "machine learning to the problem of e-commerce product category classification. "
    "Three classification algorithms - Multinomial Naive Bayes, Logistic Regression, "
    "and Linear SVM - were implemented, evaluated, and compared on a cleaned dataset "
    "of 27,715 product descriptions."
)
pdf.body(
    "Linear SVM emerged as the best-performing model with an accuracy of 95.65%, "
    "precision of 95.65%, recall of 95.65%, and F1-score of 95.65%. All three models "
    "demonstrated strong performance, confirming that TF-IDF features combined with "
    "linear classifiers provide a robust baseline for text classification tasks."
)
pdf.body(
    "The trained Linear SVM model was saved and integrated into an interactive "
    "command-line tool that accepts product descriptions and predicts their category "
    "in real time. Example predictions on new product descriptions confirmed the "
    "model's ability to generalise to unseen data."
)

pdf.section_title("11. Recommendations")
for rec in [
    "Experiment with deep learning approaches such as BERT or DistilBERT, which "
    "capture contextual semantics and may further improve classification accuracy.",
    "Extend the system to handle more product categories to reflect real-world "
    "e-commerce taxonomies.",
    "Collect more training data, particularly for under-represented categories "
    "like Electronics, to reduce inter-category confusion.",
    "Implement a web API or web interface so that the classifier can be integrated "
    "into an actual e-commerce platform.",
    "Explore ensemble methods (e.g. combining Logistic Regression and SVM) to "
    "potentially squeeze out additional performance gains.",
    "Periodically retrain the model as new products are introduced to prevent "
    "concept drift over time.",
]:
    pdf.bullet(rec)


# -------------------------------------------------------------
# PAGE - REFERENCES
# -------------------------------------------------------------
pdf.add_page()

pdf.section_title("12. References")
refs = [
    ("1.", "Shahane, S. (2021). E-Commerce Text Classification Dataset. Kaggle. "
           "https://www.kaggle.com/datasets/saurabhshahane/ecommerce-text-classification"),
    ("2.", "Pedregosa, F., et al. (2011). Scikit-learn: Machine Learning in Python. "
           "Journal of Machine Learning Research, 12, 2825-2830."),
    ("3.", "Joachims, T. (1998). Text categorization with support vector machines: "
           "Learning with many relevant features. Proceedings of ECML 1998. "
           "Springer, Berlin, Heidelberg."),
    ("4.", "Manning, C. D., Raghavan, P., & Schutze, H. (2008). Introduction to "
           "Information Retrieval. Cambridge University Press."),
    ("5.", "Ramos, J. (2003). Using TF-IDF to determine word relevance in document "
           "queries. Proceedings of the first instructional conference on machine "
           "learning, 242(1), 29-48."),
    ("6.", "Bird, S., Klein, E., & Loper, E. (2009). Natural Language Processing "
           "with Python. O'Reilly Media."),
    ("7.", "Zhang, H. (2004). The optimality of naive Bayes. Proceedings of the "
           "seventeenth international Florida artificial intelligence research "
           "society conference (FLAIRS 2004)."),
    ("8.", "McKinney, W. (2010). Data structures for statistical computing in Python. "
           "Proceedings of the 9th Python in Science Conference, 445, 51-56."),
]
for num, text in refs:
    pdf.set_font("Helvetica", "B", 10.5)
    pdf.set_text_color(*DARK_BLUE)
    pdf.set_x(15)
    pdf.cell(10, 6, num)
    pdf.set_font("Helvetica", "", 10.5)
    pdf.set_text_color(*GREY_TEXT)
    pdf.multi_cell(0, 6, text)
    pdf.ln(2)
pdf.set_text_color(*BLACK)

# =============================================================
# SAVE
# =============================================================
pdf.output(OUT)
print("PDF saved: " + OUT)
