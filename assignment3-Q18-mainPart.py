# main.py  —  Assignment 3, Q18
# Place this file in the same directory as calculator.py

import calculator

a = 10
b = 3

print(f"add({a}, {b})      = {calculator.add(a, b)}")
print(f"subtract({a}, {b}) = {calculator.subtract(a, b)}")
print(f"multiply({a}, {b}) = {calculator.multiply(a, b)}")
print(f"divide({a}, {b})   = {calculator.divide(a, b):.4f}")
