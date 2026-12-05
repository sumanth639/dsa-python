"""
#162  Ugly Number II   [Medium | Should]
Category : Heap / Priority Queue  ->  Scheduling / Two Heaps
Link     : https://leetcode.com/problems/ugly-number-ii/
Problem  : Return the nth ugly number (a positive number whose only prime factors are 2, 3 and 5).

How to run (open a terminal inside the "python" folder):
    python3 10_heap_priority_queue/162_ugly_number_ii.py
"""

# ---------------- Approach 1: Brute Force (test every integer) ----------------
# Idea: walk through 1, 2, 3, ... and check each one: divide out all 2s, 3s and 5s;
#       if 1 remains the number is ugly. Count until we reach the nth ugly number.
# Time: O(answer * log answer)   Space: O(1)
def nth_ugly_number_brute(n):
    def is_ugly(x):
        for factor in (2, 3, 5):
            while x % factor == 0:
                x //= factor
        return x == 1

    count = 0
    number = 0
    while count < n:
        number += 1
        if is_ugly(number):
            count += 1
    return number


# ---------------- Approach 2: Optimal (three pointers / DP) ----------------
# Idea: every ugly number is an earlier ugly number times 2, 3 or 5. Keep three pointers
#       i2, i3, i5 into the list; the next ugly number is the smallest of
#       ugly[i2]*2, ugly[i3]*3, ugly[i5]*5. Advance every pointer that produced it.
# Time: O(n)   Space: O(n)
def nth_ugly_number_optimal(n):
    ugly = [1]
    i2 = i3 = i5 = 0
    while len(ugly) < n:
        next2, next3, next5 = ugly[i2] * 2, ugly[i3] * 3, ugly[i5] * 5
        smallest = min(next2, next3, next5)
        ugly.append(smallest)
        if smallest == next2:               # advance ALL that matched (avoids duplicates)
            i2 += 1
        if smallest == next3:
            i3 += 1
        if smallest == next5:
            i5 += 1
    return ugly[n - 1]


# ---------------- Test ----------------
if __name__ == "__main__":
    for n in (10, 1, 15):                   # expected 12, 1, 24
        print("Brute  :", nth_ugly_number_brute(n))
        print("Optimal:", nth_ugly_number_optimal(n))
