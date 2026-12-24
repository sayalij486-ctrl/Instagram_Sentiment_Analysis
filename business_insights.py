import pandas as pd

df = pd.read_csv("instagram_reviews_cleaned.csv")

negative_reviews = df[df['sentiment'] == 'Negative']

print("Total Negative Reviews:", len(negative_reviews))

print("\nNegative Review Examples:")

print(negative_reviews[['content', 'score']].head(10))
# Step 2: Complaint Category Analysis

categories = {
    "Login Issues": ["login", "log in", "password", "sign in"],
    "App Performance": ["slow", "crash", "loading", "freeze"],
    "Reels Issues": ["reels", "video", "play"],
    "Account Issues": ["account", "suspended", "blocked", "banned"]
}

print("\n--- CUSTOMER COMPLAINT ANALYSIS ---")

for category, keywords in categories.items():

    pattern = "|".join(keywords)

    count = negative_reviews["cleaned_content"].str.contains(
        pattern,
        case=False,
        na=False,
        regex=True
    ).sum()

    print(category, ":", count)


# Step 3: Business Recommendations

print("\n--- BUSINESS RECOMMENDATIONS ---")

recommendations = {
    "Login Issues": "Improve login and password recovery system.",
    "App Performance": "Improve app speed and reduce crashes.",
    "Reels Issues": "Improve video loading and playback.",
    "Account Issues": "Improve account support and recovery process."
}

for category, recommendation in recommendations.items():

    print("\nProblem:", category)

    print("Recommendation:", recommendation)


# Step 4: Save Business Recommendations

with open("business_recommendations.txt", "w", encoding="utf-8") as file:

    file.write("INSTAGRAM BUSINESS RECOMMENDATIONS\n")

    for category, recommendation in recommendations.items():

        file.write("\nProblem: " + category + "\n")

        file.write("Recommendation: " + recommendation + "\n")

print("\nRecommendations Saved Successfully!")
