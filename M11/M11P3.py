def commission_and_target(sales):
    if sales > 100000:
        comm = sales * 0.10
    else:
        comm = sales * 0.05
    target = sales * 0.05
    return comm, target

name = input("Enter salesperson last name: ")
sales = float(input("Enter sales: "))

comm, target = commission_and_target(sales)
print(f"{name}  Commission: {comm:.2f}  Next Year Target: {target:.2f}")
