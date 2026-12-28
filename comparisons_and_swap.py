a = int(input("Enter a: "))
b = int(input("Enter b: "))
print("a == b :", a == b)
print("a != b :", a != b)
print("a > b :", a > b)
print("a < b :", a < b)
print("a >= b :", a >= b)
print("a <= b :", a <= b)
print("a > 0 and b > 0 :", a > 0 and b > 0)
print("a > b or a == b :", a > b or a == b)
# Swap without a third variable
a = a + b
b = a - b
a = a - b
print("After swapping: a =", a, "b =", b)
