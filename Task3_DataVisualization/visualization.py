"""CodeAlpha Task 3: data visualization with Matplotlib and Seaborn."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR.parent / "Task1_WebScraping" / "data" / "books.csv"
CHART_DIR = BASE_DIR / "charts"

sns.set_theme(style="whitegrid", palette="deep")


def save(fig, filename):
    fig.tight_layout()
    fig.savefig(CHART_DIR / filename, dpi=200, bbox_inches="tight")
    plt.close(fig)


def main():
    CHART_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(DATA_FILE)

    fig, ax = plt.subplots(figsize=(9, 5))
    sns.histplot(df["price_gbp"], bins=25, kde=True, ax=ax)
    ax.set(title="Distribution of Book Prices", xlabel="Price (GBP)", ylabel="Number of books")
    save(fig, "01_price_distribution.png")

    fig, ax = plt.subplots(figsize=(8, 5))
    sns.countplot(data=df, x="rating", ax=ax)
    ax.set(title="Books by Star Rating", xlabel="Star rating", ylabel="Number of books")
    save(fig, "02_books_by_rating.png")

    avg_price = df.groupby("rating", as_index=False)["price_gbp"].mean()
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.barplot(data=avg_price, x="rating", y="price_gbp", ax=ax)
    ax.set(title="Average Price by Star Rating", xlabel="Star rating", ylabel="Average price (GBP)")
    save(fig, "03_average_price_by_rating.png")

    fig, ax = plt.subplots(figsize=(9, 5))
    sns.boxplot(data=df, x="rating", y="price_gbp", ax=ax)
    ax.set(title="Price Spread by Star Rating", xlabel="Star rating", ylabel="Price (GBP)")
    save(fig, "04_price_boxplot_by_rating.png")

    availability = df["availability"].value_counts().reset_index()
    availability.columns = ["availability", "books"]
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.barplot(data=availability, x="books", y="availability", ax=ax)
    ax.set(title="Book Availability", xlabel="Number of books", ylabel="")
    save(fig, "05_availability.png")

    fig, axes = plt.subplots(2, 2, figsize=(14, 9))
    fig.suptitle("Books Dataset Dashboard", fontsize=18, fontweight="bold")
    sns.histplot(df["price_gbp"], bins=25, kde=True, ax=axes[0, 0])
    axes[0, 0].set(title="Price distribution", xlabel="Price (GBP)", ylabel="Books")
    sns.countplot(data=df, x="rating", ax=axes[0, 1])
    axes[0, 1].set(title="Books by rating", xlabel="Star rating", ylabel="Books")
    sns.barplot(data=avg_price, x="rating", y="price_gbp", ax=axes[1, 0])
    axes[1, 0].set(title="Average price by rating", xlabel="Star rating", ylabel="GBP")
    sns.boxplot(data=df, x="rating", y="price_gbp", ax=axes[1, 1])
    axes[1, 1].set(title="Price spread by rating", xlabel="Star rating", ylabel="GBP")
    save(fig, "dashboard.png")

    print(f"Charts saved to {CHART_DIR}")


if __name__ == "__main__":
    main()
