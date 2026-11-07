def pay_rate(code):
    code = code.upper()
    if code == "L":
        return 25.00
    elif code == "A":
        return 30.00
    elif code == "J":
        return 50.00
    return 0.0

total_gross = 0.0
answer = input("Continue? (Yes/No): ")
while answer.lower() == "yes":
    name = input("Enter last name: ")
    code = input("Enter job code: ")
    hours = float(input("Enter hours worked: "))
    rate = pay_rate(code)
    if hours > 40:
        gross = (40 * rate) + ((hours - 40) * rate * 1.5)
    else:
        gross = hours * rate
    total_gross += gross
    print(f"{name}  {gross:.2f}")
    answer = input("Continue? (Yes/No): ")

print(f"Total gross pay: {total_gross:.2f}")
