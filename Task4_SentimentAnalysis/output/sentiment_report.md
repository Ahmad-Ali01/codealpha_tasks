# Sentiment Analysis Report

## Dataset
- Amazon product reviews analyzed: 997
- Method: VADER lexicon-based NLP sentiment analysis
- Positive threshold: compound score >= 0.05
- Negative threshold: compound score <= -0.05
- Neutral: scores between -0.05 and 0.05

## Results
- Positive reviews: 838 (84.1%)
- Neutral reviews: 39 (3.9%)
- Negative reviews: 120 (12.0%)
- Agreement between VADER sentiment and star-rating label: 76.3%
- Average compound score: 0.595

## Common words in positive reviews
nook, can, books, kindle, screen, like, great, more, read, it's, use, tablet, good, device, well

## Common words in negative reviews
nook, use, it's, about, can, only, read, screen, bought, other, also, mount, kindle, books, book

## Business insight
Positive reviews show which product qualities customers value, while negative reviews highlight problems that may need product, packaging, delivery or support improvements. Sentiment should be reviewed with the original text because sarcasm and mixed reviews can be misclassified by a lexicon-based method.
