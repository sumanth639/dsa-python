"""
#229  Power of Two   [Easy | Must]
Category : Bit Manipulation  ->  Bit Tricks
Link     : https://leetcode.com/problems/power-of-two/
Problem  : Is n a power of two?

How to run (open a terminal inside the "python" folder):
    python3 05_bit_manipulation/229_power_of_two.py
"""

# ---------------- Approach 1: Brute Force (keep dividing by 2) ----------------
# Idea: a power of two can be halved again and again until it reaches 1.
# Time: O(log n)   Space: O(1)
def is_power_of_two_brute(n):
    if n <= 0:
        return False
    while n % 2 == 0:
        n //= 2
    return n == 1


# ---------------- Approach 2: Optimal (bit trick) ----------------
# Idea: a power of two has exactly ONE bit set (8 = 1000). Then n & (n - 1) clears that
#       bit and gives 0 (8 & 7 = 1000 & 0111 = 0).
# Time: O(1)   Space: O(1)
def is_power_of_two_optimal(n):
    return n > 0 and (n & (n - 1)) == 0


# ---------------- Test ----------------
if __name__ == "__main__":
    for n in (1, 16, 3, 0, -8):             # expected True, True, False, False, False
        print("Brute  :", is_power_of_two_brute(n))
        print("Optimal:", is_power_of_two_optimal(n))
