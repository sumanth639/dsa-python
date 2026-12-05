"""
#226  Counting Bits   [Easy | Must]
Category : Bit Manipulation  ->  Bit Tricks
Link     : https://leetcode.com/problems/counting-bits/
Problem  : For every i from 0 to n return the number of 1 bits in i.

How to run (open a terminal inside the "python" folder):
    python3 05_bit_manipulation/226_counting_bits.py
"""

# ---------------- Approach 1: Brute Force (count the bits of every number separately) ----------------
# Idea: for each i, count its 1 bits with a loop.
# Time: O(n log n)   Space: O(n) output
def count_bits_brute(n):
    result = []
    for i in range(n + 1):
        count = 0
        x = i
        while x:
            count += x & 1
            x >>= 1
        result.append(count)
    return result


# ---------------- Approach 2: Optimal (DP: reuse the answer for i // 2) ----------------
# Idea: i and (i >> 1) are the same except i has one extra bit at the end.
#       So bits(i) = bits(i >> 1) + (i & 1).
# Time: O(n)   Space: O(n) output
def count_bits_optimal(n):
    bits = [0] * (n + 1)
    for i in range(1, n + 1):
        bits[i] = bits[i >> 1] + (i & 1)
    return bits


# ---------------- Test ----------------
if __name__ == "__main__":
    n = 5                                   # expected [0, 1, 1, 2, 1, 2]
    print("Brute  :", count_bits_brute(n))
    print("Optimal:", count_bits_optimal(n))
