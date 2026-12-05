"""
#106  Min Stack   [Medium | Must]
Category : Stack & Queue  ->  Basic Stack
Link     : https://leetcode.com/problems/min-stack/
Problem  : Design a stack that supports push, pop, top and getMin in O(1).

How to run (open a terminal inside the "python" folder):
    python3 07_stack_and_queue/106_min_stack.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: a normal stack. getMin scans the whole stack to find the smallest value.
# Time: getMin O(n), others O(1)   Space: O(n)
class MinStackBrute:
    def __init__(self):
        self.stack = []

    def push(self, val):
        self.stack.append(val)

    def pop(self):
        self.stack.pop()

    def top(self):
        return self.stack[-1]

    def get_min(self):
        return min(self.stack)              # scans everything


# ---------------- Approach 2: Optimal (store the running minimum with each value) ----------------
# Idea: every stack entry is a pair (value, smallest value in the stack up to here).
#       The minimum is always the second part of the top entry.
# Time: all operations O(1)   Space: O(n)
class MinStackOptimal:
    def __init__(self):
        self.stack = []                     # list of (value, min_so_far)

    def push(self, val):
        current_min = min(val, self.stack[-1][1]) if self.stack else val
        self.stack.append((val, current_min))

    def pop(self):
        self.stack.pop()

    def top(self):
        return self.stack[-1][0]

    def get_min(self):
        return self.stack[-1][1]


# ---------------- Test ----------------
if __name__ == "__main__":
    for name, st in (("Brute  ", MinStackBrute()), ("Optimal", MinStackOptimal())):
        st.push(-2)
        st.push(0)
        st.push(-3)
        out = [st.get_min()]                # -3
        st.pop()
        out += [st.top(), st.get_min()]     # 0, -2
        print(name + ":", out)              # expected [-3, 0, -2]
