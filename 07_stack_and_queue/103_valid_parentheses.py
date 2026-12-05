"""
#103  Valid Parentheses   [Easy | Must]
Category : Stack & Queue  ->  Basic Stack
Link     : https://leetcode.com/problems/valid-parentheses/
Problem  : Check that every bracket in the string ()[]{} is closed in the correct order.

How to run (open a terminal inside the "python" folder):
    python3 07_stack_and_queue/103_valid_parentheses.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: keep deleting the neighbouring pairs "()", "[]", "{}". If the string becomes empty it was valid.
# Time: O(n^2)   Space: O(n)
def is_valid_brute(s):
    while "()" in s or "[]" in s or "{}" in s:
        s = s.replace("()", "").replace("[]", "").replace("{}", "")
    return s == ""


# ---------------- Approach 2: Optimal (Stack) ----------------
# Idea: push every opening bracket. For a closing bracket, the top of the stack
#       must be its matching opening bracket - pop it. At the end the stack must be empty.
# Time: O(n)   Space: O(n)
def is_valid_optimal(s):
    pairs = {")": "(", "]": "[", "}": "{"}  # closing -> its opening
    stack = []
    for ch in s:
        if ch in pairs:                     # closing bracket
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()
        else:                               # opening bracket
            stack.append(ch)
    return len(stack) == 0


# ---------------- Test ----------------
if __name__ == "__main__":
    for s in ("()[]{}", "(]", "([{}])", "(("):      # expected True, False, True, False
        print("Brute  :", is_valid_brute(s))
        print("Optimal:", is_valid_optimal(s))
