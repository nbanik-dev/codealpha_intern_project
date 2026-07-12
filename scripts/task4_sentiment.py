"""
TASK 4: Sentiment Analysis
Demonstrates two common approaches:
  A) VADER — lexicon-based, great for short/social-media-style text (reviews, tweets)
  B) TextBlob — simple polarity/subjectivity scoring

Swap `sample_reviews` for a real scraped column (e.g. Amazon reviews,
tweets, or news headlines) — the pipeline stays identical.
"""

import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from textblob import TextBlob

sample_reviews = [
    "Absolutely loved this book, couldn't put it down!",
    "Terrible plot, I want my money back.",
    "It was okay, nothing special but not bad either.",
    "One of the best novels I've read this year, highly recommend!",
    "Boring and way too long. Disappointed.",
    "Decent read, some parts dragged but the ending was great.",
    "Waste of time, poorly written and predictable.",
    "A masterpiece — beautifully written and emotionally powerful.",
]

analyzer = SentimentIntensityAnalyzer()


def classify_vader(text):
    score = analyzer.polarity_scores(text)["compound"]
    if score >= 0.05:
        return "positive", score
    elif score <= -0.05:
        return "negative", score
    return "neutral", score


def classify_textblob(text):
    polarity = TextBlob(text).sentiment.polarity
    if polarity > 0.1:
        return "positive", polarity
    elif polarity < -0.1:
        return "negative", polarity
    return "neutral", polarity


results = []
for review in sample_reviews:
    v_label, v_score = classify_vader(review)
    t_label, t_score = classify_textblob(review)
    results.append({
        "review": review,
        "vader_label": v_label, "vader_score": round(v_score, 3),
        "textblob_label": t_label, "textblob_score": round(t_score, 3),
    })

df = pd.DataFrame(results)
print(df.to_string(index=False))

print("\nSentiment breakdown (VADER):")
print(df.vader_label.value_counts())

df.to_csv("sentiment_results.csv", index=False)
print("\nSaved sentiment_results.csv")
