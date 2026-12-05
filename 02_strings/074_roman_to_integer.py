"""
#74  Roman to Integer   [Easy | Must]
Category : Strings  ->  Parsing / Simulation
Link     : https://leetcode.com/problems/roman-to-integer/
Problem  : Convert a Roman numeral string to an integer.

How to run (open a terminal inside the "python" folder):
    python3 02_strings/074_roman_to_integer.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: rewrite the 6 "subtractive" pairs (IV, IX, XL, XC, CD, CM) as plain additions,
#       then every symbol is simply added.  e.g. IV -> IIII
# Time: O(n)   Space: O(n)
def roman_to_int_brute(s):
    values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    s = (s.replace("IV", "IIII").replace("IX", "VIIII")
          .replace("XL", "XXXX").replace("XC", "LXXXX")
          .replace("CD", "CCCC").replace("CM", "DCCCC"))
    total = 0
    for ch in s:
        total += values[ch]
    return total


# ---------------- Approach 2: Optimal (compare with the next symbol) ----------------
# Idea: if a symbol is SMALLER than the one after it, it is subtracted (IV = 5 - 1);
#       otherwise it is added.
# Time: O(n)   Space: O(1)
def roman_to_int_optimal(s):
    values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0
    for i in range(len(s)):
        if i + 1 < len(s) and values[s[i]] < values[s[i + 1]]:
            total -= values[s[i]]           # subtractive case
        else:
            total += values[s[i]]
    return total


# ---------------- Test ----------------
if __name__ == "__main__":
    for s in ("III", "LVIII", "MCMXCIV"):   # expected 3, 58, 1994
        print("Brute  :", roman_to_int_brute(s))
        print("Optimal:", roman_to_int_optimal(s))
