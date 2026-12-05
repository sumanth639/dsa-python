"""
#114  Car Fleet   [Medium | Should]
Category : Stack & Queue  ->  Monotonic Stack
Link     : https://leetcode.com/problems/car-fleet/
Problem  : Cars drive to a target at different speeds and cannot pass each other. Count the fleets that arrive.

How to run (open a terminal inside the "python" folder):
    python3 07_stack_and_queue/114_car_fleet.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: compute each car's arrival time if it drove alone. A car forms its OWN fleet
#       exactly when it would arrive LATER than every car ahead of it (otherwise it
#       catches up and joins). Check every car against all cars ahead.
# Time: O(n^2)   Space: O(n)
def car_fleet_brute(target, position, speed):
    n = len(position)
    time = [(target - position[i]) / speed[i] for i in range(n)]
    fleets = 0
    for i in range(n):
        leads_alone = True
        for j in range(n):
            if position[j] > position[i] and time[j] >= time[i]:
                leads_alone = False         # someone ahead is slower or equal -> we join their fleet
                break
        if leads_alone:
            fleets += 1
    return fleets


# ---------------- Approach 2: Optimal (sort by position + one pass) ----------------
# Idea: look at cars from closest-to-target to farthest. Keep the arrival time of the
#       last fleet. A car that arrives later than that starts a new fleet.
# Time: O(n log n)   Space: O(n)
def car_fleet_optimal(target, position, speed):
    cars = sorted(zip(position, speed), reverse=True)   # closest to the target first
    fleets = 0
    slowest_time = 0
    for pos, spd in cars:
        arrival = (target - pos) / spd
        if arrival > slowest_time:          # cannot catch the fleet ahead -> new fleet
            fleets += 1
            slowest_time = arrival
    return fleets


# ---------------- Test ----------------
if __name__ == "__main__":
    target, position, speed = 12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]     # expected 3
    print("Brute  :", car_fleet_brute(target, position, speed))
    print("Optimal:", car_fleet_optimal(target, position, speed))
