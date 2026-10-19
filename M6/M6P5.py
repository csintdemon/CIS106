last_name = input("Enter employee last name: ")
salary = float(input("Enter salary: "))
job_level = int(input("Enter job level: "))

if job_level >= 10:
    rate = 0.25
elif 5 <= job_level <= 9:
    rate = 0.20
else:
    rate = 0.10

bonus = salary * rate

print(f"{'Employee Last Name':<20}{last_name}")
print(f"{'Bonus':<20}${bonus:>10.2f}")
