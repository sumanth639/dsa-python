"""
#220  Gas Station   [Medium | Must]
Category : Greedy  ->  Greedy Choice / Scheduling
Link     : https://leetcode.com/problems/gas-station/
Problem  : Gas stations on a circle. Return the index to start from to complete one full lap (or -1).

How to run (open a terminal inside the "python" folder):
    python3 13_greedy/220_gas_station.py
"""

# ---------------- Approach 1: Brute Force (try every starting station) ----------------
# Idea: simulate the whole lap from each start; if the tank never goes negative, it works.
# Time: O(n^2)   Space: O(1)
def can_complete_circuit_brute(gas, cost):
    n = len(gas)
    for start in range(n):
        tank = 0
        possible = True
        for step in range(n):
            station = (start + step) % n    # wrap around the circle
            tank += gas[station] - cost[station]
            if tank < 0:
                possible = False
                break
        if possible:
            return start
    return -1


# ---------------- Approach 2: Optimal (Greedy, one pass) ----------------
# Idea: (1) If total gas < total cost, no start works. (2) Otherwise a start exists:
#       whenever the tank goes negative at station i, no station up to i can be the start,
#       so restart from i + 1.
# Time: O(n)   Space: O(1)
def can_complete_circuit_optimal(gas, cost):
    if sum(gas) < sum(cost):
        return -1
    tank = 0
    start = 0
    for i in range(len(gas)):
        tank += gas[i] - cost[i]
        if tank < 0:                        # cannot get past station i from 'start'
            start = i + 1
            tank = 0
    return start


# ---------------- Test ----------------
if __name__ == "__main__":
    for gas, cost in (([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]), ([2, 3, 4], [3, 4, 3])):     # expected 3, -1
        print("Brute  :", can_complete_circuit_brute(gas, cost))
        print("Optimal:", can_complete_circuit_optimal(gas, cost))
