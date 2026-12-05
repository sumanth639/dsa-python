"""
#83  Insert Delete GetRandom O(1)   [Medium | Should]
Category : Hashing  ->  Design with HashMap / HashSet
Link     : https://leetcode.com/problems/insert-delete-getrandom-o1/
Problem  : Design a set with insert, remove and getRandom, all in average O(1).

How to run (open a terminal inside the "python" folder):
    python3 03_hashing/083_insert_delete_getrandom_o_1.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: store values in a plain list. Insert checks the whole list, remove searches the list.
# Time: insert O(n), remove O(n), getRandom O(1)   Space: O(n)
import random


class RandomizedSetBrute:
    def __init__(self):
        self.items = []

    def insert(self, val):
        if val in self.items:               # O(n) scan
            return False
        self.items.append(val)
        return True

    def remove(self, val):
        if val not in self.items:
            return False
        self.items.remove(val)              # O(n): finds it, then shifts everything left
        return True

    def get_random(self):
        return random.choice(self.items)


# ---------------- Approach 2: Optimal (list + dictionary of positions) ----------------
# Idea: a list gives O(1) random pick, a dict (value -> index) gives O(1) lookup.
#       To remove in O(1): swap the element with the LAST one, then pop the last.
# Time: all operations O(1)   Space: O(n)
class RandomizedSetOptimal:
    def __init__(self):
        self.items = []
        self.index_of = {}                  # value -> its position in the list

    def insert(self, val):
        if val in self.index_of:
            return False
        self.index_of[val] = len(self.items)
        self.items.append(val)
        return True

    def remove(self, val):
        if val not in self.index_of:
            return False
        index = self.index_of[val]
        last = self.items[-1]
        self.items[index] = last            # move the last element into the hole
        self.index_of[last] = index
        self.items.pop()                    # remove the (now duplicate) last slot
        del self.index_of[val]
        return True

    def get_random(self):
        return random.choice(self.items)


# ---------------- Test ----------------
if __name__ == "__main__":
    for name, rs in (("Brute  ", RandomizedSetBrute()), ("Optimal", RandomizedSetOptimal())):
        results = [rs.insert(1), rs.remove(2), rs.insert(2),
                   rs.get_random() in (1, 2), rs.remove(1), rs.insert(2), rs.get_random()]
        # expected [True, False, True, True, True, False, 2]
        print(name + ":", results)
