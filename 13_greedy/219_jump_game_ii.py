"""
#219  Jump Game II   [Medium | Should]
Category : Greedy  ->  Greedy Choice / Scheduling
Link     : https://leetcode.com/problems/jump-game-ii/
Problem  : Return the MINIMUM number of jumps needed to reach the last index (you can always reach it).

How to run (open a terminal inside the "python" folder):
    python3 13_greedy/219_jump_game_ii.py
"""

# ---------------- Approach 1: Brute Force (recursion trying every jump length) ----------------
# Idea: from index i try every jump 1..nums[i]; the answer is 1 + the best of those.
# Time: O(2^n)   Space: O(n)
def jump_brute(nums):
    def fewest(i):
        if i >= len(nums) - 1:
            return 0
        best = float("inf")
        for step in range(1, nums[i] + 1):
            best = min(best, 1 + fewest(i + step))
        return best

    return fewest(0)


# ---------------- Approach 2: Optimal (Greedy "BFS by ranges") ----------------
# Idea: all indices reachable with k jumps form a range. Walk through the current range
#       tracking the farthest index we could reach; when the range ends, we need one more
#       jump and the next range ends at that farthest index.
# Time: O(n)   Space: O(1)
def jump_optimal(nums):
    jumps = 0
    current_end = 0                         # end of the range reachable with 'jumps' jumps
    farthest = 0
    for i in range(len(nums) - 1):          # no need to jump from the last index
        farthest = max(farthest, i + nums[i])
        if i == current_end:                # we must jump now to go further
            jumps += 1
            current_end = farthest
    return jumps


# ---------------- Test ----------------
if __name__ == "__main__":
    for nums in ([2, 3, 1, 1, 4], [2, 3, 0, 1, 4]):     # expected 2, 2
        print("Brute  :", jump_brute(nums))
        print("Optimal:", jump_optimal(nums))
