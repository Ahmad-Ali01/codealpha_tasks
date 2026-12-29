# Exploratory Data Analysis Report

## Questions
- What is the typical book price?
- How are star ratings distributed?
- Do highly rated books cost more than lower-rated books?
- Are there missing values, duplicates or price outliers?

## Dataset structure
- Rows: 1,000
- Columns: 5 (title, price_gbp, rating, availability, product_url)
- Missing values: 0
- Duplicate product URLs: 0

## Main findings
- Average price: £35.07
- Median price: £35.98
- Price range: £10.00 to £59.99
- Average rating: 2.92 stars
- Most common rating: 1 stars
- Price outliers by the IQR rule: 0
- Correlation between price and rating: 0.028

## Hypothesis test
- Null hypothesis: highly rated books (4–5 stars) and lower-rated books (1–2 stars) have the same average price.
- Average price, 4–5 stars: £35.72
- Average price, 1–2 stars: £34.68
- Welch's t-test: t = 1.014, p = 0.3111
- Conclusion: There is not enough statistical evidence that highly rated books have a different average price.

## Data-quality note
The source is a public scraping-practice catalogue, so prices and ratings should be treated as demonstration data rather than live market prices.
