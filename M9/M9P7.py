def operate(a, b, op):
    op = op.upper()
    if op == "A":
        return a + b
    elif op == "S":
        return a - b
    elif op == "M":
        return a * b
    elif op == "D":
        if b == 0:
            return -999
        return a / b
    return 0

answer = input("Continue? (Yes/No): ")
while answer.lower() == "yes":
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    op = input("Enter operation code (A/S/M/D): ")
    result = operate(a, b, op)
    print(f"{a}  {b}  {op}  {result}")
    if op.upper() == "D" and b == 0:
        print("Attempt to divide by zero")
    answer = input("Continue? (Yes/No): ")
