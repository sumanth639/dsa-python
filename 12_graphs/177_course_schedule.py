"""
#177  Course Schedule   [Medium | Must]
Category : Graphs  ->  Graph Traversal / Cycle / Topo Sort
Link     : https://leetcode.com/problems/course-schedule/
Problem  : Can you finish all courses given prerequisite pairs [course, mustTakeFirst]? (i.e. is the graph free of cycles?)

How to run (open a terminal inside the "python" folder):
    python3 12_graphs/177_course_schedule.py
"""

# ---------------- Approach 1: Brute Force (DFS from every course: can it reach itself?) ----------------
# Idea: a cycle exists if some course can reach ITSELF by following prerequisite arrows.
#       For every course run a DFS and see if we come back to it.
# Time: O(V * (V + E))   Space: O(V)
def can_finish_brute(num_courses, prerequisites):
    graph = [[] for _ in range(num_courses)]
    for course, pre in prerequisites:
        graph[pre].append(course)           # arrow: pre -> course

    def reaches_itself(start):
        visited = set()
        stack = list(graph[start])
        while stack:
            node = stack.pop()
            if node == start:
                return True                 # came back to where we began -> cycle
            if node in visited:
                continue
            visited.add(node)
            stack.extend(graph[node])
        return False

    return not any(reaches_itself(c) for c in range(num_courses))


# ---------------- Approach 2: Optimal (Kahn's algorithm - topological sort with BFS) ----------------
# Idea: count how many prerequisites each course still needs ("in-degree"). Repeatedly take
#       a course needing 0, "finish" it, and lower the count of the courses depending on it.
#       If we finish every course there is no cycle.
# Time: O(V + E)   Space: O(V + E)
def can_finish_optimal(num_courses, prerequisites):
    graph = [[] for _ in range(num_courses)]
    indegree = [0] * num_courses
    for course, pre in prerequisites:
        graph[pre].append(course)
        indegree[course] += 1
    queue = [c for c in range(num_courses) if indegree[c] == 0]
    finished = 0
    while queue:
        course = queue.pop(0)
        finished += 1
        for nxt in graph[course]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:          # all its prerequisites are done
                queue.append(nxt)
    return finished == num_courses


# ---------------- Test ----------------
if __name__ == "__main__":
    for n, pre in ((2, [[1, 0]]), (2, [[1, 0], [0, 1]])):       # expected True, False
        print("Brute  :", can_finish_brute(n, pre))
        print("Optimal:", can_finish_optimal(n, pre))
