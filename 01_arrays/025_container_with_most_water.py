"""
#25  Container With Most Water   [Medium | Must]
Category : Arrays  ->  Two Pointers
Link     : https://leetcode.com/problems/container-with-most-water/
Problem  : Pick two vertical lines that, with the x-axis, hold the most water. Return that area.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/025_container_with_most_water.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: try every pair of lines. Area = distance * shorter height.
# Time: O(n^2)   Space: O(1)
def max_area_brute(height):
    best = 0
    n = len(height)
    for i in range(n):
        for j in range(i + 1, n):
            area = (j - i) * min(height[i], height[j])
            best = max(best, area)
    return best


# ---------------- Approach 2: Optimal (Two Pointers) ----------------
# Idea: start with the widest container. The shorter wall limits the water, so
#       moving the TALLER wall can never help - move the shorter one inward.
# Time: O(n)   Space: O(1)
def max_area_optimal(height):
    left, right = 0, len(height) - 1
    best = 0
    while left < right:
        area = (right - left) * min(height[left], height[right])
        best = max(best, area)
        if height[left] < height[right]:
            left += 1                       # shorter wall is on the left
        else:
            right -= 1
    return best


# ---------------- Test ----------------
if __name__ == "__main__":
    height = [1, 8, 6, 2, 5, 4, 8, 3, 7]    # expected 49
    print("Brute  :", max_area_brute(height))
    print("Optimal:", max_area_optimal(height))
