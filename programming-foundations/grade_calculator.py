# grade_calculator.py
# Author: Mart Sid D. De Venecia, BSCS 1-1
# Purpose: Calculate the midterm grading
lab = float(input("Laboratory grade: "))
lecture = float(input("Lecture grade: "))
rating = lab * 0.65 + lecture * 0.35
print(f"Midterm rating: {rating:.2f}")
