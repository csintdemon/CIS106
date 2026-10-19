principle = float(input("Enter principle amount of CD: "))
years = int(input("Enter years to maturity: "))

if principle > 100000 and years == 5:
    rate = 0.06
elif 50000 <= principle <= 100000 and years == 10:
    rate = 0.05
elif 50000 <= principle <= 100000 and years == 5:
    rate = 0.04
else:
    rate = 0.02

interest = principle * rate

print(f"{'Principle':<20}${principle:>12.2f}")
print(f"{'Interest Rate':<20}{rate:.0%}")
print(f"{'First Year Interest':<20}${interest:>12.2f}")
