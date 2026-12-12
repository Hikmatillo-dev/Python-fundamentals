prices = {"apple": 3, "bread": 2, "milk": 5}


print(prices["milk"])
print(len(prices))

prices["tea"] = 7
print(prices)
print(len(prices))

print(prices.get("coffee", "not found"))
print("apple" in prices)

for product, price in prices.items():
    print(product, "costs", price)


