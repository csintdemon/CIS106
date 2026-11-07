def batting_avg(hits, at_bats):
    if at_bats == 0:
        return 0.0
    return hits / at_bats

count = 0
answer = input("Continue? (Yes/No): ")
while answer.lower() == "yes":
    name = input("Enter player last name: ")
    hits = int(input("Enter number of hits: "))
    ab = int(input("Enter at bats: "))
    avg = batting_avg(hits, ab)
    count += 1
    print(f"{name}  {avg:.3f}")
    answer = input("Continue? (Yes/No): ")

print(f"Number of players: {count}")
