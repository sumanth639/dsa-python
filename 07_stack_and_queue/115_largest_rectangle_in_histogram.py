"""
#115  Largest Rectangle in Histogram   [Hard | Stretch]
Category : Stack & Queue  ->  Monotonic Stack
Link     : https://leetcode.com/problems/largest-rectangle-in-histogram/
Problem  : Find the area of the largest rectangle in a histogram.

How to run (open a terminal inside the "python" folder):
    python3 07_stack_and_queue/115_largest_rectangle_in_histogram.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: for every bar, stretch left and right while the bars are at least as tall.
#       The rectangle height is that bar's height.
# Time: O(n^2)   Space: O(1)
def largest_rectangle_brute(heights):
    n = len(heights)
    best = 0
    for i in range(n):
        left = i
        while left - 1 >= 0 and heights[left - 1] >= heights[i]:
            left -= 1
        right = i
        while right + 1 < n and heights[right + 1] >= heights[i]:
            right += 1
        best = max(best, heights[i] * (right - left + 1))
    return best


# ---------------- Approach 2: Optimal (Monotonic increasing Stack) ----------------
# Idea: keep a stack of bars in increasing height. When a SHORTER bar arrives, the bars
#       on the stack taller than it cannot extend further right - pop each one and
#       compute its rectangle (its left edge is the new stack top).
# Time: O(n)   Space: O(n)
def largest_rectangle_optimal(heights):
    stack = []                              # indices of bars with increasing heights
    best = 0
    heights = heights + [0]                 # a final height-0 bar flushes the stack
    for i, h in enumerate(heights):
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]
            left_edge = stack[-1] if stack else -1      # nearest shorter bar on the left
            width = i - left_edge - 1
            best = max(best, height * width)
        stack.append(i)
    return best


# ---------------- Test ----------------
if __name__ == "__main__":
    heights = [2, 1, 5, 6, 2, 3]            # expected 10
    print("Brute  :", largest_rectangle_brute(heights))
    print("Optimal:", largest_rectangle_optimal(heights))
