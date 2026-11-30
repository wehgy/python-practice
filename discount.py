prices = [10.00, 15.00, 20.00, 25.00]
discount = 0.15

# Loop through prices and print both the original and discounted price for each
for original_prices in prices:
    print("Original prices", original_prices)

for discounted_prices in prices:
    print("Discounted:",(float(discounted_prices * (1 - 0.15))))
