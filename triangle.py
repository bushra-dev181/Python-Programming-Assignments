import math
base = float(input("Enter base of triangle: "))
height = float(input("Enter height: "))
area = 1/2 * base * height
print("Area of triangle", area)
hyp = math.sqrt(base**2 + height**2)
print("Length of hypotenuse", hyp)
