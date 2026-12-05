"""
#28  Trapping Rain Water   [Hard | Stretch]
Category : Arrays  ->  Two Pointers
Link     : https://leetcode.com/problems/trapping-rain-water/
Problem  : Given bar heights, compute how much rain water is trapped between the bars.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/028_trapping_rain_water.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: water above bar i = min(tallest bar on its left, tallest on its right) - height[i].
#       For every bar, scan left and right to find those two tallest bars.
# Time: O(n^2)   Space: O(1)
def trap_brute(height):
    total = 0
    n = len(height)
    for i in range(n):
        max_left = max(height[:i + 1])      # tallest bar from 0..i
        max_right = max(height[i:])         # tallest bar from i..end
        total += min(max_left, max_right) - height[i]
    return total


# ---------------- Approach 2: Optimal (Two Pointers) ----------------
# Idea: keep the best-so-far wall for each side. The side with the SMALLER wall
#       decides its own water level, so we process that side and move inward.
# Time: O(n)   Space: O(1)
def trap_optimal(height):
    left, right = 0, len(height) - 1
    max_left, max_right = 0, 0
    total = 0
    while left < right:
        if height[left] < height[right]:
            max_left = max(max_left, height[left])
            total += max_left - height[left]    # water above this bar
            left += 1
        else:
            max_right = max(max_right, height[right])
            total += max_right - height[right]
            right -= 1
    return total


# ---------------- Test ----------------
if __name__ == "__main__":
    height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]   # expected 6
    print("Brute  :", trap_brute(height))
    print("Optimal:", trap_optimal(height))
