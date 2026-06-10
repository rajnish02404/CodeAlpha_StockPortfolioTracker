# Stock prices stored in a dictionary

stock_prices = {
    "NIFTY": 180,
    "TATA": 250,
    "APPLE": 150,
    "TESLA": 300,
}

total_amount = 0

print("Stock Portfolio Tracker")
print("Available Stocks:", ", ".join(stock_prices.keys()))

number_of_stocks = int(input("How many different stocks do you want to enter? "))

for i in range(number_of_stocks):

    stock_name = input("\nEnter stock name: ").upper()

    if stock_name in stock_prices:

        quantity = int(input("Enter quantity: "))

        investment = stock_prices[stock_name] * quantity

        total_amount += investment

        print("Investment Value =", investment)

    else:
        print("Stock not found in the list.")

print("\nTotal Investment Value =", total_amount)

# Save result to a text file
file = open("portfolio_result.txt", "w")
file.write("Total Investment Value = " + str(total_amount))
file.close()

print("Result saved in portfolio_result.txt"):