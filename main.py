def track_portfolio():
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOGL": 140,
        "MSFT": 330,
        "AMZN": 145
    }
    portfolio = {}

    print("=== Stock Portfolio Tracker ===")
    print("Available Stocks:")
    for symbol, price in stock_prices.items():
        print(f"  {symbol}: ${price}")
    print()

    while True:
        symbol = input("Enter stock symbol (or 'done' to finish): ").strip().upper()

        if symbol == "DONE":
            break

        if symbol not in stock_prices:
            print("Stock not found. Choose from the list above.\n")
            continue

        qty_input = input(f"Enter quantity for {symbol}: ").strip()
        if not qty_input.isdigit() or int(qty_input) <= 0:
            print("Invalid quantity. Enter a positive number.\n")
            continue

        portfolio[symbol] = portfolio.get(symbol, 0) + int(qty_input)
        print(f"Added {qty_input} shares of {symbol}.\n")

    if not portfolio:
        print("No stocks added. Exiting.")
        return

    print("\n--- Portfolio Summary ---")
    total_investment = 0
    total_shares = 0
    lines = ["Stock,Quantity,Price,Total"]

    for symbol, qty in portfolio.items():
        price = stock_prices[symbol]
        value = price * qty
        total_investment += value
        total_shares += qty
        print(f"{symbol}: {qty} shares x ${price} = ${value}")
        lines.append(f"{symbol},{qty},{price},{value}")

    avg_price = round(total_investment / total_shares, 2)
    if avg_price.is_integer():
        avg_price = int(avg_price)

    print(f"\nTotal Investment Value: ${total_investment}")
    lines.append(f"Total,{total_shares},{avg_price},{total_investment}")

    save = input("\nSave summary to portfolio.csv? (y/n): ").strip().lower()
    if save == "y":
        with open("portfolio.csv", "w") as file:
            file.write("\n".join(lines))
        print("Saved to portfolio.csv!")


if __name__ == "__main__":
    track_portfolio()