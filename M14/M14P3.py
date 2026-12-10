class Student:
    DISTRICT_RATES = {
        "I": 250.00,
        "O": 500.00,
        "X": 800.00,
        "G": 250.00,
    }

    def __init__(self, first_name, last_name, district_code, enrolled_credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code.upper()
        self.enrolled_credits = enrolled_credits

    def compute_tuition(self):
        rate = self.DISTRICT_RATES.get(self.district_code, 500.00)
        return self.enrolled_credits * rate

    def display(self):
        print(f"Student: {self.first_name} {self.last_name}")
        print(f"District Code: {self.district_code}")
        print(f"Enrolled Credits: {self.enrolled_credits}")
        print(f"Tuition Rate: ${self.DISTRICT_RATES.get(self.district_code, 500.00):,.2f}/credit")
        print(f"Tuition Owed: ${self.compute_tuition():,.2f}")


students = [
    Student("Yilmaz", "Kaya", "I", 12),
    Student("Demir", "Sahin", "O", 15),
    Student("Celik", "Aydin", "X", 10),
    Student("Yildiz", "Koc", "G", 14),
]

for s in students:
    s.display()
    print()
