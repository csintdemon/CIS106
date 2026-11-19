total = 0.0
tax = 0.0

def compute(qty, price):
    global total, tax
    total = qty * price
    tax = total * 0.07

qty = int(input("Enter quantity: "))
price = float(input("Enter unit price: "))

compute(qty, price)
print(f"{'Total':<12}${total:>10.2f}")
print(f"{'Tax':<12}${tax:>10.2f}")
