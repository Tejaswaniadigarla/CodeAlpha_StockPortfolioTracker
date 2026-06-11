stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 170
}

total_investment = 0
print("=== Stock Portfolio Tracker ===")
n = int(input("Enter number of stocks: "))
for i in range(n):
    print(f"\nStock {i + 1}")

    stock_name = input("Enter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if stock_name in stock_prices:
        price = stock_prices[stock_name]
        investment = price * quantity

        total_investment += investment

        print("Stock Price: $", price)
        print("Investment Value: $", investment)

    else:
        print("Stock not found!")

print("\n===== Portfolio Summary =====")
print("Total Investment Value: $", total_investment)
with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Tracker\n")
    file.write(f"Total Investment Value: ${total_investment}")

print("Result saved successfully in portfolio.txt")