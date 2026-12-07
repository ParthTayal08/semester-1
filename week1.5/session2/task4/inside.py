# Week 1.5, Session 2: Task 4

# Add a program here that demonstrates use of the __contains__()
# method that you implemented in the Circle class

from circle import Circle

c = Circle(0, 0, 5)
point1 = (1, 1)
point2 = (10, 10)

print(point1 in c)
print(point2 in c)

if point1 in c:
    print("point1 is inside the circle")

if point2 not in c:
    print("point2 is outside the circle")