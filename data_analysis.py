
# ==========================================
# INSTAGRAM REVIEW DATA ANALYSIS
# DAY 4
# ==========================================

import pandas as pd

# Step 1: Load Cleaned Dataset

df = pd.read_csv("instagram_reviews_cleaned.csv")

print("\nDataset Loaded Successfully!")

print("Total Reviews:", len(df))


# Step 2: Average Rating

average_rating = df['score'].mean()

print("\n--- AVERAGE RATING ---")
print("Instagram Average Rating:", round(average_rating, 2))


# Step 3: Rating Analysis

print("\n--- RATING DISTRIBUTION ---")

rating_count = df['score'].value_counts().sort_index()

print(rating_count)


# Step 4: Sentiment Count

print("\n--- SENTIMENT COUNT ---")

sentiment_count = df['sentiment'].value_counts()

print(sentiment_count)


# Step 5: Sentiment Percentage

print("\n--- SENTIMENT PERCENTAGE ---")

sentiment_percentage = (
    df['sentiment'].value_counts(normalize=True) * 100
)

print(sentiment_percentage.round(2))


# Step 6: Rating vs Sentiment

print("\n--- RATING VS SENTIMENT ---")

rating_sentiment = pd.crosstab(
    df['score'],
    df['sentiment']
)

print(rating_sentiment)


# Step 7: Final Analysis Summary

print("\n================================")
print("INSTAGRAM DATA ANALYSIS REPORT")
print("================================")

print("Total Reviews:", len(df))

print("Average Rating:", round(average_rating, 2))

print("\nAnalysis Completed Successfully!")

# Step 8: Common Complaints Analysis

import re
from collections import Counter

print("\n--- COMMON COMPLAINTS ANALYSIS ---")

# Select Negative Reviews

negative_reviews = df[
    df['sentiment'] == 'Negative'
]['cleaned_content'].dropna()

# Combine all Negative Reviews

all_negative_text = " ".join(negative_reviews)

# Extract Words

words = re.findall(r'\b[a-z]{3,}\b', all_negative_text)

# Remove Common Words

stop_words = {
    'the', 'and', 'for', 'this', 'that',
    'with', 'you', 'are', 'was', 'but',
    'not', 'have', 'has', 'had', 'app',
    'instagram', 'its', 'they', 'from',
    'just', 'very', 'can', 'will', 'been',
    'when', 'what', 'why', 'how', 'all',
    'too', 'now', 'there', 'their', 'after'
}

filtered_words = [
    word for word in words
    if word not in stop_words
]

# Count Most Common Words

common_words = Counter(filtered_words)

print("\nTop 15 Common Words in Negative Reviews:")

for word, count in common_words.most_common(15):
    print(word, ":", count)

# Step 9: Data Visualization

import matplotlib.pyplot as plt

# Chart 1: Sentiment Distribution

sentiment_count = df['sentiment'].value_counts()

plt.figure(figsize=(8, 5))

sentiment_count.plot(
    kind='bar',
    title='Instagram Review Sentiment Distribution'
)

plt.xlabel("Sentiment")
plt.ylabel("Number of Reviews")

plt.tight_layout()

plt.savefig("sentiment_chart.png")

plt.show()


# Chart 2: Rating Distribution

rating_count = df['score'].value_counts().sort_index()

plt.figure(figsize=(8, 5))

rating_count.plot(
    kind='bar',
    title='Instagram Review Rating Distribution'
)

plt.xlabel("Star Rating")
plt.ylabel("Number of Reviews")

plt.tight_layout()

plt.savefig("rating_chart.png")

plt.show()

print("\nCharts Created Successfully!")

# Step 10: Business Insights Report

print("\n--- BUSINESS INSIGHTS REPORT ---")

total_reviews = len(df)

positive = (df['sentiment'] == 'Positive').sum()
negative = (df['sentiment'] == 'Negative').sum()
neutral = (df['sentiment'] == 'Neutral').sum()

average_rating = df['score'].mean()

positive_percentage = (positive / total_reviews) * 100
negative_percentage = (negative / total_reviews) * 100
neutral_percentage = (neutral / total_reviews) * 100

print("\n1. Total Reviews:", total_reviews)

print("2. Average Rating:", round(average_rating, 2))

print("3. Positive Reviews:", round(positive_percentage, 2), "%")

print("4. Negative Reviews:", round(negative_percentage, 2), "%")

print("5. Neutral Reviews:", round(neutral_percentage, 2), "%")


# Save Business Insights

report = f"""
INSTAGRAM APP REVIEW ANALYSIS
BUSINESS INSIGHTS REPORT

Total Reviews: {total_reviews}

Average Rating: {average_rating:.2f}/5

Positive Reviews: {positive} ({positive_percentage:.2f}%)

Negative Reviews: {negative} ({negative_percentage:.2f}%)

Neutral Reviews: {neutral} ({neutral_percentage:.2f}%)

Conclusion:
Most collected reviews are Positive.
However, Negative reviews should be examined
to identify user problems and improve the app.
"""

with open("business_insights.txt", "w", encoding="utf-8") as file:
    file.write(report)

print("\nBusiness Insights Report Saved Successfully!")
