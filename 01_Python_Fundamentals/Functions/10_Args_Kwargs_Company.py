"""
Problem: Display company details, employee names, and additional information.
Concept: Positional Arguments, *args, and **kwargs
Algorithm:
1. Accept company name and location.
2. Accept multiple employee names using *args.
3. Accept additional company information using **kwargs.
4. Display all information.
"""

def company(name, location, *employees, **info):
    print("Company Name:", name)
    print("Location:", location)

    print("\nEmployee Names:")
    for emp in employees:
        print(emp)

    print("\nCompany Information:")
    for key, value in info.items():
        print(key, ":", value)

company(
    "TCS",
    "Hyderabad",
    "Nani",
    "Rahul",
    "Priya",
    industry="IT",
    established=1968,
    employee_count=500000
)
