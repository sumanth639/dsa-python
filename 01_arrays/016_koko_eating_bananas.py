"""
#16  Koko Eating Bananas   [Medium | Must]
Category : Arrays  ->  Searching (Binary Search)
Link     : https://leetcode.com/problems/koko-eating-bananas/
Problem  : Find the minimum eating speed k (bananas/hour) so Koko finishes all piles within h hours.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/016_koko_eating_bananas.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: try speeds 1, 2, 3, ... until one finishes in time.
# Time: O(n * max(piles))   Space: O(1)
def min_eating_speed_brute(piles, h):
    for speed in range(1, max(piles) + 1):
        hours = 0
        for pile in piles:
            hours += (pile + speed - 1) // speed   # ceil(pile / speed)
        if hours <= h:
            return speed
    return max(piles)


# ---------------- Approach 2: Optimal (Binary Search on the Answer) ----------------
# Idea: if speed k works then any bigger speed works too -> the answers are
#       "False False False True True True". Binary search for the first True.
# Time: O(n log(max(piles)))   Space: O(1)
def min_eating_speed_optimal(piles, h):
    low, high = 1, max(piles)
    while low < high:
        mid = (low + high) // 2
        hours = sum((pile + mid - 1) // mid for pile in piles)
        if hours <= h:                      # mid is fast enough -> try slower
            high = mid
        else:                               # too slow -> need faster
            low = mid + 1
    return low


# ---------------- Test ----------------
if __name__ == "__main__":
    piles, h = [3, 6, 7, 11], 8             # expected 4
    print("Brute  :", min_eating_speed_brute(piles, h))
    print("Optimal:", min_eating_speed_optimal(piles, h))
