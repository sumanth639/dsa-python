"""
#17  Capacity To Ship Packages Within D Days   [Medium | Should]
Category : Arrays  ->  Searching (Binary Search)
Link     : https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/
Problem  : Find the least ship capacity so all packages (in order) are shipped within D days.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/017_capacity_to_ship_packages_within_d_days.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: try every capacity from max(weights) up to sum(weights); return the first that works.
# Time: O(n * sum)   Space: O(1)
def days_needed(weights, capacity):
    """Helper: how many days do we need with this ship capacity?"""
    days, load = 1, 0
    for w in weights:
        if load + w > capacity:             # ship is full -> start a new day
            days += 1
            load = 0
        load += w
    return days


def ship_within_days_brute(weights, days):
    for capacity in range(max(weights), sum(weights) + 1):
        if days_needed(weights, capacity) <= days:
            return capacity
    return sum(weights)


# ---------------- Approach 2: Optimal (Binary Search on the Answer) ----------------
# Idea: the answer lies between max(weights) and sum(weights).
#       Bigger capacity never hurts, so binary search for the smallest that works.
# Time: O(n log(sum))   Space: O(1)
def ship_within_days_optimal(weights, days):
    low, high = max(weights), sum(weights)
    while low < high:
        mid = (low + high) // 2
        if days_needed(weights, mid) <= days:
            high = mid                      # works -> try a smaller ship
        else:
            low = mid + 1                   # does not work -> need a bigger ship
    return low


# ---------------- Test ----------------
if __name__ == "__main__":
    weights, days = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5   # expected 15
    print("Brute  :", ship_within_days_brute(weights, days))
    print("Optimal:", ship_within_days_optimal(weights, days))
