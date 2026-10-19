last_name = input("Enter student last name: ")
midterm = float(input("Enter midterm score (0-100): "))
final_exam = float(input("Enter final exam score (0-100): "))

total_exam_points = (0.40 * midterm) + (0.60 * final_exam)

print(f"Student: {last_name}")
print(f"Total exam points: {total_exam_points:.2f}")
