# Read the student's name and marks (out of 100)
name = input("Enter student name: ")
math_marks = float(input("Enter marks in Mathematics: "))
physics = float(input("Enter marks in Physics: "))
english = float(input("Enter marks in English: "))

# Calculate total and percentage
total = math_marks + physics + english
percentage = total / 300 * 100

# Print the result card
print("----------- RESULT CARD -----------")
print(f"Student Name : {name}")
print(f"Total Marks  : {total} / 300")
print(f"Percentage   : {percentage:.2f}%")
print("-----------------------------------")
