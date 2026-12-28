a = 10
b = 20
print("Before swapping: a =", a, ", b =", b)

# Method 1: temporary variable
temp = a
a = b
b = temp
print("After method 1: a =", a, ", b =", b)

# Method 2: multiple assignment (swaps them back)
a, b = b, a
print("After method 2: a =", a, ", b =", b)
