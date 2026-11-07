def rewards(points, code):
    code = code.upper()
    if code == "C":
        return points * 2
    elif code == "X":
        return points * 3
    return points * 1.5

answer = input("Continue? (Yes/No): ")
while answer.lower() == "yes":
    points = int(input("Enter number of points: "))
    code = input("Enter redemption code: ")
    rp = rewards(points, code)
    print(f"{points}  {code}  {rp:.2f}")
    answer = input("Continue? (Yes/No): ")
