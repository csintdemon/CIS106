grades = {
    "Yilmaz": 85.0,
    "Demir": 90.0,
    "Kaya": 78.0,
    "Celik": 92.0,
    "Sahin": 65.0,
    "Aydin": 88.0,
    "Yildiz": 70.0,
    "Koc": 95.0,
    "Acar": 81.0,
    "Kurt": 76.0,
}

print(f"{'Student':<15}{'Grade':>10}")
print("-" * 25)
total = 0.0
for name in grades:
    print(f"{name:<15}{grades[name]:>10.2f}")
    total += grades[name]

average = total / len(grades)
print("-" * 25)
print(f"{'Class Average':<15}{average:>10.2f}")
