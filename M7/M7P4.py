answer = input("Do you want to do this program? (Yes/No): ")
total_gross = 0.0
count = 0
while answer.lower() == "yes":
    last_name = input("Enter employee last name: ")
    hours = float(input("Enter hours worked: "))
    rate = float(input("Enter rate of pay: "))
    if hours > 40:
        gross = (40 * rate) + ((hours - 40) * rate * 1.5)
    else:
        gross = hours * rate
    total_gross += gross
    count += 1
    print(f"{last_name}  {gross:.2f}")
    answer = input("Do you want to do this loop again? (Yes/No): ")

print(f"Total gross pay: {total_gross:.2f}")
print(f"Number of employees: {count}")
if count > 0:
    print(f"Average pay: {total_gross / count:.2f}")
