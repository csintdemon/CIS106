part_number = input("Enter part number: ")
quantity = int(input("Enter quantity: "))

# Compare as strings for consistency
pn = part_number.strip()
if pn == "10" or pn == "55":
    unit_cost = 1.00
elif pn == "99":
    unit_cost = 2.00
elif pn == "80" or pn == "70":
    unit_cost = 3.00
else:
    unit_cost = 5.00

total_cost = quantity * unit_cost

print(f"{'Part Number':<20}{pn}")
print(f"{'Cost per Unit':<20}${unit_cost:>10.2f}")
print(f"{'Total Cost':<20}${total_cost:>10.2f}")
