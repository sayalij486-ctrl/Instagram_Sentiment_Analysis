from google_play_scraper import reviews, Sort
import pandas as pd

result, continuation_token = reviews(
    'com.instagram.android',
    lang='en',
    country='in',
    sort=Sort.NEWEST,
    count=100
)

df = pd.DataFrame(result)

print(df.head())
print("Total Reviews:", len(df))
df.to_csv("instagram_reviews.csv", index=False, encoding="utf-8-sig")

print("Reviews saved successfully!")
print("\n--- DATASET INFORMATION ---")

print("\nColumn Names:")
print(df.columns.tolist())

print("\nDataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nFirst 10 Reviews:")
print(df[['content', 'score']].head(10))