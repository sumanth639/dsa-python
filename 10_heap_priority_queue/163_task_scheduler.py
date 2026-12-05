"""
#163  Task Scheduler   [Medium | Should]
Category : Heap / Priority Queue  ->  Scheduling / Two Heaps
Link     : https://leetcode.com/problems/task-scheduler/
Problem  : CPU runs one task per time unit; the same task needs n units of cooldown. Return the least total time.

How to run (open a terminal inside the "python" folder):
    python3 10_heap_priority_queue/163_task_scheduler.py
"""

# ---------------- Approach 1: Brute Force (simulate every time unit) ----------------
# Idea: at each time unit, among the tasks that are off cooldown and still have work left,
#       run the one with the MOST remaining runs. If none is available, the CPU idles.
# Time: O(total time * 26)   Space: O(26)
def least_interval_brute(tasks, n):
    remaining = {}
    for task in tasks:
        remaining[task] = remaining.get(task, 0) + 1
    next_free = {task: 0 for task in remaining}     # earliest time each task may run again
    time = 0
    done = 0
    while done < len(tasks):
        best = None
        for task, left in remaining.items():
            if left > 0 and next_free[task] <= time:
                if best is None or left > remaining[best]:
                    best = task
        if best is not None:
            remaining[best] -= 1
            next_free[best] = time + n + 1          # cooldown starts now
            done += 1
        time += 1                                   # (idle if nothing was run)
    return time


# ---------------- Approach 2: Optimal (math formula) ----------------
# Idea: the most frequent task decides the length. Place its runs as "frames" with
#       n gaps between them: (maxCount - 1) frames of size (n + 1), plus a final row that
#       holds every task having the max count. Never less than len(tasks).
# Time: O(n)   Space: O(1)
def least_interval_optimal(tasks, n):
    count = {}
    for task in tasks:
        count[task] = count.get(task, 0) + 1
    max_count = max(count.values())
    how_many_max = sum(1 for c in count.values() if c == max_count)
    return max(len(tasks), (max_count - 1) * (n + 1) + how_many_max)


# ---------------- Test ----------------
if __name__ == "__main__":
    for tasks, n in ((["A", "A", "A", "B", "B", "B"], 2), (["A", "A", "A", "B", "B", "B"], 0)):   # expected 8, 6
        print("Brute  :", least_interval_brute(tasks, n))
        print("Optimal:", least_interval_optimal(tasks, n))
