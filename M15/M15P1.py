class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print(f"Employee: {self.name}")
        print(f"Salary: ${self.salary:,.2f}")


class Manager(Employee):
    def long_term_bonus(self):
        return 0.40 * self.salary

    def display(self):
        super().display()
        print(f"Role: Manager")
        print(f"Long Term Bonus (40%): ${self.long_term_bonus():,.2f}")


# Two regular employees
e1 = Employee("Ali Veli", 55000.00)
e2 = Employee("Ayse Demir", 62000.00)

# Two managers
m1 = Manager("Mehmet Kaya", 85000.00)
m2 = Manager("Zeynep Sahin", 92000.00)

print("=" * 40)
print("EMPLOYEES")
print("=" * 40)
e1.display()
print()
e2.display()

print()
print("=" * 40)
print("MANAGERS")
print("=" * 40)
m1.display()
print()
m2.display()
