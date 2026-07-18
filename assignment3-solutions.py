# ============================================================
#  ASSIGNMENT 3 — SOLUTIONS
# ============================================================

# ── MCQ ANSWER KEY ──────────────────────────────────────────
# Q1. d  — lambda defines anonymous functions
# Q2. c  — a module is a Python file with .py extension
# Q3. d  — import keyword is used to use modules
# Q4. d  — from math import sqrt
# Q5. a  — IndentationError when blocks are misaligned
# Q6. c  — Exception is the parent of all exceptions
# Q7. a  — except block handles exceptions


# ── Q8 ──────────────────────────────────────────────────────
# introduce() with positional + default argument.

def introduce(name, age=None):
    if age is not None:
        print(f"My name is {name}. I am {age} years old.")
    else:
        print(f"My name is {name}. My age is secret.")

introduce("John", 20)   # My name is John. I am 20 years old.
introduce("John")       # My name is John. My age is secret.


# ── Q9 ──────────────────────────────────────────────────────
# drop_minimum(*args) — remove the minimum value.

def drop_minimum(*args):
    min_val = min(args)
    return [x for x in args if x != min_val]

print(drop_minimum(5, -2, 8, 4, -5, 7, 10))   # [5, -2, 8, 4, 7, 10]


# ── Q10 ─────────────────────────────────────────────────────
# find_max() called from main().

def find_max(a, b, c):
    return max(a, b, c)

def main():
    x = int(input("Enter x: "))
    y = int(input("Enter y: "))
    z = int(input("Enter z: "))
    print(find_max(x, y, z))

main()


# ── Q11 ─────────────────────────────────────────────────────
# Lambda to add two numbers.

add = lambda a, b: a + b
print(add(3, 5))   # 8


# ── Q12 ─────────────────────────────────────────────────────
# Lambda — Celsius to Fahrenheit.

celsius_to_fahrenheit = lambda c: c * 9 / 5 + 32
print(celsius_to_fahrenheit(0))    # 32.0
print(celsius_to_fahrenheit(100))  # 212.0


# ── Q13 ─────────────────────────────────────────────────────
# Create student.txt with exception handling.

try:
    with open("student.txt", "x") as f:   # "x" mode raises FileExistsError
        f.write("Python is easy to learn.\n")
        f.write("File handling is important.\n")
        f.write("Practice makes perfect.\n")
    print("student.txt created successfully.")
except FileExistsError:
    print("Error: student.txt already exists.")
except Exception as e:
    print(f"An error occurred: {e}")


# ── Q14 ─────────────────────────────────────────────────────
# Read student.txt — all content and line-by-line.

# (a) Print all content
print("\n--- All content ---")
with open("student.txt", "r") as f:
    print(f.read())

# (b) Print line-by-line with numbering
print("--- Line by line ---")
with open("student.txt", "r") as f:
    for i, line in enumerate(f, start=1):
        print(f"Line {i}: {line}", end="")
print()


# ── Q15 ─────────────────────────────────────────────────────
# Count total words in student.txt.

with open("student.txt", "r") as f:
    content = f.read()

word_count = len(content.split())
print(f"\nTotal words: {word_count}")   # Total words: 12


# ── Q16 ─────────────────────────────────────────────────────
# Append a new line to student.txt.

with open("student.txt", "a") as f:
    f.write("Python file handling becomes simple with practice.\n")

print("Line appended successfully.")


# ── Q17 ─────────────────────────────────────────────────────
# IndexError handling on a list.

numbers = [7, 4, 0, -2, 3]
print(f"\nnumbers = {numbers}")

try:
    idx = int(input("Enter an index: "))
    print(f"Value at index {idx}: {numbers[idx]}")
except IndexError:
    print(f"Error: Index out of range. Valid range: 0 to {len(numbers)-1}")


# ── Q18 ─────────────────────────────────────────────────────
# See calculator.py and main.py (separate files below).
# They are saved as assignment3_calculator.py and assignment3_main.py.
print("\nQ18: See assignment3_calculator.py and assignment3_main.py")
