"""
#78  Integer to Roman   [Medium | Should]
Category : Strings  ->  Parsing / Simulation
Link     : https://leetcode.com/problems/integer-to-roman/
Problem  : Convert an integer (1..3999) to a Roman numeral.

How to run (open a terminal inside the "python" folder):
    python3 02_strings/078_integer_to_roman.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: write out the Roman pieces for every digit position (thousands, hundreds,
#       tens, ones) in lookup tables and glue them together.
# Time: O(1)   Space: O(1)
def int_to_roman_brute(num):
    thousands = ["", "M", "MM", "MMM"]
    hundreds = ["", "C", "CC", "CCC", "CD", "D", "DC", "DCC", "DCCC", "CM"]
    tens = ["", "X", "XX", "XXX", "XL", "L", "LX", "LXX", "LXXX", "XC"]
    ones = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]
    return (thousands[num // 1000] + hundreds[(num % 1000) // 100]
            + tens[(num % 100) // 10] + ones[num % 10])


# ---------------- Approach 2: Optimal (Greedy with value/symbol pairs) ----------------
# Idea: list values from biggest to smallest (including 900, 400, 90, 40, 9, 4).
#       For each value, subtract it from num as many times as possible and write its symbol.
# Time: O(1)   Space: O(1)
def int_to_roman_optimal(num):
    pairs = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
             (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
             (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    result = ""
    for value, symbol in pairs:
        while num >= value:
            result += symbol
            num -= value
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    for num in (3, 58, 1994, 3749):         # expected III, LVIII, MCMXCIV, MMMDCCXLIX
        print("Brute  :", int_to_roman_brute(num))
        print("Optimal:", int_to_roman_optimal(num))
