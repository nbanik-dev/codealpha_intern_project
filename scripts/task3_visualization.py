"""
TASK 3: Data Visualization
Input: books_dataset_clean.csv (from Task 2)
Output: dashboard.png — a 4-panel dashboard telling a data story
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("books_dataset_clean.csv")
sns.set_style("whitegrid")

fig, axes = plt.subplots(2, 2, figsize=(13, 10))
fig.suptitle("Book Catalog Overview", fontsize=16, fontweight="bold")

# 1. Price distribution
sns.histplot(df.price_gbp, bins=25, kde=True, ax=axes[0, 0], color="#4C72B0")
axes[0, 0].set_title("Price Distribution")
axes[0, 0].set_xlabel("Price (£)")

# 2. Avg price by rating
avg_price = df.groupby("rating")["price_gbp"].mean().sort_values()
avg_price.plot(kind="barh", ax=axes[0, 1], color="#DD8452")
axes[0, 1].set_title("Average Price by Rating")
axes[0, 1].set_xlabel("Price (£)")

# 3. Rating distribution
sns.countplot(x="rating", data=df, ax=axes[1, 0], palette="viridis", hue="rating", legend=False)
axes[1, 0].set_title("Rating Distribution")

# 4. Price vs rating relationship
sns.boxplot(x="rating", y="price_gbp", data=df, ax=axes[1, 1], palette="magma", hue="rating", legend=False)
axes[1, 1].set_title("Price by Rating")
axes[1, 1].set_ylabel("Price (£)")

plt.tight_layout()
plt.savefig("dashboard.png", dpi=150)
print("Saved dashboard.png")
