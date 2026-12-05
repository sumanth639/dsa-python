"""
#175  Find the Town Judge   [Easy | Must]
Category : Graphs  ->  Graph Traversal / Cycle / Topo Sort
Link     : https://leetcode.com/problems/find-the-town-judge/
Problem  : Find the town judge: trusted by everyone else, trusts nobody. Return their label or -1.

How to run (open a terminal inside the "python" folder):
    python3 12_graphs/175_find_the_town_judge.py
"""

# ---------------- Approach 1: Brute Force (test every candidate) ----------------
# Idea: for each person, check (a) they trust nobody and (b) everyone else trusts them,
#       by scanning the whole trust list.
# Time: O(n * T)   Space: O(1)
def find_judge_brute(n, trust):
    for candidate in range(1, n + 1):
        trusts_someone = any(a == candidate for a, b in trust)
        trusted_by = sum(1 for a, b in trust if b == candidate)
        if not trusts_someone and trusted_by == n - 1:
            return candidate
    return -1


# ---------------- Approach 2: Optimal (one score per person) ----------------
# Idea: for each trust pair (a, b): a gets -1 (trusts someone), b gets +1 (is trusted).
#       The judge is the only person who ends with a score of exactly n - 1.
# Time: O(n + T)   Space: O(n)
def find_judge_optimal(n, trust):
    score = [0] * (n + 1)
    for a, b in trust:
        score[a] -= 1
        score[b] += 1
    for person in range(1, n + 1):
        if score[person] == n - 1:
            return person
    return -1


# ---------------- Test ----------------
if __name__ == "__main__":
    tests = [(3, [[1, 3], [2, 3]]), (3, [[1, 3], [2, 3], [3, 1]]), (2, [[1, 2]])]   # expected 3, -1, 2
    for n, trust in tests:
        print("Brute  :", find_judge_brute(n, trust))
        print("Optimal:", find_judge_optimal(n, trust))
