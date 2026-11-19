def compute(s1, s2, s3):
    total = s1 + s2 + s3
    avg = total / 3
    return total, avg

name = input("Enter student last name: ")
s1 = float(input("Enter exam 1: "))
s2 = float(input("Enter exam 2: "))
s3 = float(input("Enter exam 3: "))

total, avg = compute(s1, s2, s3)
print(f"{name}  Total: {total:.2f}  Average: {avg:.2f}")
