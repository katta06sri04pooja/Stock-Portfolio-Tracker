# Stock Portfolio Tracker

print("=" * 45)
print("        STOCK PORTFOLIO TRACKER")
print("=" * 45)

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 170
}

# Display available stocks
print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

# Dictionary to store user's portfolio
portfolio = {}

# Variable to store total investment
total_investment = 0

# Number of stocks
n = int(input("\nEnter the number of different stocks: "))

# Get stock details from the user
for i in range(n):
    stock = input("\nEnter Stock Symbol: ").upper()
    quantity = int(input("Enter Quantity: "))

    portfolio[stock] = quantity

print("\n" + "=" * 45)
print("          PORTFOLIO SUMMARY")
print("=" * 45)

# Open a text file to save the report
file = open("portfolio_report.txt", "w")

file.write("STOCK PORTFOLIO REPORT\n")
file.write("=" * 40 + "\n\n")

# Calculate investment
for stock, quantity in portfolio.items():

    if stock in stock_prices:

        price = stock_prices[stock]
        investment = price * quantity

        total_investment += investment

        print(f"\nStock Symbol : {stock}")
        print(f"Price        : ${price}")
        print(f"Quantity     : {quantity}")
        print(f"Investment   : ${investment}")

        file.write(f"Stock Symbol : {stock}\n")
        file.write(f"Price        : ${price}\n")
        file.write(f"Quantity     : {quantity}\n")
        file.write(f"Investment   : ${investment}\n\n")

    else:
        print(f"\n{stock} is not available in the stock list.")
        file.write(f"{stock} is not available.\n\n")

print("\n" + "=" * 45)
print(f"Total Investment Value : ${total_investment}")
print("=" * 45)

file.write("=" * 40 + "\n")
file.write(f"Total Investment Value : ${total_investment}")

file.close()

print("\nPortfolio report has been saved as 'portfolio_report.txt'")