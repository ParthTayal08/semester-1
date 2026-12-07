# Worksheet 1.2: Task 1 Solution
import sys #this is so that we can use the sys.exit function later
Error_Message = "Error: Grade must be an integer between 0 and 100"

text = input("Enter a grade (0-100): ")

if not text.isdecimal():
    sys.exit(Error_Message)

grade = int(text)

if grade > 100:
    sys.exit(Error_Message)

if grade >= 70:
    result = "Distinction"
elif grade >= 40:
    result = "Pass"
else:
    result = "Fail"

print(f"{grade} is a {result}")