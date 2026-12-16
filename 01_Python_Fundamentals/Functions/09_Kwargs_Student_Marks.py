"""
Problem: Calculate student marks and determine pass or fail.
Concept: Positional, Default, and **kwargs Arguments
Algorithm:
1. Accept student name and default passing marks.
2. Accept subject marks using **kwargs.
3. Calculate total marks.
4. Check whether every subject meets the passing marks.
5. Display the result.
"""

def student(name, passing_marks=40, **kwargs):
    total = sum(kwargs.values())

    print("Student Name:", name)

    for subject, mark in kwargs.items():
        print(subject, ":", mark)

    print("Total Marks:", total)

    if all(mark >= passing_marks for mark in kwargs.values()):
        print("Result: PASS")
    else:
        print("Result: FAIL")

student("Nani", 40, Python=85, SQL=90, Excel=75, Statistics=80)
