def compute_total(qty, price):
    total = qty * price
    if total > 10000.00:
        total *= 0.90
    return total

total_ext = 0.0
answer = input("Continue? (Yes/No): ")
while answer.lower() == "yes":
    qty = int(input("Enter quantity: "))
    price = float(input("Enter price: "))
    ext = compute_total(qty, price)
    total_ext += ext
    print(f"{qty:<10}{price:>10.2f}{ext:>12.2f}")
    answer = input("Continue? (Yes/No): ")

print(f"Total extended price: {total_ext:.2f}")
