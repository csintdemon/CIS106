def ticket_price(miles):
    if miles >= 30:
        return 12.00
    elif 20 <= miles <= 29:
        return 10.00
    elif 10 <= miles <= 19:
        return 8.00
    return 5.00

total_tickets = 0.0
answer = input("Continue? (Yes/No): ")
while answer.lower() == "yes":
    name = input("Enter last name: ")
    miles = float(input("Enter miles from downtown Chicago: "))
    price = ticket_price(miles)
    total_tickets += price
    print(f"{name}  {miles}  {price:.2f}")
    answer = input("Continue? (Yes/No): ")

print(f"Total ticket price: {total_tickets:.2f}")
