import os
names = []
averages = []
with open(os.path.join(os.path.dirname(__file__), "players.txt")) as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        parts = line.split()
        names.append(parts[0])
        averages.append(float(parts[1]))

def display(names, averages):
    for i in range(len(names)):
        print(f"{names[i]}  {averages[i]:.3f}")

def search(name, names, averages):
    for i in range(len(names)):
        if names[i].lower() == name.lower():
            print(f"{names[i]}  {averages[i]:.3f}")
            return
    print("Name not found")

display(names, averages)
print("---")
while True:
    name = input("Enter last name (or q to quit): ")
    if name.lower() == "q":
        break
    search(name, names, averages)
