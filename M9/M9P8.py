def flip_case(s):
    if s.islower():
        return s.upper()
    return s.lower()

answer = input("Continue? (Yes/No): ")
while answer.lower() == "yes":
    s = input("Enter a string: ")
    new = flip_case(s)
    print(f"Original: {s}")
    print(f"New: {new}")
    answer = input("Continue? (Yes/No): ")
