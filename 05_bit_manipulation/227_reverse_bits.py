"""
#227  Reverse Bits   [Easy | Must]
Category : Bit Manipulation  ->  Bit Tricks
Link     : https://leetcode.com/problems/reverse-bits/
Problem  : Reverse the bits of a 32-bit unsigned integer.

How to run (open a terminal inside the "python" folder):
    python3 05_bit_manipulation/227_reverse_bits.py
"""

# ---------------- Approach 1: Brute Force (use a 32-character binary string) ----------------
# Idea: write the number as a 32-digit binary string, reverse the string, read it back.
# Time: O(32)   Space: O(32)
def reverse_bits_brute(n):
    binary = format(n, "032b")              # e.g. 5 -> '000...0101'
    return int(binary[::-1], 2)


# ---------------- Approach 2: Optimal (bit by bit with shifts) ----------------
# Idea: repeat 32 times: take the lowest bit of n and push it into 'result' from the right
#       (result shifts left each time). The first bit taken ends up as the highest bit.
# Time: O(32)   Space: O(1)
def reverse_bits_optimal(n):
    result = 0
    for _ in range(32):
        result = (result << 1) | (n & 1)    # make room, then append n's lowest bit
        n >>= 1
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    for n in (43261596, 4294967293):        # expected 964176192, 3221225471
        print("Brute  :", reverse_bits_brute(n))
        print("Optimal:", reverse_bits_optimal(n))
