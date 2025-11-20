# Name:
# Roll No:
# Course: BCA
# Semester: 1st
# Subject: Problem Solving with Python
# Assignment: Unit-1 Mini Project
# Title: Student Profile Console App
# Date:

# -------- Task 1: Introduction --------
print("========================================")
print(" Welcome to the Student Profile App ")
print(" This tool collects student details and")
print(" demonstrates Python basics for Unit-1.")
print("========================================\n")

# -------- Task 2: Input & Variables --------
student_name = input("Enter your full name: ")
roll_no = input("Enter your roll number:")
program = input("Enter your program (e.g., BCA): ")
university = input("Enter your university name: ")
city = input("Enter your city: ")
age = int(input("Enter your age: "))
hobby = input("Enter your hobby: ")

print("\n--- Inputs Recorded Successfully ---\n")

# -------- Task 3: Operators Demonstration --------
print("=== Operators Demonstration ===")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("\n--- Arithmetic Operators ---")
print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)
print("Division:", num1 / num2)
print("Modulus:", num1 % num2)
print("Exponent:", num1 ** num2)
print("Floor Division:", num1 // num2)

print("\n--- Assignment Operators ---")
x = 10
print("Initial x =", x)
x += 5
print("After x += 5:", x)
x -= 3
print("After x -= 3:", x)
x *= 2
print("After x *= 2:", x)

print("\n--- Comparison Operators ---")
print("num1 > num2:", num1 > num2)
print("num1 < num2:", num1 < num2)
print("num1 == num2:", num1 == num2)

print("\n--- Logical Operators ---")
print("num1 > 10 and num2 < 10:", num1 > 10 and num2 < 10)
print("num1 > 10 or num2 < 10:", num1 > 10 or num2 < 10)
print("not(num1 > num2):", not(num1 > num2))

print("\n--- Identity Operators ---")
a = 5
b = 5
print("a is b:", a is b)
print("a is not b:", a is not b)

print("\n--- Membership Operators ---")
text_sample = "Hello Python"
print("'P' in text_sample:", 'P' in text_sample)
print("'Z' not in text_sample:", 'Z' not in text_sample)

# -------- Task 4: String Formatting --------
print("\n=== String Formatting & Methods ===")

combined = student_name + " from " + city
print("Concatenation:", combined)

print(f"Using f-string: Student {student_name} is {age} years old.")

print("Escape characters:\nName:\t", student_name, "\nCity:\t", city)

print("\nString Methods:")
print("Upper:", student_name.upper())
print("Lower:", student_name.lower())
print("Title:", student_name.title())
print("Replaced city:", city.replace("a", "@"))
print("Count letter 'a' in your name:", student_name.count("a"))

# -------- Task 5: Final Output (Profile Card) --------
print("\n======================================")
print("         STUDENT PROFILE CARD         ")
print("======================================")
print(f"Name: {student_name}")
print(f"Roll No: {roll_no}")
print(f"Program: {program}")
print(f"University: {university}")
print(f"City: {city}")
print(f"Age: {age}")
print(f"Hobby: {hobby}")
print("======================================")
print("Thank you for using the profile app!")