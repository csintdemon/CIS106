names = ["Yilmaz", "Demir", "Kaya", "Celik", "Sahin", "Aydin", "Yildiz", "Koc", "Acar", "Kurt"]

def display(names):
    for i in range(len(names)):
        print(names[i])

def display_reverse(names):
    for i in range(len(names) - 1, -1, -1):
        print(names[i])

display(names)
print("---")
display_reverse(names)
