answer = input("Do you want to do this program? (Yes/No): ")
count = 0
while answer.lower() == "yes":
    last_name = input("Enter last name: ")
    score1 = float(input("Enter first exam score: "))
    score2 = float(input("Enter second exam score: "))
    average = (score1 + score2) / 2
    print(f"{last_name}  {average:.2f}")
    count += 1
    answer = input("Do you want to do this loop again? (Yes/No): ")

print(f"Number of students: {count}")
