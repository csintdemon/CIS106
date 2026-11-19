def forecast(month, sales):
    m = month[:3].capitalize()
    if m in ("Jan", "Feb", "Mar"):
        pct = 0.10
    elif m in ("Apr", "May", "Jun"):
        pct = 0.15
    elif m in ("Jul", "Aug", "Sep"):
        pct = 0.20
    else:
        pct = 0.25
    return sales * (1 + pct)

answer = input("Continue? (Yes/No): ")
while answer.lower() == "yes":
    name = input("Enter last name: ")
    month = input("Enter month: ")
    sales = float(input("Enter sales: "))
    next_sales = forecast(month, sales)
    print(f"{name}  {month}  {sales:.2f}  Next month: {next_sales:.2f}")
    answer = input("Continue? (Yes/No): ")
