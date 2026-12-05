"""
#239  Excel Sheet Column Number   [Easy | Must]
Category : Math & Number Theory  ->  Number Basics / Primes / Power
Link     : https://leetcode.com/problems/excel-sheet-column-number/
Problem  : Convert an Excel column title (A, B, ..., Z, AA, AB, ...) to its column number.

How to run (open a terminal inside the "python" folder):
    python3 04_math_and_number_theory/239_excel_sheet_column_number.py
"""

# ---------------- Approach 1: Brute Force (position values with powers of 26) ----------------
# Idea: it is a base-26 number. The rightmost letter is worth 26^0, the next 26^1, ...
#       Add letter_value * 26^position for every letter (A = 1, ..., Z = 26).
# Time: O(n)   Space: O(1)
def title_to_number_brute(column_title):
    total = 0
    n = len(column_title)
    for i, ch in enumerate(column_title):
        value = ord(ch) - ord("A") + 1
        position_from_right = n - 1 - i
        total += value * (26 ** position_from_right)
    return total


# ---------------- Approach 2: Optimal (Horner's method, no powers) ----------------
# Idea: read left to right: result = result * 26 + letter_value. Like reading "123" as
#       ((1 * 10) + 2) * 10 + 3.
# Time: O(n)   Space: O(1)
def title_to_number_optimal(column_title):
    result = 0
    for ch in column_title:
        result = result * 26 + (ord(ch) - ord("A") + 1)
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    for title in ("A", "AB", "ZY", "FXSHRXW"):      # expected 1, 28, 701, 2147483647
        print("Brute  :", title_to_number_brute(title))
        print("Optimal:", title_to_number_optimal(title))
