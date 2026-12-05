"""
#101  Copy List with Random Pointer   [Medium | Should]
Category : Linked List  ->  Merge / Sort / Misc
Link     : https://leetcode.com/problems/copy-list-with-random-pointer/
Problem  : Deep-copy a linked list where every node also has a 'random' pointer to any node (or None).

How to run (open a terminal inside the "python" folder):
    python3 06_linked_list/101_copy_list_with_random_pointer.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: first copy all nodes in a row (ignoring 'random'). Then for each node, find the
#       INDEX of its random target by walking the original list, and walk the copy to that index.
# Time: O(n^2)   Space: O(1) extra
class RandomNode:
    def __init__(self, val, next=None, random=None):
        self.val = val
        self.next = next
        self.random = random


def copy_random_list_brute(head):
    if not head:
        return None
    # step 1: copy the 'next' chain
    dummy = RandomNode(0)
    tail = dummy
    node = head
    while node:
        tail.next = RandomNode(node.val)
        tail = tail.next
        node = node.next
    # step 2: set each copy's random by index
    old, new = head, dummy.next
    while old:
        if old.random:
            index = 0                       # position of old.random in the original list
            probe = head
            while probe is not old.random:
                probe = probe.next
                index += 1
            target = dummy.next             # walk the copy to the same position
            for _ in range(index):
                target = target.next
            new.random = target
        old, new = old.next, new.next
    return dummy.next


# ---------------- Approach 2: Optimal (HashMap old node -> new node) ----------------
# Idea: pass 1 creates every copy and records  old -> copy  in a dictionary.
#       Pass 2 uses the dictionary to wire up 'next' and 'random' in O(1) each.
#       (There is also an O(1)-space trick that weaves copies between the originals.)
# Time: O(n)   Space: O(n)
def copy_random_list_optimal(head):
    copies = {None: None}                   # None maps to None so we need no special cases
    node = head
    while node:
        copies[node] = RandomNode(node.val)
        node = node.next
    node = head
    while node:
        copies[node].next = copies[node.next]
        copies[node].random = copies[node.random]
        node = node.next
    return copies[head]


# ---------------- Test ----------------
def build_random_list(pairs):
    """pairs = [[value, index_of_random_or_None], ...]"""
    nodes = [RandomNode(v) for v, _ in pairs]
    for i, (_, r) in enumerate(pairs):
        if i + 1 < len(nodes):
            nodes[i].next = nodes[i + 1]
        if r is not None:
            nodes[i].random = nodes[r]
    return nodes[0]


def to_pairs(head):
    """Turn a random-list back into [[value, index_of_random_or_None], ...] for printing."""
    nodes, node = [], head
    while node:
        nodes.append(node)
        node = node.next
    return [[n.val, nodes.index(n.random) if n.random else None] for n in nodes]


if __name__ == "__main__":
    pairs = [[7, None], [13, 0], [11, 4], [10, 2], [1, 0]]
    original = build_random_list(pairs)
    copy_b = copy_random_list_brute(original)
    copy_o = copy_random_list_optimal(original)
    print("Brute  :", to_pairs(copy_b), "new nodes:", copy_b is not original)
    print("Optimal:", to_pairs(copy_o), "new nodes:", copy_o is not original)
