import os
players = {}
with open(os.path.join(os.path.dirname(__file__), "players.txt")) as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        parts = line.split()
        players[parts[0]] = float(parts[1])

def print_dictionary(players_dict):
    print(f"{'Name':<15}{'Average':>10}")
    print("-" * 25)
    for name in players_dict:
        print(f"{name:<15}{players_dict[name]:>10.3f}")

print_dictionary(players)
