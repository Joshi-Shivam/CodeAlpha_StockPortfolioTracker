# CodeAlpha - Stock Portfolio Tracker

A command-line **Stock Portfolio Tracker** built in Python as **Task 2** of the **CodeAlpha Python Programming Internship**. The application allows users to build a stock portfolio interactively, calculates itemized and total investment values, computes weighted average share pricing, and exports a clean summary report to `portfolio.csv`.

---

## Features

- **Predefined Market Pricing:** Uses a built-in dictionary of popular tech stocks and their current unit prices.
- **Interactive Portfolio Builder:** Continuously accepts stock ticker symbols (case-insensitive) and share quantities until the user enters `done`.
- **Automatic Share Aggregation:** Combines quantities automatically if the same stock symbol is entered multiple times in a session.
- **Input Validation:** Handles unknown ticker symbols and rejects non-numeric, zero, or negative share quantities gracefully.
- **Comprehensive Portfolio Summary:** Displays per-stock valuation, total share count, weighted average price per share, and total portfolio investment.
- **CSV Report Export:** Optionally saves the complete itemized breakdown and summary row to `portfolio.csv`.

---

## Available Stocks

| Ticker | Company | Price (USD) |
| :--- | :--- | :---: |
| `AAPL` | Apple Inc. | $180 |
| `TSLA` | Tesla, Inc. | $250 |
| `GOOGL` | Alphabet Inc. | $140 |
| `MSFT` | Microsoft Corporation | $330 |
| `AMZN` | Amazon.com, Inc. | $145 |

---

## Concepts & Tools Used

- **Language:** Python 3
- **Data Structures:** Dictionaries (`stock_prices` lookup table and dynamic `portfolio` aggregation)
- **Control Flow:** `while` and `for` loops with `if-else` input validation
- **Calculations:** Arithmetic aggregation, rounding, and weighted average pricing
- **File Handling:** Standard Python file I/O (`open()`) to generate structured `.csv` output

---

## Project Structure

    CodeAlpha_StockPortfolioTracker/
    ├── main.py          # Core portfolio tracker script
    ├── portfolio.csv    # Sample exported portfolio report
    └── README.md        # Project documentation

---

## How to Run

1. **Clone the repository:**
   `git clone https://github.com/Joshi-Shivam/CodeAlpha_StockPortfolioTracker.git`

2. **Navigate to the project directory:**
   `cd CodeAlpha_StockPortfolioTracker`

3. **Run the application:**
   `python main.py`

---

## Sample Output

### Console Session

    === Stock Portfolio Tracker ===
    Available Stocks:
      AAPL: $180
      TSLA: $250
      GOOGL: $140
      MSFT: $330
      AMZN: $145

    Enter stock symbol (or 'done' to finish): aapl
    Enter quantity for AAPL: 5
    Added 5 shares of AAPL.

    Enter stock symbol (or 'done' to finish): tsla
    Enter quantity for TSLA: 3
    Added 3 shares of TSLA.

    Enter stock symbol (or 'done' to finish): done

    --- Portfolio Summary ---
    AAPL: 5 shares x $180 = $900
    TSLA: 3 shares x $250 = $750

    Total Investment Value: $1650

    Save summary to portfolio.csv? (y/n): y
    Saved to portfolio.csv!

### Exported `portfolio.csv`

| Stock | Quantity | Price | Total |
| :--- | :---: | :---: | :---: |
| AAPL | 5 | 180 | 900 |
| TSLA | 3 | 250 | 750 |
| **Total** | **8** | **206.25** | **1650** |
