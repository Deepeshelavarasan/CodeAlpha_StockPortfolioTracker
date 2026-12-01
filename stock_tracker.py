    # Stock Portfolio Tracker

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 400,
    "AMZN": 190
}

portfolio = {}
total_investment = 0

print("================================")
print("     STOCK PORTFOLIO TRACKER")
print("================================")

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock} - ₹{price}")

while True:
    stock = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Invalid stock name! Try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

    except ValueError:
        print("Please enter a valid number.")
        continue

    portfolio[stock] = portfolio.get(stock, 0) + quantity

print("\n========== PORTFOLIO SUMMARY ==========")

if not portfolio:
    print("No stocks added.")
else:
    for stock, quantity in portfolio.items():
        price = stock_prices[stock]
        investment = quantity * price
        total_investment += investment

        print(f"{stock}: {quantity} x ₹{price} = ₹{investment}")

    print("---------------------------------------")
    print(f"Total Investment: ₹{total_investment}")

    # Save portfolio to a text file
    with open("portfolio.txt", "w") as file:
        file.write("STOCK PORTFOLIO SUMMARY\n")

        for stock, quantity in portfolio.items():
            price = stock_prices[stock]
            investment = quantity * price
            file.write(
                f"{stock}: {quantity} x ₹{price} = ₹{investment}\n"
            )

        file.write(f"\nTotal Investment: ₹{total_investment}")

    print("\nPortfolio saved successfully!")
    print("=======================================")