# sum_to_n.py
# Author: Mart Sid D. De Venecia, BSCS 1-1
# Purpose: Sum from 1 tp n (for loop)

s = 0
n = int(input("Enter a positive whole number: "))
for i in range(1, n+1):
    s += i
print(f"Sum of 1 to {n} = {s}")