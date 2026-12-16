"""
Problem: Calculate simple interest using a default rate of 5%.
Concept: Default Arguments
Algorithm:
1. Accept principal, time, and rate.
2. Use 5% when rate is not provided.
3. Calculate simple interest.
4. Display the result.
"""

def simple_interest(principal, time, rate=5):
    si = (principal * rate * time) / 100
    print("Simple Interest:", si)

simple_interest(10000, 2)
