"""
#182  Accounts Merge   [Medium | Should]
Category : Graphs  ->  Union Find (DSU)
Link     : https://leetcode.com/problems/accounts-merge/
Problem  : Merge accounts that share at least one email. Return each merged account as [name, sorted emails...].

How to run (open a terminal inside the "python" folder):
    python3 12_graphs/182_accounts_merge.py
"""

# ---------------- Approach 1: Brute Force (keep merging overlapping accounts until stable) ----------------
# Idea: turn each account into (name, set of emails). Repeatedly look for two accounts
#       that share an email and merge them. Stop when a full pass finds nothing to merge.
# Time: O(n^3)   Space: O(n)
def accounts_merge_brute(accounts):
    groups = [(acc[0], set(acc[1:])) for acc in accounts]
    merged_something = True
    while merged_something:
        merged_something = False
        for i in range(len(groups)):
            for j in range(i + 1, len(groups)):
                if groups[i][1] & groups[j][1]:     # they share an email
                    groups[i] = (groups[i][0], groups[i][1] | groups[j][1])
                    groups.pop(j)
                    merged_something = True
                    break
            if merged_something:
                break
    return [[name] + sorted(emails) for name, emails in groups]


# ---------------- Approach 2: Optimal (Union-Find on emails) ----------------
# Idea: every email is a node. All emails inside one account are unioned together.
#       Afterwards, emails with the same leader belong to the same person.
# Time: O(N * alpha(N)) (N = total emails)   Space: O(N)
def accounts_merge_optimal(accounts):
    parent = {}
    owner = {}                              # email -> account name

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for account in accounts:
        name = account[0]
        first = account[1]
        for email in account[1:]:
            if email not in parent:
                parent[email] = email
            owner[email] = name
            parent[find(email)] = find(first)       # union with the account's first email

    groups = {}
    for email in parent:
        groups.setdefault(find(email), []).append(email)
    return [[owner[root]] + sorted(emails) for root, emails in groups.items()]


# ---------------- Test ----------------
if __name__ == "__main__":
    accounts = [["John", "johnsmith@mail.com", "john_newyork@mail.com"],
                ["John", "johnsmith@mail.com", "john00@mail.com"],
                ["Mary", "mary@mail.com"],
                ["John", "johnnybravo@mail.com"]]
    # expected 3 accounts: John (3 emails), Mary, John (johnnybravo)
    print("Brute  :", sorted(accounts_merge_brute(accounts)))
    print("Optimal:", sorted(accounts_merge_optimal(accounts)))
