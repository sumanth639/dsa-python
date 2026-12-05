"""
#185  Cheapest Flights Within K Stops (Bellman-Ford)   [Medium | Should]
Category : Graphs  ->  Shortest Path / MST
Link     : https://leetcode.com/problems/cheapest-flights-within-k-stops/
Problem  : Cheapest price from src to dst using at most k stops (flights are [from, to, price]); -1 if impossible.

How to run (open a terminal inside the "python" folder):
    python3 12_graphs/185_cheapest_flights_within_k_stops_bellman_ford.py
"""

# ---------------- Approach 1: Brute Force (DFS trying every route) ----------------
# Idea: from the source, try every flight recursively while we still have stops left.
#       Keep the smallest total price found at the destination.
# Time: exponential   Space: O(k) recursion
def find_cheapest_price_brute(n, flights, src, dst, k):
    graph = {i: [] for i in range(n)}
    for a, b, price in flights:
        graph[a].append((b, price))

    best = float("inf")

    def dfs(city, stops_used, cost):
        nonlocal best
        if city == dst:
            best = min(best, cost)
            return
        if stops_used > k:                  # no stops left (a stop is a city between src and dst)
            return
        for nxt, price in graph[city]:
            if cost + price < best:         # small prune: already too expensive
                dfs(nxt, stops_used + 1, cost + price)

    dfs(src, 0, 0)
    return -1 if best == float("inf") else best


# ---------------- Approach 2: Optimal (Bellman-Ford limited to k+1 flights) ----------------
# Idea: run Bellman-Ford but only k+1 rounds - round i allows paths of exactly i flights.
#       Each round reads from a COPY of the previous round so we never use more flights than allowed.
# Time: O((k + 1) * E)   Space: O(V)
def find_cheapest_price_optimal(n, flights, src, dst, k):
    prices = [float("inf")] * n
    prices[src] = 0
    for _ in range(k + 1):                  # at most k+1 flights = k stops
        previous = prices[:]                # snapshot of the previous round
        for a, b, price in flights:
            if previous[a] != float("inf") and previous[a] + price < prices[b]:
                prices[b] = previous[a] + price
    return -1 if prices[dst] == float("inf") else prices[dst]


# ---------------- Test ----------------
if __name__ == "__main__":
    flights = [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]]
    print("Brute  :", find_cheapest_price_brute(4, flights, 0, 3, 1))     # expected 700
    print("Optimal:", find_cheapest_price_optimal(4, flights, 0, 3, 1))
    flights = [[0, 1, 100], [1, 2, 100], [0, 2, 500]]
    for k in (1, 0):                                                      # expected 200, 500
        print("Brute  :", find_cheapest_price_brute(3, flights, 0, 2, k))
        print("Optimal:", find_cheapest_price_optimal(3, flights, 0, 2, k))
