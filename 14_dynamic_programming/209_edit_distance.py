"""
#209  Edit Distance   [Medium | Must]
Category : Dynamic Programming  ->  Subsequence / String DP
Link     : https://leetcode.com/problems/edit-distance/
Problem  : Minimum number of operations (insert, delete, replace a character) to turn word1 into word2.

How to run (open a terminal inside the "python" folder):
    python3 14_dynamic_programming/209_edit_distance.py
"""

# ---------------- Approach 1: Brute Force (plain recursion) ----------------
# Idea: compare the first characters. Equal -> move on for free.
#       Different -> 1 + the cheapest of insert / delete / replace.
# Time: O(3^(m+n))   Space: O(m+n)
def min_distance_brute(word1, word2):
    def distance(i, j):
        if i == len(word1):
            return len(word2) - j           # insert the rest of word2
        if j == len(word2):
            return len(word1) - i           # delete the rest of word1
        if word1[i] == word2[j]:
            return distance(i + 1, j + 1)
        insert = distance(i, j + 1)
        delete = distance(i + 1, j)
        replace = distance(i + 1, j + 1)
        return 1 + min(insert, delete, replace)

    return distance(0, 0)


# ---------------- Approach 2: Optimal (bottom-up DP table) ----------------
# Idea: dp[i][j] = fewest operations to turn the first i chars of word1 into the first j
#       chars of word2. Same three choices, filled from small to large.
# Time: O(m*n)   Space: O(n)
def min_distance_optimal(word1, word2):
    m, n = len(word1), len(word2)
    previous = list(range(n + 1))           # turning "" into word2[:j] needs j inserts
    for i in range(1, m + 1):
        current = [i] + [0] * n             # turning word1[:i] into "" needs i deletes
        for j in range(1, n + 1):
            if word1[i - 1] == word2[j - 1]:
                current[j] = previous[j - 1]
            else:
                current[j] = 1 + min(previous[j],       # delete
                                     current[j - 1],    # insert
                                     previous[j - 1])   # replace
        previous = current
    return previous[n]


# ---------------- Test ----------------
if __name__ == "__main__":
    print("Brute  :", min_distance_brute("horse", "ros"))        # expected 3
    print("Optimal:", min_distance_optimal("horse", "ros"))
    # the brute force is far too slow for long words, so only the optimal version is shown here
    print("Longer words (optimal only):", min_distance_optimal("intention", "execution"))   # expected 5
