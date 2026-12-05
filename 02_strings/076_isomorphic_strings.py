"""
#76  Isomorphic Strings   [Easy | Must]
Category : Strings  ->  Parsing / Simulation
Link     : https://leetcode.com/problems/isomorphic-strings/
Problem  : Two strings are isomorphic if the characters of s can be replaced one-to-one to get t.

How to run (open a terminal inside the "python" folder):
    python3 02_strings/076_isomorphic_strings.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: for every pair of positions (i, j): s[i]==s[j] must be true exactly when t[i]==t[j].
# Time: O(n^2)   Space: O(1)
def is_isomorphic_brute(s, t):
    n = len(s)
    for i in range(n):
        for j in range(i + 1, n):
            if (s[i] == s[j]) != (t[i] == t[j]):
                return False
    return True


# ---------------- Approach 2: Optimal (two dictionaries) ----------------
# Idea: remember which letter each s-letter maps to (and the reverse mapping too).
#       If a letter is ever mapped to something different -> not isomorphic.
# Time: O(n)   Space: O(1) (limited alphabet)
def is_isomorphic_optimal(s, t):
    s_to_t, t_to_s = {}, {}
    for a, b in zip(s, t):
        if s_to_t.get(a, b) != b or t_to_s.get(b, a) != a:
            return False
        s_to_t[a] = b
        t_to_s[b] = a
    return True


# ---------------- Test ----------------
if __name__ == "__main__":
    for s, t in (("egg", "add"), ("foo", "bar"), ("paper", "title")):   # expected True, False, True
        print("Brute  :", is_isomorphic_brute(s, t))
        print("Optimal:", is_isomorphic_optimal(s, t))
