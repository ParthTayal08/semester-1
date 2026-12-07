# Week 1.3, Session 1: Task 3a

i = 0

while i < 20:
    i = i + 1
    if i % 3 == 0:
        continue
    print(i)

# Add logic using continue so that multiples of 3 are not printed out
# Hint: we discused operators such as % and // in recent weeks

# Hint 2: there are several ways to do this - using truthy/falsey values is the least code

#truthy / falsey values version
i = 0

while i < 20:
    i = i + 1
    if not i % 3:
        continue
    print(i)

#becuase i % 3 is falsey / 0 when i is a multiple of 3 so we are effectvly saying if NOT TRUTHY which means if FALSEY 
#skip the print so we skip the multiples of 3