"""
#84  LRU Cache   [Medium | Must]
Category : Hashing  ->  Design with HashMap / HashSet
Link     : https://leetcode.com/problems/lru-cache/
Problem  : Design an LRU (Least Recently Used) cache with get and put in O(1).

How to run (open a terminal inside the "python" folder):
    python3 03_hashing/084_lru_cache.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: a dictionary for values + a LIST that records usage order (oldest first).
#       Every access moves the key to the end of the list - that costs O(n).
# Time: get O(n), put O(n)   Space: O(capacity)
class LRUCacheBrute:
    def __init__(self, capacity):
        self.capacity = capacity
        self.data = {}
        self.order = []                     # least recently used key is at index 0

    def get(self, key):
        if key not in self.data:
            return -1
        self.order.remove(key)              # O(n)
        self.order.append(key)              # now it is the most recently used
        return self.data[key]

    def put(self, key, value):
        if key in self.data:
            self.order.remove(key)
        elif len(self.data) == self.capacity:
            oldest = self.order.pop(0)      # evict the least recently used
            del self.data[oldest]
        self.data[key] = value
        self.order.append(key)


# ---------------- Approach 2: Optimal (HashMap + Doubly Linked List) ----------------
# Idea: the dictionary finds a node in O(1). The doubly linked list keeps the usage order:
#       most recent next to 'head', least recent next to 'tail'. Moving/removing a node is O(1).
# Time: get O(1), put O(1)   Space: O(capacity)
class Node:
    def __init__(self, key=0, value=0):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCacheOptimal:
    def __init__(self, capacity):
        self.capacity = capacity
        self.map = {}                       # key -> Node
        self.head = Node()                  # dummy: right after it = most recently used
        self.tail = Node()                  # dummy: right before it = least recently used
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node):                # cut a node out of the list
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_front(self, node):             # put a node right after head
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node

    def get(self, key):
        if key not in self.map:
            return -1
        node = self.map[key]
        self._remove(node)
        self._add_front(node)               # it is now the most recently used
        return node.value

    def put(self, key, value):
        if key in self.map:
            self._remove(self.map[key])
        node = Node(key, value)
        self.map[key] = node
        self._add_front(node)
        if len(self.map) > self.capacity:
            lru = self.tail.prev            # least recently used node
            self._remove(lru)
            del self.map[lru.key]


# ---------------- Test ----------------
if __name__ == "__main__":
    for name, cache in (("Brute  ", LRUCacheBrute(2)), ("Optimal", LRUCacheOptimal(2))):
        cache.put(1, 1)
        cache.put(2, 2)
        out = [cache.get(1)]                # 1
        cache.put(3, 3)                     # evicts key 2
        out.append(cache.get(2))            # -1
        cache.put(4, 4)                     # evicts key 1
        out += [cache.get(1), cache.get(3), cache.get(4)]   # -1, 3, 4
        print(name + ":", out)              # expected [1, -1, -1, 3, 4]
