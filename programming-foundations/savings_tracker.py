# savings_tracker.py
# Author: Mart Sid D. De Venecia, BSCS 1-1
# Purpose: Keep track of total savings each day.

saved = 1
total = 0
days = -1

while s != 0:
    s = float(input("Savings today(0 to stop): "))
    total += saved
    days += 1
print(f"Total Saved in {days} days: PHP {total: .2f}")