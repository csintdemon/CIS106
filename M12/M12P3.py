import os
names = []
scores = []
with open(os.path.join(os.path.dirname(__file__), "scores.txt")) as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        parts = line.split()
        names.append(parts[0])
        scores.append(float(parts[1]))

def display_high_low(names, scores):
    high_var = 0
    high_index = 0
    for i in range(len(scores)):
        if scores[i] > high_var:
            high_var = scores[i]
            high_index = i
    low_var = 999
    low_index = 0
    for i in range(len(scores)):
        if scores[i] < low_var:
            low_var = scores[i]
            low_index = i
    print(f"Highest: {names[high_index]}  {scores[high_index]:.2f}")
    print(f"Lowest:  {names[low_index]}  {scores[low_index]:.2f}")

for i in range(len(names)):
    print(f"{names[i]}  {scores[i]:.2f}")
print("---")
display_high_low(names, scores)
