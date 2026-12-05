"""
#104  Implement Queue using Stacks   [Easy | Must]
Category : Stack & Queue  ->  Basic Stack
Link     : https://leetcode.com/problems/implement-queue-using-stacks/
Problem  : Implement a FIFO queue (push, pop, peek, empty) using only stacks.

How to run (open a terminal inside the "python" folder):
    python3 07_stack_and_queue/104_implement_queue_using_stacks.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: keep ONE stack where the oldest item is always on top.
#       To push, move everything to a helper stack, add the new item, move everything back.
# Time: push O(n), pop O(1), peek O(1)   Space: O(n)
class MyQueueBrute:
    def __init__(self):
        self.stack = []

    def push(self, x):
        helper = []
        while self.stack:                   # move all items out (reverses them)
            helper.append(self.stack.pop())
        self.stack.append(x)                # new item goes to the bottom
        while helper:                       # move them back (restores order)
            self.stack.append(helper.pop())

    def pop(self):
        return self.stack.pop()

    def peek(self):
        return self.stack[-1]

    def empty(self):
        return len(self.stack) == 0


# ---------------- Approach 2: Optimal (two stacks: 'in' and 'out') ----------------
# Idea: push onto 'in_stack'. For pop/peek use 'out_stack'; only when it is empty,
#       pour everything from 'in_stack' into it (this reverses the order once).
#       Each element is moved at most once -> amortized O(1).
# Time: amortized O(1) for every operation   Space: O(n)
class MyQueueOptimal:
    def __init__(self):
        self.in_stack = []
        self.out_stack = []

    def push(self, x):
        self.in_stack.append(x)

    def _move(self):
        if not self.out_stack:              # refill only when needed
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())

    def pop(self):
        self._move()
        return self.out_stack.pop()

    def peek(self):
        self._move()
        return self.out_stack[-1]

    def empty(self):
        return not self.in_stack and not self.out_stack


# ---------------- Test ----------------
if __name__ == "__main__":
    for name, q in (("Brute  ", MyQueueBrute()), ("Optimal", MyQueueOptimal())):
        q.push(1)
        q.push(2)
        print(name + ":", [q.peek(), q.pop(), q.empty()])     # expected [1, 1, False]
