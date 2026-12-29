"""CodeAlpha Task 4: sentiment analysis of Amazon product reviews."""

from collections import Counter
from pathlib import Path
import re

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

BASE_DIR = Path(__file__).parent
DATA_URL = "https://raw.githubusercontent.com/imsreecharan/datasets_/master/amazon_reviews.csv"
DATA_FILE = BASE_DIR / "data" / "amazon_reviews.csv"
OUTPUT_DIR = BASE_DIR / "output"

STOP_WORDS = {
    "the", "and", "for", "that", "with", "this", "was", "are", "have", "has",
    "but", "not", "you", "your", "from", "they", "them", "then", "than",
    "very", "just", "all", "one", "out", "get", "got", "had", "would",
    "there", "their", "what", "when", "which", "will", "been", "were",
}


def rating_label(rating):
    if rating >= 4:
        return "positive"
    if rating <= 2:
        return "negative"
    return "neutral"


def sentiment_label(score):
    if score >= 0.05:
        return "positive"
    if score <= -0.05:
        return "negative"
    return "neutral"


def common_words(texts, limit=15):
    words = []
    for text in texts:
        words.extend(
            word for word in re.findall(r"[a-z']+", str(text).lower())
            if len(word) > 2 and word not in STOP_WORDS
        )
    return Counter(words).most_common(limit)


def main():
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    if DATA_FILE.exists():
        reviews = pd.read_csv(DATA_FILE)
    else:
        reviews = pd.read_csv(DATA_URL)
        reviews.to_csv(DATA_FILE, index=False)

    df = reviews[["reviewText", "overall"]].dropna().copy()
    df.columns = ["review_text", "rating"]
    df = df[df["review_text"].str.strip() != ""].reset_index(drop=True)

    analyzer = SentimentIntensityAnalyzer()
    df["compound_score"] = df["review_text"].apply(
        lambda text: analyzer.polarity_scores(str(text))["compound"]
    )
    df["predicted_sentiment"] = df["compound_score"].apply(sentiment_label)
    df["rating_sentiment"] = df["rating"].apply(rating_label)
    df["review_length_words"] = df["review_text"].str.split().str.len()

    counts = df["predicted_sentiment"].value_counts().reindex(
        ["positive", "neutral", "negative"], fill_value=0
    )
    agreement = (df["predicted_sentiment"] == df["rating_sentiment"]).mean() * 100
    average_score = df.groupby("rating")["compound_score"].mean().round(3)
    positive_words = common_words(df.loc[df["predicted_sentiment"] == "positive", "review_text"])
    negative_words = common_words(df.loc[df["predicted_sentiment"] == "negative", "review_text"])

    df.to_csv(OUTPUT_DIR / "classified_reviews.csv", index=False)
    counts.rename_axis("sentiment").to_frame("reviews").to_csv(OUTPUT_DIR / "sentiment_counts.csv")
    average_score.rename_axis("rating").to_frame("average_compound_score").to_csv(
        OUTPUT_DIR / "average_score_by_rating.csv"
    )

    sns.set_theme(style="whitegrid")
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.barplot(x=counts.index, y=counts.values, ax=ax)
    ax.set(title="Predicted Review Sentiment", xlabel="Sentiment", ylabel="Number of reviews")
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "sentiment_distribution.png", dpi=200, bbox_inches="tight")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 5))
    sns.barplot(x=average_score.index, y=average_score.values, ax=ax)
    ax.axhline(0, color="black", linewidth=1)
    ax.set(title="Average Sentiment Score by Star Rating", xlabel="Star rating", ylabel="VADER compound score")
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "sentiment_by_rating.png", dpi=200, bbox_inches="tight")
    plt.close(fig)

    report = f"""# Sentiment Analysis Report

## Dataset
- Amazon product reviews analyzed: {len(df):,}
- Method: VADER lexicon-based NLP sentiment analysis
- Positive threshold: compound score >= 0.05
- Negative threshold: compound score <= -0.05
- Neutral: scores between -0.05 and 0.05

## Results
- Positive reviews: {counts['positive']:,} ({counts['positive'] / len(df) * 100:.1f}%)
- Neutral reviews: {counts['neutral']:,} ({counts['neutral'] / len(df) * 100:.1f}%)
- Negative reviews: {counts['negative']:,} ({counts['negative'] / len(df) * 100:.1f}%)
- Agreement between VADER sentiment and star-rating label: {agreement:.1f}%
- Average compound score: {df['compound_score'].mean():.3f}

## Common words in positive reviews
{', '.join(word for word, _ in positive_words)}

## Common words in negative reviews
{', '.join(word for word, _ in negative_words)}

## Business insight
Positive reviews show which product qualities customers value, while negative reviews highlight problems that may need product, packaging, delivery or support improvements. Sentiment should be reviewed with the original text because sarcasm and mixed reviews can be misclassified by a lexicon-based method.
"""
    (OUTPUT_DIR / "sentiment_report.md").write_text(report, encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
