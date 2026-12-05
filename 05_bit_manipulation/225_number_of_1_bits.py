"""
#225  Number of 1 Bits   [Easy | Must]
Category : Bit Manipulation  ->  Bit Tricks
Link     : https://leetcode.com/problems/number-of-1-bits/
Problem  : Count the number of 1 bits in the binary form of an unsigned integer (Hamming weight).

How to run (open a terminal inside the "python" folder):
    python3 05_bit_manipulation/225_number_of_1_bits.py
"""

# ---------------- Approach 1: Brute Force (check all 32 bits) ----------------
# Idea: shift the number right one bit at a time and test the lowest bit with & 1.
# Time: O(32)   Space: O(1)
def hamming_weight_brute(n):
    count = 0
    for _ in range(32):
        if n & 1:                           # is the lowest bit a 1?
            count += 1
        n >>= 1                             # move to the next bit
    return count


# ---------------- Approach 2: Optimal (Brian Kernighan's trick) ----------------
# Idea: n & (n - 1) switches OFF the lowest 1 bit. Repeat until n is 0 - the number of
#       repeats equals the number of 1 bits (so we only loop once per 1 bit).
# Time: O(number of 1 bits)   Space: O(1)
def hamming_weight_optimal(n):
    count = 0
    while n:
        n &= n - 1                          # remove the lowest set bit
        count += 1
    return count


# ---------------- Test ----------------
if __name__ == "__main__":
    for n in (11, 128, 2147483645):         # expected 3, 1, 30
        print("Brute  :", hamming_weight_brute(n))
        print("Optimal:", hamming_weight_optimal(n))
