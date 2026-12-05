"""
#46  Minimum Arrows to Burst Balloons   [Medium | Should]
Category : Arrays  ->  Sorting & Intervals
Link     : https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/
Problem  : Balloons are intervals on the x-axis. An arrow at x bursts all balloons covering x. Find the fewest arrows.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/046_minimum_arrows_to_burst_balloons.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: sort by start. Keep a list of "arrow groups" (each group = the shared overlap
#       of its balloons). Put each balloon in a group it overlaps, else create a new group.
# Time: O(n^2)   Space: O(n)
def find_min_arrows_brute(points):
    points = sorted(points)
    groups = []                             # each group is [shared_start, shared_end]
    for start, end in points:
        placed = False
        for group in groups:                # look through ALL groups
            if start <= group[1]:           # overlaps this group's shared area
                group[0] = max(group[0], start)
                group[1] = min(group[1], end)
                placed = True
                break
        if not placed:
            groups.append([start, end])
    return len(groups)


# ---------------- Approach 2: Optimal (Greedy: sort by END) ----------------
# Idea: shoot at the END of the first balloon (bursts the most). Every balloon that
#       starts at or before that arrow position is burst too. Otherwise shoot a new arrow.
# Time: O(n log n)   Space: O(1)
def find_min_arrows_optimal(points):
    points = sorted(points, key=lambda x: x[1])
    arrows = 1
    arrow_pos = points[0][1]                # first arrow at the end of the first balloon
    for start, end in points[1:]:
        if start > arrow_pos:               # not burst by the current arrow
            arrows += 1
            arrow_pos = end
    return arrows


# ---------------- Test ----------------
if __name__ == "__main__":
    points = [[10, 16], [2, 8], [1, 6], [7, 12]]            # expected 2
    print("Brute  :", find_min_arrows_brute(points))
    print("Optimal:", find_min_arrows_optimal(points))
