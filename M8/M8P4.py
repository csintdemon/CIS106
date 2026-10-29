total_ext = 0.0
count = 0
with open("items.txt") as f:
    lines = [line.strip() for line in f if line.strip()]

i = 0
while i < len(lines):
    item = lines[i]
    qty = int(lines[i + 1])
    price = float(lines[i + 2])
    i += 3
    ext = qty * price
    total_ext += ext
    count += 1
    print(f"{item}  {qty}  {price:.2f}  {ext:.2f}")

print(f"Sum of all extended prices: {total_ext:.2f}")
print(f"Number of orders: {count}")
if count > 0:
    print(f"Average order: {total_ext / count:.2f}")
