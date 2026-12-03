grades = {
    "Yilmaz": [85.0, 78.0, 92.0],
    "Demir": [90.0, 85.0, 88.0],
    "Kaya": [78.0, 75.0, 82.0],
    "Celik": [92.0, 88.0, 90.0],
    "Sahin": [65.0, 70.0, 68.0],
    "Aydin": [88.0, 92.0, 85.0],
    "Yildiz": [70.0, 75.0, 72.0],
    "Koc": [95.0, 92.0, 94.0],
    "Acar": [81.0, 83.0, 80.0],
    "Kurt": [76.0, 74.0, 78.0],
}

def create_averages(grades_dict):
    result = []
    for name in grades_dict:
        g_list = grades_dict[name]
        avg = sum(g_list) / len(g_list)
        result.append([name, avg])
    return result

def class_average_by_grade(grades_dict):
    sums = [0.0, 0.0, 0.0]
    counts = [0, 0, 0]
    for name in grades_dict:
        g_list = grades_dict[name]
        for i in range(3):
            sums[i] += g_list[i]
            counts[i] += 1
    return [sums[i] / counts[i] for i in range(3)]

avg_list = create_averages(grades)

print(f"{'Student':<15}{'Average':>10}")
print("-" * 25)
for item in avg_list:
    print(f"{item[0]:<15}{item[1]:>10.2f}")

print()
print(f"{'Grade':<15}{'Class Average':>15}")
print("-" * 30)
class_avgs = class_average_by_grade(grades)
for i in range(3):
    print(f"{'Grade ' + str(i + 1):<15}{class_avgs[i]:>15.2f}")
