purchase_price = float(input("Enter purchase price per share: "))
current_price = float(input("Enter current stock price: "))
quantity = float(input("Enter quantity of stock: "))

value_change = (current_price - purchase_price) * quantity

print(f"Increase (or decrease) of value: ${value_change:.2f}")
