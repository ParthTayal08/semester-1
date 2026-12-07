# Week 1.3, Session 1: Task 1b

fruit = ['apple','pear','banana','orange']

# loop through the list
while fruit:
	print(fruit.pop())


# Why does this work?
#Because a empty list in python is falsey and a list with items is listed as true so when the list eventually become
#es empty the while loop does not run 

# What features of Python does it rely on?