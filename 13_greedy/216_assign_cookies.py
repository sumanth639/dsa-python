"""
#216  Assign Cookies   [Easy | Must]
Category : Greedy  ->  Greedy Choice / Scheduling
Link     : https://leetcode.com/problems/assign-cookies/
Problem  : Child i needs a cookie of size >= g[i]. Cookie j has size s[j]. Each cookie goes to at most one child. Maximise the number of satisfied children.

How to run (open a terminal inside the "python" folder):
    python3 13_greedy/216_assign_cookies.py
"""

# ---------------- Approach 1: Brute Force (for each child search for a cookie) ----------------
# Idea: take the children one by one (smallest greed first). For each child, scan the
#       cookies for the SMALLEST unused one that is big enough.
# Time: O(n * m)   Space: O(m)
def find_content_children_brute(g, s):
    g = sorted(g)
    cookies = sorted(s)
    used = [False] * len(cookies)
    happy = 0
    for greed in g:
        for j in range(len(cookies)):
            if not used[j] and cookies[j] >= greed:
                used[j] = True              # give this cookie to this child
                happy += 1
                break
    return happy


# ---------------- Approach 2: Optimal (sort + two pointers) ----------------
# Idea: with both lists sorted, walk through the cookies once. If the current cookie
#       satisfies the current (least greedy) child, move on to the next child.
# Time: O(n log n + m log m)   Space: O(1)
def find_content_children_optimal(g, s):
    g.sort()
    s.sort()
    child = 0
    for cookie in s:
        if child < len(g) and cookie >= g[child]:
            child += 1                      # this child is happy
    return child


# ---------------- Test ----------------
if __name__ == "__main__":
    for g, s in (([1, 2, 3], [1, 1]), ([1, 2], [1, 2, 3])):     # expected 1, 2
        print("Brute  :", find_content_children_brute(g[:], s[:]))
        print("Optimal:", find_content_children_optimal(g[:], s[:]))
