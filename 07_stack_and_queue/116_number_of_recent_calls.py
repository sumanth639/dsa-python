"""
#116  Number of Recent Calls   [Easy | Must]
Category : Stack & Queue  ->  Queue / Deque
Link     : https://leetcode.com/problems/number-of-recent-calls/
Problem  : Design RecentCounter: ping(t) returns how many pings happened in the last 3000 ms (inclusive).

How to run (open a terminal inside the "python" folder):
    python3 07_stack_and_queue/116_number_of_recent_calls.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: store every ping time. For each ping, count how many stored times are >= t - 3000.
# Time: ping() O(n)   Space: O(n)
class RecentCounterBrute:
    def __init__(self):
        self.times = []

    def ping(self, t):
        self.times.append(t)
        count = 0
        for time in self.times:
            if time >= t - 3000:
                count += 1
        return count


# ---------------- Approach 2: Optimal (Queue) ----------------
# Idea: pings arrive in increasing time order, so old pings are always at the FRONT.
#       Remove from the front while they are too old; the queue size is the answer.
# Time: amortized O(1)   Space: O(3000) at most
from collections import deque


class RecentCounterOptimal:
    def __init__(self):
        self.queue = deque()

    def ping(self, t):
        self.queue.append(t)
        while self.queue[0] < t - 3000:     # too old to count
            self.queue.popleft()
        return len(self.queue)


# ---------------- Test ----------------
if __name__ == "__main__":
    pings = [1, 100, 3001, 3002]            # expected [1, 2, 3, 3]
    for name, counter in (("Brute  ", RecentCounterBrute()), ("Optimal", RecentCounterOptimal())):
        print(name + ":", [counter.ping(t) for t in pings])
