def handicap_stats(g1, g2, g3):
    avg = (g1 + g2 + g3) / 3
    handicap = (200 - avg) * 0.8
    return avg, avg + handicap

name = input("Enter bowler last name: ")
g1 = float(input("Enter game 1: "))
g2 = float(input("Enter game 2: "))
g3 = float(input("Enter game 3: "))

avg, avg_h = handicap_stats(g1, g2, g3)
print(f"{name}  Average: {avg:.2f}  Average with Handicap: {avg_h:.2f}")
