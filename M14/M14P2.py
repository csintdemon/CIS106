class Student:
    def __init__(self, first_name, last_name, district_code, enrolled_credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code
        self.enrolled_credits = enrolled_credits

    def compute_tuition(self):
        if self.district_code == "I":
            rate = 250.00
        else:
            rate = 500.00
        return self.enrolled_credits * rate

    def display(self):
        print(f"Student: {self.first_name} {self.last_name}")
        print(f"District Code: {self.district_code}")
        print(f"Enrolled Credits: {self.enrolled_credits}")
        print(f"Tuition Owed: ${self.compute_tuition():,.2f}")


s1 = Student("Kaya", "Sahin", "I", 12)
s1.display()
print()
s2 = Student("Celik", "Aydin", "O", 15)
s2.display()
