"""
#105  Implement Stack using Queues   [Easy | Must]
Category : Stack & Queue  ->  Basic Stack
Link     : https://leetcode.com/problems/implement-stack-using-queues/
Problem  : Implement a LIFO stack (push, pop, top, empty) using only queues.

How to run (open a terminal inside the "python" folder):
    python3 07_stack_and_queue/105_implement_stack_using_queues.py
"""

# ---------------- Approach 1: Brute Force (two queues) ----------------
# Idea: new items go into an empty helper queue first, then the old queue is
#       emptied behind it - so the newest item is always at the front.
# Time: push O(n), pop O(1)   Space: O(n)
from collections import deque


class MyStackBrute:
    def __init__(self):
        self.q1 = deque()
        self.q2 = deque()

    def push(self, x):
        self.q2.append(x)                   # newest goes in first
        while self.q1:
            self.q2.append(self.q1.popleft())
        self.q1, self.q2 = self.q2, self.q1 # swap names; q1 holds everything

    def pop(self):
        return self.q1.popleft()

    def top(self):
        return self.q1[0]

    def empty(self):
        return len(self.q1) == 0


# ---------------- Approach 2: Optimal (one queue, rotate after push) ----------------
# Idea: after adding x at the back, rotate the queue (len-1) times: take the front
#       and put it at the back. Now x is at the front.
# Time: push O(n), pop O(1)   Space: O(n)  (only ONE queue)
class MyStackOptimal:
    def __init__(self):
        self.q = deque()

    def push(self, x):
        self.q.append(x)
        for _ in range(len(self.q) - 1):    # rotate everything that was before x
            self.q.append(self.q.popleft())

    def pop(self):
        return self.q.popleft()

    def top(self):
        return self.q[0]

    def empty(self):
        return len(self.q) == 0


# ---------------- Test ----------------
if __name__ == "__main__":
    for name, st in (("Brute  ", MyStackBrute()), ("Optimal", MyStackOptimal())):
        st.push(1)
        st.push(2)
        print(name + ":", [st.top(), st.pop(), st.empty()])   # expected [2, 2, False]
