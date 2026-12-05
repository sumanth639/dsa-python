"""
#217  Lemonade Change   [Easy | Must]
Category : Greedy  ->  Greedy Choice / Scheduling
Link     : https://leetcode.com/problems/lemonade-change/
Problem  : Lemonade costs 5. Customers pay with 5, 10 or 20 bills, in order. Can you give correct change to everyone?

How to run (open a terminal inside the "python" folder):
    python3 13_greedy/217_lemonade_change.py
"""

# ---------------- Approach 1: Brute Force (keep a list of bills and search it) ----------------
# Idea: store every bill we hold in a list. For change, search the list for the right bills
#       and remove them. Prefer giving a 10 + 5 for a 20 (they are harder to replace).
# Time: O(n^2)   Space: O(n)
def lemonade_change_brute(bills):
    wallet = []
    for bill in bills:
        if bill == 5:
            wallet.append(5)
        elif bill == 10:
            if 5 not in wallet:
                return False
            wallet.remove(5)
            wallet.append(10)
        else:                               # bill == 20, we owe 15
            if 10 in wallet and 5 in wallet:
                wallet.remove(10)
                wallet.remove(5)
            elif wallet.count(5) >= 3:
                for _ in range(3):
                    wallet.remove(5)
            else:
                return False
            wallet.append(20)
    return True


# ---------------- Approach 2: Optimal (just count 5s and 10s) ----------------
# Idea: 20-dollar bills are never used for change, so only the number of 5s and 10s matters.
# Time: O(n)   Space: O(1)
def lemonade_change_optimal(bills):
    fives = tens = 0
    for bill in bills:
        if bill == 5:
            fives += 1
        elif bill == 10:
            if fives == 0:
                return False
            fives -= 1
            tens += 1
        else:
            if tens > 0 and fives > 0:      # best change: 10 + 5
                tens -= 1
                fives -= 1
            elif fives >= 3:                # otherwise 5 + 5 + 5
                fives -= 3
            else:
                return False
    return True


# ---------------- Test ----------------
if __name__ == "__main__":
    for bills in ([5, 5, 5, 10, 20], [5, 5, 10, 10, 20]):       # expected True, False
        print("Brute  :", lemonade_change_brute(bills))
        print("Optimal:", lemonade_change_optimal(bills))
