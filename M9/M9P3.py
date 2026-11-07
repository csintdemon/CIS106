def mpg(miles, gallons):
    if gallons == 0:
        return 0.0
    return miles / gallons

count = 0
answer = input("Continue? (Yes/No): ")
while answer.lower() == "yes":
    city = input("Enter destination city: ")
    miles = float(input("Enter miles travelled: "))
    gallons = float(input("Enter gallons used: "))
    m = mpg(miles, gallons)
    count += 1
    print(f"{city}  {miles:.2f}  {m:.2f}")
    answer = input("Continue? (Yes/No): ")

print(f"Number of entries: {count}")
