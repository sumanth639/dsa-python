"""
#222  Valid Parenthesis String   [Medium | Should]
Category : Greedy  ->  Greedy Choice / Scheduling
Link     : https://leetcode.com/problems/valid-parenthesis-string/
Problem  : A string of '(', ')' and '*' ('*' can be '(', ')' or empty). Is it a valid parenthesis string?

How to run (open a terminal inside the "python" folder):
    python3 13_greedy/222_valid_parenthesis_string.py
"""

# ---------------- Approach 1: Brute Force (recursion trying all choices for '*') ----------------
# Idea: walk the string with a running balance. At a '*' try all three meanings.
# Time: O(3^k) where k = number of '*'   Space: O(n)
def check_valid_string_brute(s):
    def valid(i, balance):
        if balance < 0:
            return False                    # too many ')' so far
        if i == len(s):
            return balance == 0
        if s[i] == "(":
            return valid(i + 1, balance + 1)
        if s[i] == ")":
            return valid(i + 1, balance - 1)
        return (valid(i + 1, balance + 1) or    # '*' as '('
                valid(i + 1, balance - 1) or    # '*' as ')'
                valid(i + 1, balance))          # '*' as empty

    return valid(0, 0)


# ---------------- Approach 2: Optimal (Greedy: keep a range of possible open counts) ----------------
# Idea: 'low' = fewest possible unmatched '(', 'high' = most possible. '(' raises both,
#       ')' lowers both, '*' lowers low (as ')') and raises high (as '(').
#       If high < 0 -> too many ')'. low never goes below 0. Valid if low can reach 0.
# Time: O(n)   Space: O(1)
def check_valid_string_optimal(s):
    low = high = 0
    for ch in s:
        if ch == "(":
            low += 1
            high += 1
        elif ch == ")":
            low -= 1
            high -= 1
        else:
            low -= 1
            high += 1
        if high < 0:                        # even using every '*' as '(' we cannot balance
            return False
        low = max(low, 0)                   # we never need a negative count of open brackets
    return low == 0


# ---------------- Test ----------------
if __name__ == "__main__":
    for s in ("()", "(*)", "(*))", ")("):   # expected True, True, True, False
        print("Brute  :", check_valid_string_brute(s))
        print("Optimal:", check_valid_string_optimal(s))
