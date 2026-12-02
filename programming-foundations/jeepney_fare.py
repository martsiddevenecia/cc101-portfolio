# jeepney_fare
# Author: Mart Sid D. De Venecia, BSCS 1-1
# Purpose: calculate the total jeepney fare.+

distance = float(input("what is the total distance in kilometers? "))
discount = input("Does the passenger get a discount? ")
if distance >= 4:
    distance -= 4
else:
    distance = 0

fare = 13 + 1.8*(distance)
if discount.upper() == "Y":
    total_fare =  fare - 0.2*(13 + 1.8*(distance))
elif discount.upper() == "N":
    total_fare = fare

print(f"Fare: PHP {total_fare:.2f}")