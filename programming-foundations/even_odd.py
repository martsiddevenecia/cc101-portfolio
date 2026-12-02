# even_odd.py
# Author: Mart Sid D. De Venecia, BSCS 1-1
# Purpose: Check whether the inputted number is even or odd.

n = int(input("Enter a whole number: "))
if n % 2 == 0:
    print(f"{n} is even.")
else:
    print(f"{n} is odd.")