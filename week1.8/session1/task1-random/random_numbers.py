import random

# Get user to input how many random numbers they want

count = int(input("How many random numbers do you want? "))
if count < 0:
    raise ValueError("Count must be non-negative.")

# Generate this many random numbers

numbers = [random.random() for _ in range(count)]

# Write the random numbers to a file named random.txt, one number per line

with open("random.txt", "wt") as outfile:
    for number in numbers:
        outfile.write(f"{number}\n")