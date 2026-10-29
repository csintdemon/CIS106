principal = float(input("Enter principal amount: "))
rate = float(input("Enter interest rate: "))

print(f"{'Year':<6}{'Beginning':<15}{'Ending':<15}")
print(f"{'':<6}{'Balance':<15}{'Balance':<15}")

balance = principal
total_interest = 0.0
for year in range(1, 6):
    beg = balance
    interest = beg * rate
    balance = beg + interest
    total_interest += interest
    print(f"{year:<6}${beg:>13,.2f}  ${balance:>13,.2f}")

print(f"Total interest earned: ${total_interest:,.2f}")
