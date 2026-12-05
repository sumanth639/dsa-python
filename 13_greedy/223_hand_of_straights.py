"""
#223  Hand of Straights   [Medium | Should]
Category : Greedy  ->  Greedy Choice / Scheduling
Link     : https://leetcode.com/problems/hand-of-straights/
Problem  : Can the cards be rearranged into groups of groupSize consecutive numbers?

How to run (open a terminal inside the "python" folder):
    python3 13_greedy/223_hand_of_straights.py
"""

# ---------------- Approach 1: Brute Force (sorted list, remove cards one by one) ----------------
# Idea: sort the hand. Repeatedly take the smallest card and try to remove the next
#       (groupSize - 1) consecutive cards from the list.
# Time: O(n^2)   Space: O(n)
def is_n_straight_hand_brute(hand, group_size):
    if len(hand) % group_size != 0:
        return False
    cards = sorted(hand)
    while cards:
        start = cards.pop(0)                # smallest remaining card starts a group
        for offset in range(1, group_size):
            if start + offset in cards:
                cards.remove(start + offset)
            else:
                return False
    return True


# ---------------- Approach 2: Optimal (counts + process values in sorted order) ----------------
# Idea: count each card value. Go through the distinct values smallest first; if value v
#       still has copies, they must start groups v, v+1, ... v+k-1, so subtract from the counts.
# Time: O(n log n)   Space: O(n)
def is_n_straight_hand_optimal(hand, group_size):
    if len(hand) % group_size != 0:
        return False
    count = {}
    for card in hand:
        count[card] = count.get(card, 0) + 1
    for value in sorted(count):
        copies = count[value]
        if copies > 0:
            for offset in range(group_size):
                if count.get(value + offset, 0) < copies:   # not enough cards for these groups
                    return False
                count[value + offset] -= copies
    return True


# ---------------- Test ----------------
if __name__ == "__main__":
    for hand, size in (([1, 2, 3, 6, 2, 3, 4, 7, 8], 3), ([1, 2, 3, 4, 5], 4)):     # expected True, False
        print("Brute  :", is_n_straight_hand_brute(hand, size))
        print("Optimal:", is_n_straight_hand_optimal(hand, size))
