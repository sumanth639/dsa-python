"""
#80  Happy Number   [Easy | Must]
Category : Hashing  ->  Design with HashMap / HashSet
Link     : https://leetcode.com/problems/happy-number/
Problem  : Repeatedly replace a number by the sum of the squares of its digits. Does it reach 1 (happy)?

How to run (open a terminal inside the "python" folder):
    python3 03_hashing/080_happy_number.py
"""

# ---------------- Approach 1: Brute Force (HashSet of seen numbers) ----------------
# Idea: keep going; if we reach 1 -> happy. If a number repeats we are in a loop -> not happy.
# Time: O(log n)   Space: O(log n)
def digit_square_sum(n):
    """Helper: 19 -> 1*1 + 9*9 = 82"""
    total = 0
    while n > 0:
        digit = n % 10
        total += digit * digit
        n //= 10
    return total


def is_happy_brute(n):
    seen = set()
    while n != 1:
        if n in seen:                       # loop detected
            return False
        seen.add(n)
        n = digit_square_sum(n)
    return True


# ---------------- Approach 2: Optimal (Floyd's slow/fast pointers, no extra memory) ----------------
# Idea: the sequence is like a linked list. If it loops, a fast pointer (2 steps)
#       will meet a slow pointer (1 step). If it reaches 1 first -> happy.
# Time: O(log n)   Space: O(1)
def is_happy_optimal(n):
    slow = n
    fast = digit_square_sum(n)
    while fast != 1 and slow != fast:
        slow = digit_square_sum(slow)                       # 1 step
        fast = digit_square_sum(digit_square_sum(fast))     # 2 steps
    return fast == 1


# ---------------- Test ----------------
if __name__ == "__main__":
    for n in (19, 2):                       # expected True, False
        print("Brute  :", is_happy_brute(n))
        print("Optimal:", is_happy_optimal(n))
