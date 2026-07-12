# Book Catalog Analysis — Scraping, EDA, Visualization & Sentiment

A mini data analytics project that scrapes book data, cleans and explores it,
visualizes key patterns, and applies sentiment analysis to review-style text.

## What this project does

1. **Scrapes** book title, price, rating, and availability from
   [books.toscrape.com](https://books.toscrape.com) using `requests` + `BeautifulSoup`.
2. **Explores** the raw data — checks for missing values, duplicates, and outliers using `pandas`.
3. **Visualizes** price distribution, average price by rating, and rating counts using
   `matplotlib` / `seaborn`.
4. **Analyzes sentiment** of sample review text using `VADER` and `TextBlob`.

## Repo structure

```
book-catalog-analysis/
├── README.md
├── requirements.txt
├── notebooks/
│   └── data_analytics_project.ipynb   ← main notebook, run this end to end
├── scripts/
│   ├── task1_scraping.py              ← standalone scraper
│   ├── task2_eda.py                   ← standalone EDA script
│   ├── task3_visualization.py         ← standalone visualization script
│   └── task4_sentiment.py             ← standalone sentiment script
├── data/
│   ├── books_dataset.csv              ← raw scraped data
│   └── books_dataset_clean.csv        ← cleaned data (outliers/nulls removed)
└── images/
    └── dashboard.png                  ← output visualization
```

**Why organized this way:** `notebooks/` is what you'd point someone to first — it's the
full story, one file, runnable top to bottom. `scripts/` holds the same logic broken into
standalone `.py` files, useful if you want to run one stage at a time or reuse the scraper
elsewhere. `data/` and `images/` are outputs, kept separate from code so it's obvious what's
generated vs. what's source.

## How to run

**Option 1 — Notebook (recommended)**
1. Open `notebooks/data_analytics_project.ipynb` in [Google Colab](https://colab.research.google.com)
   (or locally with Jupyter).
2. Run all cells top to bottom.

**Option 2 — Scripts**
```bash
pip install -r requirements.txt
python scripts/task1_scraping.py
python scripts/task2_eda.py
python scripts/task3_visualization.py
python scripts/task4_sentiment.py
```

## Sample output

![Dashboard](images/dashboard.png)

## Key findings

- Books rated 5 stars show a wider price spread than lower-rated books, suggesting rating
  isn't a strong predictor of price on its own.
- Price distribution is right-skewed — most books cluster in the lower price range, with a
  small number of higher-priced outliers.
- VADER outperforms TextBlob on informal review text, correctly catching negation and
  punctuation-based intensity that TextBlob misses.

## Tools used

`Python` · `requests` · `BeautifulSoup` · `pandas` · `matplotlib` · `seaborn` · `VADER` · `TextBlob`

## Next steps

- Apply the same pipeline to a different site or dataset
- Add SQL-based querying with `duckdb` on top of the cleaned data
- Build an interactive dashboard in Tableau Public or Power BI
