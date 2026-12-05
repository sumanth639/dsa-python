"""
#191  House Robber   [Medium | Must]
Category : Dynamic Programming  ->  1D / Fibonacci Style
Link     : https://leetcode.com/problems/house-robber/
Problem  : Houses in a row hold money; you cannot rob two adjacent houses. Maximise the money.

How to run (open a terminal inside the "python" folder):
    python3 14_dynamic_programming/191_house_robber.py
"""

# ---------------- Approach 1: Brute Force (plain recursion: rob or skip) ----------------
# Idea: at house i either ROB it (then jump to i+2) or SKIP it (go to i+1). Take the better.
# Time: O(2^n)   Space: O(n)
def rob_brute(nums):
    def best_from(i):
        if i >= len(nums):
            return 0
        rob = nums[i] + best_from(i + 2)    # take this house, skip the neighbour
        skip = best_from(i + 1)             # leave this house
        return max(rob, skip)

    return best_from(0)


# ---------------- Approach 2: Optimal (bottom-up DP, two variables) ----------------
# Idea: best(i) = max(best(i-1), best(i-2) + nums[i]). Keep only the last two answers.
# Time: O(n)   Space: O(1)
def rob_optimal(nums):
    skip_prev, take_prev = 0, 0             # best up to two houses ago / up to the previous house
    for money in nums:
        skip_prev, take_prev = take_prev, max(take_prev, skip_prev + money)
    return take_prev


# ---------------- Test ----------------
if __name__ == "__main__":
    for nums in ([1, 2, 3, 1], [2, 7, 9, 3, 1]):    # expected 4, 12
        print("Brute  :", rob_brute(nums))
        print("Optimal:", rob_optimal(nums))
