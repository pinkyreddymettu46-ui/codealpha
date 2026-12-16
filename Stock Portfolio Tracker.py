
# Stock Portfolio Tracker

# Dictionary containing stock names and prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

# Store user investments
portfolio = {}

total_investment = 0

print("================================")
print("     STOCK PORTFOLIO TRACKER")
print("================================")

print("\nAvailable Stocks:")

for stock, price in stock_prices.items():
    print(stock, ":", "$", price)

# Get number of stocks
n = int(input("\nHow many different stocks do you want to buy? "))

# Get stock details
for i in range(n):

    stock = input("\nEnter stock name: ").upper()

    if stock not in stock_prices:
        print("Stock not available!")
        continue

    quantity = int(input("Enter quantity: "))

    if quantity <= 0:
        print("Quantity must be greater than zero!")
        continue

    investment = stock_prices[stock] * quantity

    portfolio[stock] = portfolio.get(stock, 0) + quantity

    total_investment += investment

    print("Investment in", stock, "=", "$", investment)

# Display portfolio
print("\n========== YOUR PORTFOLIO ==========")

for stock, quantity in portfolio.items():
    value = stock_prices[stock] * quantity
    print(stock, "| Quantity:", quantity, "| Value: $", value)

print("\nTotal Investment Value: $", total_investment)

# Save result in a text file
with open("portfolio.txt", "w") as file:
    file.write("STOCK PORTFOLIO TRACKER\n")
    file.write("=======================\n")

    for stock, quantity in portfolio.items():
        value = stock_prices[stock] * quantity
        file.write(
            f"{stock} | Quantity: {quantity} | Value: ${value}\n"
        )

    file.write(f"\nTotal Investment: ${total_investment}")

print("\nPortfolio saved successfully in portfolio.txt")
