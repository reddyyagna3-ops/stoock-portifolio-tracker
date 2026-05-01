def stock_portfolio_tracker():
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOGL": 150,
        "AMZN": 175,
        "MSFT": 400
    }

    portfolio = {}
    total_value = 0

    print("--- Stock Portfolio Tracker ---")
    print(f"Available stocks and prices: {stock_prices}")
    while True:
        symbol = input("\nEnter stock symbol to add (or type 'done' to finish): ").upper()
        
        if symbol == 'DONE':
            break
        
        if symbol in stock_prices:
            try:
                quantity = int(input(f"Enter quantity for {symbol}: "))
                if quantity < 0:
                    print("Quantity cannot be negative.")
                    continue
                portfolio[symbol] = portfolio.get(symbol, 0) + quantity
                print(f"Added {quantity} shares of {symbol}.")
            except ValueError:
                print("Invalid input! Please enter a number for quantity.")
        else:
            print("Stock not found in our price list. Please try AAPL, TSLA, etc.")
    print("\n--- Your Portfolio Summary ---")
    summary_lines = []
    summary_lines.append("Symbol | Quantity | Price | Total Value")
    summary_lines.append("-" * 40)

    for symbol, qty in portfolio.items():
        price = stock_prices[symbol]
        stock_total = qty * price
        total_value += stock_total
        line = f"{symbol:6} | {qty:8} | ${price:5} | ${stock_total:10}"
        summary_lines.append(line)
        print(line)

    final_total = f"\nTotal Investment Value: ${total_value}"
    summary_lines.append(final_total)
    print(final_total)
    save_choice = input("\nDo you want to save this report to a file? (y/n): ").lower()
    if save_choice == 'y':
        with open("portfolio_report.txt", "w") as file:
            for line in summary_lines:
                file.write(line + "\n")
        print("Report saved successfully as 'portfolio_report.txt'!")

if __name__== "__main__":
    stock_portfolio_tracker()