tickets = int(input("Enter number of concert tickets: "))

if tickets >= 25:
    price = 50.00
elif 10 <= tickets <= 24:
    price = 60.00
elif 5 <= tickets <= 9:
    price = 70.00
else:
    price = 75.00

total_cost = tickets * price

print(f"{'Number of Tickets':<20}{tickets:>10}")
print(f"{'Price per Ticket':<20}${price:>9.2f}")
print(f"{'Total Cost':<20}${total_cost:>9.2f}")
