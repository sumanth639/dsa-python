"""
helpers.py - small shared building blocks used by the Linked List / Tree problems.
You do NOT run this file. Other files import from it.
"""


class ListNode:
    """One node of a singly linked list."""
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def build_list(arr):
    """[1, 2, 3] -> 1 -> 2 -> 3 -> None  (returns the head node)."""
    dummy = ListNode(0)
    tail = dummy
    for x in arr:
        tail.next = ListNode(x)
        tail = tail.next
    return dummy.next


def list_to_array(head):
    """Linked list -> normal Python list (handy for printing)."""
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


class TreeNode:
    """One node of a binary tree."""
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(arr):
    """Level-order list -> tree. None means 'no node'.  e.g. [1, 2, 3, None, 4]"""
    if not arr or arr[0] is None:
        return None
    root = TreeNode(arr[0])
    queue = [root]
    i = 1
    while queue and i < len(arr):
        node = queue.pop(0)
        if i < len(arr) and arr[i] is not None:
            node.left = TreeNode(arr[i])
            queue.append(node.left)
        i += 1
        if i < len(arr) and arr[i] is not None:
            node.right = TreeNode(arr[i])
            queue.append(node.right)
        i += 1
    return root


def tree_to_array(root):
    """Tree -> level-order list (None for missing nodes). Handy for printing."""
    if not root:
        return []
    out = []
    queue = [root]
    while queue:
        node = queue.pop(0)
        if node:
            out.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            out.append(None)
    while out and out[-1] is None:      # drop trailing Nones
        out.pop()
    return out
