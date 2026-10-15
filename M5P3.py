num_books = int(input("Enter number of books to order: "))
cost_per_book = float(input("Enter cost per book: "))

order_total = num_books * cost_per_book

if order_total > 50:
    shipping = 0.00
else:
    shipping = 25.00

print(f"Order total: ${order_total:.2f}")
print(f"Shipping charge: ${shipping:.2f}")
