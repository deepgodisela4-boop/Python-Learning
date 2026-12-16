"""
Problem: Calculate employee salary using basic salary, HRA, and default DA.
Concept: Default Arguments
Algorithm:
1. Define a function with basic, HRA, and default DA.
2. Calculate total salary.
3. Display the result.
"""

def salary(basic, hra, da=2000):
    total = basic + hra + da
    print("Total Salary:", total)

salary(20000, 5000)
