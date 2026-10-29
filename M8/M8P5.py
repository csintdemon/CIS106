total_tuition = 0.0
count = 0
with open("students.txt") as f:
    lines = [line.strip() for line in f if line.strip()]

i = 0
while i < len(lines):
    name = lines[i]
    code = lines[i + 1]
    credits = int(lines[i + 2])
    i += 3
    rate = 250.00 if code == "I" else 500.00
    tuition = credits * rate
    total_tuition += tuition
    count += 1
    print(f"{name}  {credits}  {tuition:.2f}")

print(f"Sum of all tuition: {total_tuition:.2f}")
print(f"Number of students: {count}")
