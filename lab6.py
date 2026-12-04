
# ============================================================
# LAB 06: NAIVE BAYES CLASSIFIER - SPAM EMAIL DETECTION
# CYS-241L Artificial Intelligence
# ============================================================

# STEP 1: Import Libraries

import pandas as pd
import numpy as np
import re

from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, confusion_matrix

# STEP 2: Load Dataset

print("\n========== STEP 1: LOAD DATASET ==========")

df = pd.read_csv("emails.csv", on_bad_lines="skip")

# Remove spaces from column names
df.columns = df.columns.str.strip()

# Remove rows containing missing values
df = df.dropna()

print("Dataset Shape:", df.shape)

print("\nFirst 5 Rows:")
print(df.head())

# STEP 3: Separate Features and Labels

print("\n========== STEP 2: SEPARATE DATA ==========")

# Remove Email No. because it is only an ID
X = df.drop(columns=["Email No.", "Prediction"])

# Prediction contains the answers
y = df["Prediction"]

# Convert feature columns into numeric values
X = X.apply(pd.to_numeric, errors="coerce")

# Convert labels into numeric values
y = pd.to_numeric(y, errors="coerce")

# Remove any rows that became missing during conversion
valid_rows = X.notna().all(axis=1) & y.notna()

X = X.loc[valid_rows]
y = y.loc[valid_rows]

# Ensure word counts are non-negative
valid_counts = (X >= 0).all(axis=1)

X = X.loc[valid_counts]
y = y.loc[valid_counts]

print("Features Shape:", X.shape)
print("Labels Shape:", y.shape)

print("\nSpam Emails:", (y == 1).sum())
print("Not Spam Emails:", (y == 0).sum())

# STEP 4: Calculate Prior Probabilities

print("\n========== STEP 3: PRIOR PROBABILITIES ==========")

total_emails = len(y)

spam_count = (y == 1).sum()
not_spam_count = (y == 0).sum()

p_spam = spam_count / total_emails
p_not_spam = not_spam_count / total_emails

print("P(Spam):", p_spam)
print("P(Not Spam):", p_not_spam)

# STEP 5: Split Dataset into Training and Testing

print("\n========== STEP 4: TRAIN TEST SPLIT ==========")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

print("Training Emails:", len(X_train))
print("Testing Emails:", len(X_test))

# STEP 6: Create Naive Bayes Model

print("\n========== STEP 5: CREATE MODEL ==========")

# MultinomialNB is suitable for word-count features
model = MultinomialNB()

print("Model: Multinomial Naive Bayes")

# STEP 7: Train Model

print("\n========== STEP 6: TRAIN MODEL ==========")

model.fit(X_train, y_train)

print("Model Trained Successfully!")

# STEP 8: Predict Testing Data

print("\n========== STEP 7: PREDICTIONS ==========")

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("Number of Testing Emails:", len(X_test))
print("Model Accuracy:", accuracy * 100, "%")

# STEP 9: Actual vs Predicted Results

print("\n========== STEP 8: ACTUAL VS PREDICTED ==========")

results = pd.DataFrame({
    "Actual": y_test.values[:5],
    "Predicted": y_pred[:5]
})

print(results)

# STEP 10: Confusion Matrix

print("\n========== STEP 9: CONFUSION MATRIX ==========")

cm = confusion_matrix(y_test, y_pred, labels=[0, 1])

print(cm)

tn, fp, fn, tp = cm.ravel()

print("\nTrue Negative:", tn)
print("False Positive:", fp)
print("False Negative:", fn)
print("True Positive:", tp)

print("\nExplanation:")
print("True Positive: Spam correctly detected.")
print("True Negative: Normal email correctly detected.")
print("False Positive: Normal email marked as Spam.")
print("False Negative: Spam email marked as Normal.")

print("\nFalse Negative can be more harmful because")
print("a dangerous spam email may reach the user's inbox.")

# STEP 11: Extra Analysis - Different Test Sizes

print("\n========== STEP 10: TEST SIZE COMPARISON ==========")

test_sizes = [0.10, 0.20, 0.30, 0.40]

for size in test_sizes:

    X_train_new, X_test_new, y_train_new, y_test_new = train_test_split(
        X,
        y,
        test_size=size,
        random_state=42
    )

    new_model = MultinomialNB()

    new_model.fit(X_train_new, y_train_new)

    predictions = new_model.predict(X_test_new)

    acc = accuracy_score(y_test_new, predictions)

    print("\nTest Size:", size * 100, "%")
    print("Testing Emails:", len(X_test_new))
    print("Accuracy:", acc * 100, "%")

# STEP 12: Find Top 10 Spam and Not Spam Words

print("\n========== STEP 11: IMPORTANT WORDS ==========")

feature_names = np.array(X.columns)

# Get class positions
spam_index = list(model.classes_).index(1)
not_spam_index = list(model.classes_).index(0)

# Get word probabilities
spam_words = model.feature_log_prob_[spam_index]
normal_words = model.feature_log_prob_[not_spam_index]

# Difference between spam and normal probabilities
difference = spam_words - normal_words

# Top 10 Spam words
top_spam = np.argsort(difference)[-10:][::-1]

print("\nTop 10 Spam Words:")

for index in top_spam:
    print(feature_names[index], ":", difference[index])

# Top 10 Not Spam words
top_normal = np.argsort(difference)[:10]

print("\nTop 10 Not Spam Words:")

for index in top_normal:
    print(feature_names[index], ":", difference[index])

# STEP 13: SPAM CHECKER - TASK B

print("\n========== SPAM EMAIL CHECKER ==========")

# Store dataset vocabulary
vocabulary = list(X.columns)

# Create word index dictionary
word_index = {
    word: index for index, word in enumerate(vocabulary)
}

while True:

    text = input(
        "\nEnter a word or complete email (type quit to stop): "
    )

    # Stop program
    if text.lower().strip() == "quit":
        print("Spam Checker Stopped.")
        break

    # Convert text into lowercase words
    words = re.findall(r"\b\w+\b", text.lower())

    # Create 3000 word counts
    email_counts = np.zeros(len(vocabulary))

    known_words = {}

    # Count recognized words
    for word in words:

        if word in word_index:

            index = word_index[word]

            email_counts[index] += 1

            known_words[word] = known_words.get(word, 0) + 1

    # Check if any known word exists
    if not known_words:

        print("\nNo known words found.")
        print("Program cannot decide.")

        continue

    # Convert counts into DataFrame
    new_email = pd.DataFrame(
        [email_counts],
        columns=vocabulary
    )

    # Predict probability
    probabilities = model.predict_proba(new_email)[0]

    spam_probability = probabilities[spam_index] * 100

    not_spam_probability = probabilities[not_spam_index] * 100

    # Predict final result
    prediction = model.predict(new_email)[0]

    # Display recognized words
    print("\nKnown Words Found:")

    for word, count in known_words.items():
        print(word, ":", count)

    # Display probabilities
    print("\nNot Spam Probability:",
          round(not_spam_probability, 2), "%")

    print("Spam Probability:",
          round(spam_probability, 2), "%")

    # Display final result
    if prediction == 1:

        print("\nResult: SPAM")

    else:

        print("\nResult: NOT SPAM")

# ============================================================
# END OF LAB 06
# ============================================================