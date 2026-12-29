"""CodeAlpha Task 2: exploratory data analysis of the scraped book dataset."""

from pathlib import Path

import pandas as pd
from scipy.stats import ttest_ind

BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR.parent / "Task1_WebScraping" / "data" / "books.csv"
OUTPUT_DIR = BASE_DIR / "output"


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(DATA_FILE)

    questions = [
        "What is the typical book price?",
        "How are star ratings distributed?",
        "Do highly rated books cost more than lower-rated books?",
        "Are there missing values, duplicates or price outliers?",
    ]

    summary = df[["price_gbp", "rating"]].describe().round(2)
    rating_summary = (
        df.groupby("rating")
        .agg(books=("title", "count"), average_price_gbp=("price_gbp", "mean"),
             median_price_gbp=("price_gbp", "median"))
        .round(2)
    )
    availability = df["availability"].value_counts().rename_axis("availability").to_frame("books")

    q1, q3 = df["price_gbp"].quantile([0.25, 0.75])
    iqr = q3 - q1
    lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    outliers = df[(df["price_gbp"] < lower) | (df["price_gbp"] > upper)]

    high = df.loc[df["rating"] >= 4, "price_gbp"]
    low = df.loc[df["rating"] <= 2, "price_gbp"]
    t_stat, p_value = ttest_ind(high, low, equal_var=False)
    correlation = df["price_gbp"].corr(df["rating"])

    summary.to_csv(OUTPUT_DIR / "summary_statistics.csv")
    rating_summary.to_csv(OUTPUT_DIR / "rating_summary.csv")
    availability.to_csv(OUTPUT_DIR / "availability_summary.csv")
    outliers.to_csv(OUTPUT_DIR / "price_outliers.csv", index=False)

    most_common_rating = int(df["rating"].mode().iloc[0])
    conclusion = (
        "There is statistical evidence of a price difference between the rating groups."
        if p_value < 0.05
        else "There is not enough statistical evidence that highly rated books have a different average price."
    )

    report = f"""# Exploratory Data Analysis Report

## Questions
""" + "\n".join(f"- {question}" for question in questions) + f"""

## Dataset structure
- Rows: {len(df):,}
- Columns: {len(df.columns)} ({', '.join(df.columns)})
- Missing values: {int(df.isna().sum().sum())}
- Duplicate product URLs: {int(df.duplicated('product_url').sum())}

## Main findings
- Average price: £{df['price_gbp'].mean():.2f}
- Median price: £{df['price_gbp'].median():.2f}
- Price range: £{df['price_gbp'].min():.2f} to £{df['price_gbp'].max():.2f}
- Average rating: {df['rating'].mean():.2f} stars
- Most common rating: {most_common_rating} stars
- Price outliers by the IQR rule: {len(outliers)}
- Correlation between price and rating: {correlation:.3f}

## Hypothesis test
- Null hypothesis: highly rated books (4–5 stars) and lower-rated books (1–2 stars) have the same average price.
- Average price, 4–5 stars: £{high.mean():.2f}
- Average price, 1–2 stars: £{low.mean():.2f}
- Welch's t-test: t = {t_stat:.3f}, p = {p_value:.4f}
- Conclusion: {conclusion}

## Data-quality note
The source is a public scraping-practice catalogue, so prices and ratings should be treated as demonstration data rather than live market prices.
"""
    (OUTPUT_DIR / "eda_report.md").write_text(report, encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
