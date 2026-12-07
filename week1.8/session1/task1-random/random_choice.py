import random

# Read names from a file

with open("names.txt") as infile:
    names = [ line.strip() for line in infile ]

# Ask user to enter a number, then randomly choose that many names
# from the list, avoiding any duplicate choices

try:
    count = int(input(f"How many names to choose (0-{len(names)})? "))
except ValueError:
    raise SystemExit("Please enter a valid whole number.")

if not (0 <= count <= len(names)):
    raise SystemExit(f"Number must be between 0 and {len(names)}.")

chosen = random.sample(names, count) 

# Display the chosen names, one per line

for name in chosen:
    print(name)

