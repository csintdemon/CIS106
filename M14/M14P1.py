class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print(f"Employee: {self.name}")
        print(f"Salary: ${self.salary:,.2f}")

    def compute_bonus(self, rate):
        return rate * self.salary


emp = Employee(input("Enter employee name: "), float(input("Enter salary: ")))
emp.display()

rate = float(input("Enter bonus rate (e.g. 0.10 for 10%): "))
bonus = emp.compute_bonus(rate)
print(f"Bonus at rate {rate:.2%}: ${bonus:,.2f}")
