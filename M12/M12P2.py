names = ["Yilmaz", "Demir", "Kaya", "Celik", "Sahin", "Aydin", "Yildiz", "Koc", "Acar", "Kurt"]
scores = [85.0, 90.0, 78.0, 92.0, 65.0, 88.0, 70.0, 95.0, 81.0, 76.0]

def display(names, scores):
    for i in range(len(names)):
        print(f"{names[i]}  {scores[i]:.2f}")

def display_reverse(names, scores):
    for i in range(len(names) - 1, -1, -1):
        print(f"{names[i]}  {scores[i]:.2f}")

display(names, scores)
print("---")
display_reverse(names, scores)
