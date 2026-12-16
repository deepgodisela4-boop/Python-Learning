"""
Problem: Calculate a customer's final bill after applying a discount.
Concept: *args and Default Arguments
Algorithm:
1. Accept customer name and multiple product prices.
2. Use a default discount of 10%.
3. Calculate total and discount amount.
4. Calculate and display the final bill.
"""

def bill(name, *prices, discount=10):
    total = sum(prices)
    discount_amount = total * discount / 100
    final_bill = total - discount_amount

    print("Customer Name:", name)
    print("Total Amount:", total)
    print("Discount Amount:", discount_amount)
    print("Final Bill:", final_bill)

bill("Nani", 1000, 2000, 3000)
