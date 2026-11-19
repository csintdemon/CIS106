def out_door_price(msrp, make, model, ev):
    ev = ev.upper()
    make = make.capitalize()
    model = model.capitalize()
    if make == "Honda" and model == "Accord":
        pct = 0.10
    elif make == "Toyota" and model == "Rav4":
        pct = 0.15
    elif ev == "Y":
        pct = 0.30
    else:
        pct = 0.05
    discounted = msrp * (1 - pct)
    total = discounted * 1.07
    return total, msrp * pct

total_msrp = 0.0
total_sales = 0.0
answer = input("Continue? (Yes/No): ")
while answer.lower() == "yes":
    make = input("Enter make: ")
    model = input("Enter model: ")
    ev = input("Electric vehicle? (Y/N): ")
    msrp = float(input("Enter MSRP: "))
    total, discount = out_door_price(msrp, make, model, ev)
    total_msrp += msrp
    total_sales += total
    print(f"Out the door: {total:.2f}")
    answer = input("Continue? (Yes/No): ")

print(f"Sum MSRP: {total_msrp:.2f}")
print(f"Sum sales price: {total_sales:.2f}")
