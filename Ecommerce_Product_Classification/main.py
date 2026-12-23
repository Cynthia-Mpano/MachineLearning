
import joblib
import re

# Load the saved model and TF-IDF vectorizer
model = joblib.load("models/svm_model.pkl")
tfidf = joblib.load("models/tfidf_vectorizer.pkl")


# Clean product descriptions
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


# Predict product category
def predict_category(description):
    cleaned_description = clean_text(description)
    transformed_text = tfidf.transform([cleaned_description])
    prediction = model.predict(transformed_text)
    return prediction[0]


# Run the application
if __name__ == "__main__":
    print("=" * 45)
    print(" E-COMMERCE PRODUCT CATEGORY CLASSIFIER")
    print("=" * 45)

    while True:
        description = input("\nEnter product description (or type 'exit' to quit): ")

        if description.lower() == "exit":
            print("Thank you for using the classifier!")
            break

        if not description.strip():
            print("Please enter a product description.")
            continue

        category = predict_category(description)

        print("Predicted Category:", category)
