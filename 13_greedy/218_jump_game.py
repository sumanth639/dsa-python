"""
#218  Jump Game   [Medium | Must]
Category : Greedy  ->  Greedy Choice / Scheduling
Link     : https://leetcode.com/problems/jump-game/
Problem  : nums[i] is the maximum jump length from index i. Can you reach the last index?

How to run (open a terminal inside the "python" folder):
    python3 13_greedy/218_jump_game.py
"""

# ---------------- Approach 1: Brute Force (recursion trying every jump length) ----------------
# Idea: from index i try every jump 1..nums[i]; if any of them can finish, we can finish.
# Time: O(2^n)   Space: O(n)
def can_jump_brute(nums):
    def reach(i):
        if i >= len(nums) - 1:
            return True
        for jump in range(1, nums[i] + 1):
            if reach(i + jump):
                return True
        return False

    return reach(0)


# ---------------- Approach 2: Optimal (Greedy: track the farthest reachable index) ----------------
# Idea: walk left to right keeping 'farthest' = the furthest index we can reach so far.
#       If we ever stand on an index beyond 'farthest' we are stuck.
# Time: O(n)   Space: O(1)
def can_jump_optimal(nums):
    farthest = 0
    for i in range(len(nums)):
        if i > farthest:                    # this index cannot be reached
            return False
        farthest = max(farthest, i + nums[i])
    return True


# ---------------- Test ----------------
if __name__ == "__main__":
    for nums in ([2, 3, 1, 1, 4], [3, 2, 1, 0, 4]):     # expected True, False
        print("Brute  :", can_jump_brute(nums))
        print("Optimal:", can_jump_optimal(nums))
