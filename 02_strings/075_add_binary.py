"""
#75  Add Binary   [Easy | Must]
Category : Strings  ->  Parsing / Simulation
Link     : https://leetcode.com/problems/add-binary/
Problem  : Add two binary strings and return their sum as a binary string.

How to run (open a terminal inside the "python" folder):
    python3 02_strings/075_add_binary.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: convert both strings to integers, add, and convert back to binary.
#       (Works for numbers that fit in a normal integer - Python handles big ones too.)
# Time: O(n)   Space: O(n)
def add_binary_brute(a, b):
    total = int(a, 2) + int(b, 2)
    return bin(total)[2:]                   # bin() gives "0b101" -> cut off "0b"


# ---------------- Approach 2: Optimal (digit-by-digit with carry) ----------------
# Idea: add from the last digit to the first, exactly like school addition.
#       Keep a 'carry' (0 or 1).
# Time: O(n)   Space: O(n)
def add_binary_optimal(a, b):
    result = []
    i, j = len(a) - 1, len(b) - 1
    carry = 0
    while i >= 0 or j >= 0 or carry:
        total = carry
        if i >= 0:
            total += int(a[i])
            i -= 1
        if j >= 0:
            total += int(b[j])
            j -= 1
        result.append(str(total % 2))       # digit to write
        carry = total // 2                  # digit to carry over
    return "".join(reversed(result))


# ---------------- Test ----------------
if __name__ == "__main__":
    for a, b in (("11", "1"), ("1010", "1011")):    # expected "100", "10101"
        print("Brute  :", add_binary_brute(a, b))
        print("Optimal:", add_binary_optimal(a, b))
