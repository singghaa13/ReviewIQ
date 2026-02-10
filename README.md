# ReviewIQ - Sentiment Analysis & text Mining

## Project Overview
**ReviewIQ** is a Machine Learning project designed to analyze customer reviews for **BestBuy products** (specifically Sony WH-1000XM5 headphones). It leverages Natural Language Processing (NLP) to extract insights, classify sentiment, and identify product issues from raw text data.

This solution was built for the **HanuAi ML Assessment** and includes:
1.  **Web Scraping**: Automating data collection from BestBuy.ca.
2.  **Sentiment Analysis**: Using HuggingFace Transformers (BERT) to classify reviews as Positive, Neutral, or Negative.
3.  **Exploratory Data Analysis (EDA)**: Visualizing trends, ratings, and review length.
4.  **Text Mining**: Extracting keywords, entities (NER), and modeling topics (LDA) to find root causes of customer dissatisfaction (e.g., "Battery", "Connectivity").

## Project Structure
- **`bestbuy_scraper.ipynb`**: Notebook to scrape reviews from BestBuy.ca.
- **`sentiment_analysis.ipynb`**: Notebook that reads the raw data (`Hanuai task2 assignment.csv`), applies a BERT model to analyze sentiment, and maps it to business categories (Highly Satisfied, etc.).
- **`eda_text_mining.ipynb`**: Notebook for deep-dive analysis, generating word clouds, topic models, and visual insights.
- **`data/`**: Folder containing the raw CSV and generated output CSVs.
- **`business_report.md`**: A summary report of the findings and business recommendations.

## Prerequisites
You need **Python 3.8+** installed.

## Installation
1.  Open your terminal or command prompt in this folder.
2.  Install the required dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Download the Spacy English model (for Named Entity Recognition):
    ```bash
    python -m spacy download en_core_web_sm
    ```

## How to Run
Follow these steps in order:

### 1. (Optional) Run the Scraper
If you want to collect fresh data from BestBuy:
- Open `bestbuy_scraper.ipynb`.
- Run all cells.
- This will save `data/bestbuy_reviews.csv`.
*(Note: Since you provided `Hanuai task2 assignment.csv`, you can skip this step and use your real data directly.)*

### 2. Run Sentiment Analysis
- Open `sentiment_analysis.ipynb`.
- Run all cells.
- It will load your `Hanuai task2 assignment.csv`, classify the sentiments, and save a new file: `data/bestbuy_sentiment_output.csv`.

### 3. Run EDA & Text Mining
- Open `eda_text_mining.ipynb`.
- Run all cells.
- It will use the data from the previous step to generate visualizations, word clouds, and topic models.
- It saves the final tagged data to `data/text_mining_output.csv`.

## Business Insights
Check `business_report.md` for a high-level executive summary of what the data tells us about the product.
