def discount(qty, price, rate):
    total = qty * price
    amount = total * rate
    discounted = total - amount
    return amount, discounted

qty = int(input("Enter quantity: "))
price = float(input("Enter unit price: "))
rate = float(input("Enter discount rate: "))

disc, discounted = discount(qty, price, rate)
print(f"{'Quantity':<20}{qty:>10}")
print(f"{'Price':<20}${price:>10.2f}")
print(f"{'Discount Amount':<20}${disc:>10.2f}")
print(f"{'Discounted Price':<20}${discounted:>10.2f}")
