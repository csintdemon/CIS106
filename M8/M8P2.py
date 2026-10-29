a, b = 1, 1
for _ in range(20):
    print(a)
    a, b = b, a + b
