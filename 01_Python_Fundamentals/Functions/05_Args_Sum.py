"""
Problem: Calculate the sum of any number of integers.
Concept: Variable-Length Positional Arguments (*args)
Algorithm:
1. Define a function using *args.
2. Calculate the sum of the arguments.
3. Return and display the result.
"""

def addition(*args):
    total = sum(args)
    return total

result = addition(10, 20, 30, 40, 50)
print("Sum:", result)
