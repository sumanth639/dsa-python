"""
#112  Asteroid Collision   [Medium | Should]
Category : Stack & Queue  ->  Monotonic Stack
Link     : https://leetcode.com/problems/asteroid-collision/
Problem  : Asteroids move along a line (sign = direction, size = abs value). Smaller ones explode on collision. Return the survivors.

How to run (open a terminal inside the "python" folder):
    python3 07_stack_and_queue/112_asteroid_collision.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: repeatedly look for the first collision (a right-mover directly followed by a
#       left-mover), resolve it, and start looking again until none is left.
# Time: O(n^2)   Space: O(n)
def asteroid_collision_brute(asteroids):
    asteroids = asteroids[:]
    changed = True
    while changed:
        changed = False
        for i in range(len(asteroids) - 1):
            if asteroids[i] > 0 and asteroids[i + 1] < 0:       # they collide
                left, right = asteroids[i], -asteroids[i + 1]
                if left > right:
                    asteroids.pop(i + 1)        # right one explodes
                elif left < right:
                    asteroids.pop(i)            # left one explodes
                else:
                    asteroids.pop(i + 1)        # both explode
                    asteroids.pop(i)
                changed = True
                break
    return asteroids


# ---------------- Approach 2: Optimal (Stack) ----------------
# Idea: keep a stack of survivors. A left-moving asteroid can only collide with
#       right-movers on top of the stack. Keep fighting while it is still alive.
# Time: O(n)   Space: O(n)
def asteroid_collision_optimal(asteroids):
    stack = []
    for asteroid in asteroids:
        alive = True
        while alive and asteroid < 0 and stack and stack[-1] > 0:
            if stack[-1] < -asteroid:       # top is smaller -> top explodes, keep fighting
                stack.pop()
            elif stack[-1] == -asteroid:    # same size -> both explode
                stack.pop()
                alive = False
            else:                           # top is bigger -> this one explodes
                alive = False
        if alive:
            stack.append(asteroid)
    return stack


# ---------------- Test ----------------
if __name__ == "__main__":
    for arr in ([5, 10, -5], [8, -8], [10, 2, -5], [-2, -1, 1, 2]):     # expected [5,10], [], [10], [-2,-1,1,2]
        print("Brute  :", asteroid_collision_brute(arr))
        print("Optimal:", asteroid_collision_optimal(arr))
