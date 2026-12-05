
# Stock Portfolio Tracker

# Hardcoded dictionary containing stock prices
stock_prices = {
    "TCS": 3500,
    "WIPRO": 500,
    "INFOSYS": 1800,
    "RELIANCE": 1400
}

# Dictionary to store user's portfolio
portfolio = {}

# Get number of stocks
n = int(input("Enter number of stocks you want to buy: "))

# First stock
stock1 = input("Enter first stock name: ").upper()
if stock1 in stock_prices:
    quantity1 = int(input("Enter quantity: "))
    portfolio[stock1] = quantity1
else:
    print("Stock not available")

# Second stock
if n >= 2:
    stock2 = input("Enter second stock name: ").upper()
    if stock2 in stock_prices:
        quantity2 = int(input("Enter quantity: "))
        portfolio[stock2] = quantity2
    else:
        print("Stock not available")

# Third stock
if n >= 3:
    stock3 = input("Enter third stock name: ").upper()
    if stock3 in stock_prices:
        quantity3 = int(input("Enter quantity: "))
        portfolio[stock3] = quantity3
    else:
        print("Stock not available")

# Calculate total investment
total_investment = 0

if stock1 in portfolio:
    total_investment = total_investment + stock_prices[stock1] * portfolio[stock1]

if n >= 2 and stock2 in portfolio:
    total_investment = total_investment + stock_prices[stock2] * portfolio[stock2]

if n >= 3 and stock3 in portfolio:
    total_investment = total_investment + stock_prices[stock3] * portfolio[stock3]

# Display portfolio
print("\n===== MY STOCK PORTFOLIO =====")

print("Portfolio:", portfolio)
print("Total Investment: Rs.", total_investment)
