# stock_tracker.py
import csv
import os

PRICES = {
    "AAPL": 180.0,
    "TSLA": 250.0,
    "GOOG": 150.0,
    "MSFT": 300.0,
    "AMZN": 120.0
}

OUTPUT_CSV = "portfolio.csv"

def get_input_portfolio():
    print("Enter your stocks. Type 'done' when finished.")
    portfolio = {}
    while True:
        symbol = input("Stock symbol (e.g. AAPL): ").strip().upper()
        if not symbol:
            continue
        if symbol == "DONE":
            break
        qty_s = input("Quantity: ").strip()
        if qty_s.lower() == "done":
            break
        try:
            qty = float(qty_s)
        except ValueError:
            print("Enter a numeric quantity.")
            continue
        portfolio[symbol] = portfolio.get(symbol, 0) + qty
    return portfolio

def evaluate(portfolio):
    total = 0.0
    rows = []
    for sym, qty in portfolio.items():
        price = PRICES.get(sym)
        if price is None:
            print(f"Price for {sym} not found in hardcoded dictionary. Using 0.0.")
            price = 0.0
        value = qty * price
        rows.append((sym, qty, price, value))
        total += value
    return rows, total

def save_csv(rows, total, filename=OUTPUT_CSV):
    header = ["symbol", "quantity", "price", "value"]
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        for r in rows:
            writer.writerow(r)
        writer.writerow([])
        writer.writerow(["TOTAL", "", "", total])
    print(f"Saved portfolio to {filename}")

def main():
    print("Simple Stock Portfolio Tracker")
    print("Hardcoded prices:", PRICES)
    portfolio = get_input_portfolio()
    if not portfolio:
        print("No stocks entered. Exiting.")
        return
    rows, total = evaluate(portfolio)
    print("\nSummary:")
    for sym, qty, price, value in rows:
        print(f"{sym}: qty={qty} × price={price} => value={value:.2f}")
    print(f"Total investment: {total:.2f}")
    save = input("Save to CSV? (y/n): ").strip().lower()
    if save == "y":
        save_csv(rows, total)
    else:
        print('Thanks for your perticipation!')

if __name__ == "__main__":
    main()
