"""
#77  String to Integer (atoi)   [Medium | Should]
Category : Strings  ->  Parsing / Simulation
Link     : https://leetcode.com/problems/string-to-integer-atoi/
Problem  : Implement atoi: convert a string to a 32-bit signed integer (skip spaces, handle sign, stop at non-digits, clamp).

How to run (open a terminal inside the "python" folder):
    python3 02_strings/077_string_to_integer_atoi.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: build a clean string of the sign + digits first, then let int() convert it
#       and clamp the result into the 32-bit range.
# Time: O(n)   Space: O(n)
def my_atoi_brute(s):
    s = s.lstrip(" ")
    text = ""
    for i, ch in enumerate(s):
        if ch.isdigit() or (i == 0 and ch in "+-"):
            text += ch
        else:
            break
    if text in ("", "+", "-"):
        return 0
    value = int(text)
    return max(-2 ** 31, min(2 ** 31 - 1, value))


# ---------------- Approach 2: Optimal (digit by digit with overflow check) ----------------
# Idea: read the sign, then build the number as result = result * 10 + digit.
#       Stop early as soon as it would pass the 32-bit limit.
# Time: O(n)   Space: O(1)
def my_atoi_optimal(s):
    INT_MAX, INT_MIN = 2 ** 31 - 1, -2 ** 31
    i, n = 0, len(s)
    while i < n and s[i] == " ":            # 1) skip spaces
        i += 1
    sign = 1
    if i < n and s[i] in "+-":              # 2) read the sign
        sign = -1 if s[i] == "-" else 1
        i += 1
    result = 0
    while i < n and s[i].isdigit():         # 3) read digits
        result = result * 10 + int(s[i])
        if sign * result > INT_MAX:
            return INT_MAX
        if sign * result < INT_MIN:
            return INT_MIN
        i += 1
    return sign * result


# ---------------- Test ----------------
if __name__ == "__main__":
    for s in ("42", "   -42", "4193 with words", "-91283472332", "words 987"):
        # expected 42, -42, 4193, -2147483648, 0
        print("Brute  :", my_atoi_brute(s))
        print("Optimal:", my_atoi_optimal(s))
