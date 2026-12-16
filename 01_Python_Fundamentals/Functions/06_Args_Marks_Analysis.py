"""
Problem: Calculate total, average, highest, and lowest subject marks.
Concept: *args
Algorithm:
1. Accept multiple marks using *args.
2. Calculate total and average.
3. Find highest and lowest marks.
4. Display all results.
"""

def marks(*args):
    total = sum(args)
    average = total / len(args)
    highest = max(args)
    lowest = min(args)

    print("Total Marks:", total)
    print("Average Marks:", average)
    print("Highest Marks:", highest)
    print("Lowest Marks:", lowest)

marks(85, 90, 78, 95, 88)
