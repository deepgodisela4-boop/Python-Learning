"""
Problem: Accept and display employee details using **kwargs.
Concept: Variable-Length Keyword Arguments (**kwargs)
Algorithm:
1. Define a function using **kwargs.
2. Iterate through the key-value pairs.
3. Display each employee detail.
"""

def employee(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

employee(
    name="Nani",
    age=22,
    salary=30000,
    department="IT",
    designation="Developer"
)
