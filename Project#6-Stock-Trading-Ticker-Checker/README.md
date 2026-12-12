# Project #6 – Stock Trading News Alert

A Python script that checks a stock's daily prices with the Alpha Vantage API and shows how much the price moved between the last two trading days. The goal is for it to grab the latest news about the company when the price moves a lot, and send those headlines as text messages.

## What it does right now

- Gets the daily prices for a stock (Tesla, `TSLA`, by default)
- Prints the newest trading day's open, high, low, close and volume
- Compares the last two closing prices and shows the percent change with 🔺 or 🔻

Example output (made-up numbers):

```
TSLA — 2026-12-11
Open:   $412.50
High:   $420.10
Low:    $405.30
Close:  $418.75
Volume: 84,213,000
TSLA: 🔺1.52%
```

## Project structure

```
Project#6-Stock-Trading-New-Alert/
├── main.py            # the script
├── requirements.txt   # libraries the project needs
├── explanation.txt    # line-by-line explanation of main.py
└── README.md          # this file
```

## Setup

1. **Install Python 3** from [python.org](https://www.python.org/downloads/) if you don't have it.

2. **Install the required libraries.** Open a terminal in this folder and run:

   ```
   pip install -r requirements.txt
   ```

3. **Get a free Alpha Vantage API key** at [alphavantage.co](https://www.alphavantage.co/support/#api-key) and put it in `main.py`:

   ```python
   STOCK_API_KEY = "your_key_here"
   ```

4. **Run the script:**

   ```
   python main.py
   ```

## Changing the stock

Edit these two lines at the top of `main.py`:

```python
STOCK_NAME = "TSLA"
COMPANY_NAME = "Tesla Inc"
```

For example, use `"AAPL"` and `"Apple Inc"` for Apple.

## Built with

- [Python](https://www.python.org/)
- [requests](https://pypi.org/project/requests/) – sends requests to the APIs
- [Alpha Vantage API](https://www.alphavantage.co/) – stock prices
- [News API](https://newsapi.org/) – news articles (coming next)
- [Twilio](https://www.twilio.com/) – text messages (coming next)

## Next steps

- [ ] If the price changes by more than 5%, get news about the company
- [ ] Use the News API to get the first 3 articles
- [ ] Format each article as a headline and short summary
- [ ] Send each article as a text message with Twilio

## Notes

- The free Alpha Vantage plan has a daily request limit, so don't run the script over and over.
- Keep your API keys private. Don't commit real keys to GitHub.
