total_bonus = 0.0
with open("employees.txt") as f:
    lines = [line.strip() for line in f if line.strip()]

i = 0
while i < len(lines):
    name = lines[i]
    salary = float(lines[i + 1])
    i += 2
    if salary >= 100000.00:
        rate = 0.20
    elif salary >= 50000.00:
        rate = 0.15
    else:
        rate = 0.10
    bonus = salary * rate
    total_bonus += bonus
    print(f"{name}  {salary:.2f}  {bonus:.2f}")

print(f"Sum of all bonuses: {total_bonus:.2f}")
