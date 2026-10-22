answer = input("Do you want to do this program? (Yes/No): ")
total_discount = 0.0
while answer.lower() == "yes":
    quantity = float(input("Enter quantity: "))
    price = float(input("Enter price: "))
    extended = quantity * price
    if extended > 10000.00:
        discount_percent = 0.25
    else:
        discount_percent = 0.10
    discount_amount = extended * discount_percent
    total = extended - discount_amount
    total_discount += discount_amount
    print(f"Extended Price: {extended:.2f}")
    print(f"Discount Amount: {discount_amount:.2f}")
    print(f"Total: {total:.2f}")
    answer = input("Do you want to do this loop again? (Yes/No): ")

print(f"Sum of all discounts: {total_discount:.2f}")
