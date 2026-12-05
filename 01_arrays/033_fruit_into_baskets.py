"""
#33  Fruit Into Baskets   [Medium | Should]
Category : Arrays  ->  Sliding Window
Link     : https://leetcode.com/problems/fruit-into-baskets/
Problem  : Pick up fruit from consecutive trees but carry only 2 fruit types. Return the max fruits collected.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/033_fruit_into_baskets.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: from every start tree walk right while we have at most 2 different types.
# Time: O(n^2)   Space: O(1)
def total_fruit_brute(fruits):
    best = 0
    for start in range(len(fruits)):
        types = set()
        for end in range(start, len(fruits)):
            types.add(fruits[end])
            if len(types) > 2:              # a third type -> stop
                break
            best = max(best, end - start + 1)
    return best


# ---------------- Approach 2: Optimal (Variable Sliding Window + counts) ----------------
# Idea: window = longest stretch with at most 2 distinct types. Keep a count per type;
#       when a 3rd type appears shrink from the left until only 2 remain.
# Time: O(n)   Space: O(1)  (map holds at most 3 keys)
def total_fruit_optimal(fruits):
    count = {}                              # fruit type -> how many in the window
    left = 0
    best = 0
    for right in range(len(fruits)):
        count[fruits[right]] = count.get(fruits[right], 0) + 1
        while len(count) > 2:               # too many types -> shrink
            count[fruits[left]] -= 1
            if count[fruits[left]] == 0:
                del count[fruits[left]]     # that type left the window
            left += 1
        best = max(best, right - left + 1)
    return best


# ---------------- Test ----------------
if __name__ == "__main__":
    fruits = [1, 2, 3, 2, 2]                # expected 4  ([2,3,2,2])
    print("Brute  :", total_fruit_brute(fruits))
    print("Optimal:", total_fruit_optimal(fruits))
