#!/usr/bin/env python3
from decimal import Decimal

print("Enter the first number:")
first = Decimal(input())
print("Enter the second number:")
second = Decimal(input())
result = first * second

print(f"{first:f} x {second:f} = {result:f}")
if result > 0:
    print("The result is positive.")
elif result < 0:
    print("The result is negative.")
else:
    print("The result is positive and negative.")
