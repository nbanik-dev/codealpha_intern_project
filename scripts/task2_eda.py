"""
TASK 2: Exploratory Data Analysis (EDA)
Input: books_dataset.csv (from Task 1)
"""

import pandas as pd

df = pd.read_csv("books_dataset.csv")

print("=" * 50)
print("1. STRUCTURE & TYPES")
print("=" * 50)
print(df.info())
print("\nShape:", df.shape)

print("\n" + "=" * 50)
print("2. MISSING VALUES & DUPLICATES")
print("=" * 50)
print(df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())

print("\n" + "=" * 50)
print("3. SUMMARY STATISTICS")
print("=" * 50)
print(df.describe())

print("\n" + "=" * 50)
print("4. QUESTIONS TO ASK / ANSWER")
print("=" * 50)
print("Avg price by rating:\n", df.groupby("rating")["price_gbp"].mean().round(2))
print("\n% out of stock:", round((df.availability == "Out of stock").mean() * 100, 1), "%")

print("\n" + "=" * 50)
print("5. OUTLIER CHECK (price > 3 std from mean)")
print("=" * 50)
mean, std = df.price_gbp.mean(), df.price_gbp.std()
outliers = df[(df.price_gbp - mean).abs() > 3 * std]
print(outliers[["title", "price_gbp"]])

# Clean version for downstream use
df_clean = df[(df.price_gbp - mean).abs() <= 3 * std].dropna(subset=["rating"])
df_clean.to_csv("books_dataset_clean.csv", index=False)
print(f"\nSaved cleaned dataset: {len(df_clean)} rows (removed {len(df) - len(df_clean)})")
