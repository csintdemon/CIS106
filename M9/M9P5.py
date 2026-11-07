def tuition(credits, code):
    code = code.upper()
    rate = 250.00 if code == "I" else 550.00
    return credits * rate

total = 0.0
answer = input("Continue? (Yes/No): ")
while answer.lower() == "yes":
    name = input("Enter student last name: ")
    credits = int(input("Enter credit hours: "))
    code = input("Enter district code (I/O): ")
    t = tuition(credits, code)
    total += t
    print(f"{name}  {t:.2f}")
    answer = input("Continue? (Yes/No): ")

print(f"Total tuition owed: {total:.2f}")
