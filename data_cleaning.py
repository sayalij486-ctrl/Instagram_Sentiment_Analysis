
# ==========================================
# INSTAGRAM REVIEW SENTIMENT ANALYSIS
# Data Cleaning + NLP
# ==========================================

# Step 1: Import Libraries

import pandas as pd
import re

from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer


# Step 2: Load Original Dataset

df = pd.read_csv("instagram_reviews.csv")

print("\nDataset Loaded Successfully!")

print("\nOriginal Dataset Shape:")
print(df.shape)


# Step 3: Check Missing Values

print("\n--- MISSING VALUES ---")

print(df.isnull().sum())

print("\nMissing Reviews:")
print(df['content'].isnull().sum())

print("\nMissing Ratings:")
print(df['score'].isnull().sum())


# Step 4: Check Duplicate Reviews

print("\n--- DUPLICATE ANALYSIS ---")

print("Duplicate Review IDs:")
print(df.duplicated(subset=['reviewId']).sum())


# Step 5: Remove Duplicate Review IDs

df_clean = df.drop_duplicates(
    subset=['reviewId'],
    keep='first'
).copy()

print("\nOriginal Rows:", len(df))
print("Cleaned Rows:", len(df_clean))
print("Removed Rows:", len(df) - len(df_clean))


# Step 6: Text Cleaning Function

def clean_text(text):

    text = str(text)

    text = text.lower()

    text = re.sub(r'http\S+|www\S+', '', text)

    text = re.sub(r'\s+', ' ', text)

    text = text.strip()

    return text


# Step 7: Apply Text Cleaning

df_clean['cleaned_content'] = (
    df_clean['content']
    .fillna('')
    .apply(clean_text)
)

print("\n--- TEXT CLEANING RESULTS ---")

print(
    df_clean[['content', 'cleaned_content']].head(10)
)


# Step 8: Create Sentiment Analyzer

analyzer = SentimentIntensityAnalyzer()


# Step 9: Sentiment Analysis Function

def get_sentiment(text):

    if not text.strip():
        return "Neutral"

    scores = analyzer.polarity_scores(text)

    compound = scores['compound']

    if compound >= 0.05:
        return "Positive"

    elif compound <= -0.05:
        return "Negative"

    else:
        return "Neutral"


# Step 10: Apply Sentiment Analysis

df_clean['sentiment'] = (
    df_clean['cleaned_content']
    .apply(get_sentiment)
)

print("\n--- SENTIMENT ANALYSIS RESULTS ---")

print(
    df_clean[['cleaned_content', 'sentiment']].head(10)
)


# Step 11: Count Sentiments

print("\n--- SENTIMENT SUMMARY ---")

print(df_clean['sentiment'].value_counts())


# Step 12: Save Final Cleaned Dataset

df_clean.to_csv(
    "instagram_reviews_cleaned.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n================================")
print("PROJECT DATA PROCESSING COMPLETE!")
print("================================")

print("Total Reviews:", len(df_clean))

print("Final CSV Saved Successfully!")
