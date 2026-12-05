"""
#224  Candy   [Hard | Stretch]
Category : Greedy  ->  Greedy Choice / Scheduling
Link     : https://leetcode.com/problems/candy/
Problem  : Give every child at least 1 candy; a child with a higher rating than a neighbour must get more candy than that neighbour. Minimum total candies?

How to run (open a terminal inside the "python" folder):
    python3 13_greedy/224_candy.py
"""

# ---------------- Approach 1: Brute Force (repeat fixing until nothing changes) ----------------
# Idea: give everyone 1 candy. Then keep scanning: if a child has a higher rating than a
#       neighbour but not more candy, raise their candy. Stop when a full scan changes nothing.
# Time: O(n^2)   Space: O(n)
def candy_brute(ratings):
    n = len(ratings)
    candies = [1] * n
    changed = True
    while changed:
        changed = False
        for i in range(n):
            if i > 0 and ratings[i] > ratings[i - 1] and candies[i] <= candies[i - 1]:
                candies[i] = candies[i - 1] + 1
                changed = True
            if i < n - 1 and ratings[i] > ratings[i + 1] and candies[i] <= candies[i + 1]:
                candies[i] = candies[i + 1] + 1
                changed = True
    return sum(candies)


# ---------------- Approach 2: Optimal (two passes: left-to-right, right-to-left) ----------------
# Idea: pass 1 fixes the "higher than the LEFT neighbour" rule, pass 2 fixes the
#       "higher than the RIGHT neighbour" rule (keeping the larger value).
# Time: O(n)   Space: O(n)
def candy_optimal(ratings):
    n = len(ratings)
    candies = [1] * n
    for i in range(1, n):                   # left to right
        if ratings[i] > ratings[i - 1]:
            candies[i] = candies[i - 1] + 1
    for i in range(n - 2, -1, -1):          # right to left
        if ratings[i] > ratings[i + 1]:
            candies[i] = max(candies[i], candies[i + 1] + 1)
    return sum(candies)


# ---------------- Test ----------------
if __name__ == "__main__":
    for ratings in ([1, 0, 2], [1, 2, 2]):  # expected 5, 4
        print("Brute  :", candy_brute(ratings))
        print("Optimal:", candy_optimal(ratings))
