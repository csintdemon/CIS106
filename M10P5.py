def assessed_value(county, market):
    c = county.capitalize()
    if c == "Cook":
        pct = 0.90
    elif c == "Dupage":
        pct = 0.80
    elif c == "Mchenry":
        pct = 0.75
    elif c == "Kane":
        pct = 0.60
    else:
        pct = 0.70
    return market * pct

total_market = 0.0
total_assessed = 0.0
answer = input("Continue? (Yes/No): ")
while answer.lower() == "yes":
    county = input("Enter county: ")
    market = float(input("Enter market value: "))
    av = assessed_value(county, market)
    total_market += market
    total_assessed += av
    print(f"{county}  {market:.2f}  Assessed: {av:.2f}")
    answer = input("Continue? (Yes/No): ")

print(f"Total market value: {total_market:.2f}")
print(f"Total assessed value: {total_assessed:.2f}")
