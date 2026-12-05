"""
#178  Course Schedule II   [Medium | Must]
Category : Graphs  ->  Graph Traversal / Cycle / Topo Sort
Link     : https://leetcode.com/problems/course-schedule-ii/
Problem  : Return an order in which you can take all courses (prerequisite pairs [course, mustTakeFirst]); [] if impossible.

How to run (open a terminal inside the "python" folder):
    python3 12_graphs/178_course_schedule_ii.py
"""

# ---------------- Approach 1: Brute Force (repeatedly scan for a course that is ready) ----------------
# Idea: loop over all courses again and again; take any course whose prerequisites are all
#       already taken. If a full scan takes nothing new, we are stuck (cycle) -> [].
# Time: O(V * (V + E))   Space: O(V)
def find_order_brute(num_courses, prerequisites):
    taken = set()
    order = []
    while len(order) < num_courses:
        progress = False
        for course in range(num_courses):
            if course in taken:
                continue
            needs = [pre for c, pre in prerequisites if c == course]
            if all(pre in taken for pre in needs):          # everything required is done
                taken.add(course)
                order.append(course)
                progress = True
        if not progress:
            return []
    return order


# ---------------- Approach 2: Optimal (Kahn's algorithm, record the order) ----------------
# Idea: same as Course Schedule I, but remember the order in which courses leave the queue.
# Time: O(V + E)   Space: O(V + E)
def find_order_optimal(num_courses, prerequisites):
    graph = [[] for _ in range(num_courses)]
    indegree = [0] * num_courses
    for course, pre in prerequisites:
        graph[pre].append(course)
        indegree[course] += 1
    queue = [c for c in range(num_courses) if indegree[c] == 0]
    order = []
    while queue:
        course = queue.pop(0)
        order.append(course)
        for nxt in graph[course]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)
    return order if len(order) == num_courses else []


# ---------------- Test ----------------
def check(order, n, prerequisites):
    """Several orders can be correct, so verify the order instead of comparing text."""
    if order == []:
        return "impossible"
    position = {course: i for i, course in enumerate(order)}
    return len(order) == n and all(position[pre] < position[c] for c, pre in prerequisites)


if __name__ == "__main__":
    tests = [(4, [[1, 0], [2, 0], [3, 1], [3, 2]]), (2, [[1, 0], [0, 1]])]     # expected True, impossible
    for n, pre in tests:
        print("Brute  :", check(find_order_brute(n, pre), n, pre))
        print("Optimal:", check(find_order_optimal(n, pre), n, pre))
