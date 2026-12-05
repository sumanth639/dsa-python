"""
#117  Design Circular Queue   [Medium | Should]
Category : Stack & Queue  ->  Queue / Deque
Link     : https://leetcode.com/problems/design-circular-queue/
Problem  : Design a circular queue of fixed size k (enQueue, deQueue, Front, Rear, isEmpty, isFull).

How to run (open a terminal inside the "python" folder):
    python3 07_stack_and_queue/117_design_circular_queue.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: use a normal list. Removing from the front shifts every element left - O(n).
# Time: deQueue O(n)   Space: O(k)
class MyCircularQueueBrute:
    def __init__(self, k):
        self.k = k
        self.items = []

    def en_queue(self, value):
        if self.is_full():
            return False
        self.items.append(value)
        return True

    def de_queue(self):
        if self.is_empty():
            return False
        self.items.pop(0)                   # O(n): everything shifts left
        return True

    def front(self):
        return -1 if self.is_empty() else self.items[0]

    def rear(self):
        return -1 if self.is_empty() else self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def is_full(self):
        return len(self.items) == self.k


# ---------------- Approach 2: Optimal (fixed array + head index, wrap around with %) ----------------
# Idea: allocate k slots once. 'head' is the front index and 'size' the number of items.
#       The next free slot is (head + size) % k - the % makes the array "circular".
# Time: all operations O(1)   Space: O(k)
class MyCircularQueueOptimal:
    def __init__(self, k):
        self.k = k
        self.data = [0] * k
        self.head = 0
        self.size = 0

    def en_queue(self, value):
        if self.is_full():
            return False
        self.data[(self.head + self.size) % self.k] = value
        self.size += 1
        return True

    def de_queue(self):
        if self.is_empty():
            return False
        self.head = (self.head + 1) % self.k    # move the front forward (wrap around)
        self.size -= 1
        return True

    def front(self):
        return -1 if self.is_empty() else self.data[self.head]

    def rear(self):
        return -1 if self.is_empty() else self.data[(self.head + self.size - 1) % self.k]

    def is_empty(self):
        return self.size == 0

    def is_full(self):
        return self.size == self.k


# ---------------- Test ----------------
if __name__ == "__main__":
    for name, q in (("Brute  ", MyCircularQueueBrute(3)), ("Optimal", MyCircularQueueOptimal(3))):
        out = [q.en_queue(1), q.en_queue(2), q.en_queue(3), q.en_queue(4),
               q.rear(), q.is_full(), q.de_queue(), q.en_queue(4), q.rear()]
        print(name + ":", out)              # expected [T, T, T, False, 3, True, True, True, 4]
