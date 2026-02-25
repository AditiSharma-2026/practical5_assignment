# Taking input of prices
prices_input = input("Enter prices of sold items separated by space: ")

# Convert into tuple of floats
prices = tuple(map(float, prices_input.split()))

print("Price Tuple:", prices)

# a) Total number of items sold
print("Total number of items sold:", len(prices))

# b) Price of cheapest item
print("Cheapest item price:", min(prices))

# c) Price of costliest item
print("Costliest item price:", max(prices))

# d) Price list in ascending order
sorted_prices = tuple(sorted(prices))
print("Prices in ascending order:", sorted_prices)

# e) Number of costliest items sold
costliest_price = max(prices)
count = prices.count(costliest_price)
print("Number of costliest items sold:", count)