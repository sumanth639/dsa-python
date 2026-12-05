"""
#110  Daily Temperatures   [Medium | Must]
Category : Stack & Queue  ->  Monotonic Stack
Link     : https://leetcode.com/problems/daily-temperatures/
Problem  : For each day, how many days until a warmer temperature? (0 if never)

How to run (open a terminal inside the "python" folder):
    python3 07_stack_and_queue/110_daily_temperatures.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: for each day look at the following days until a warmer one appears.
# Time: O(n^2)   Space: O(1)
def daily_temperatures_brute(temperatures):
    n = len(temperatures)
    result = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if temperatures[j] > temperatures[i]:
                result[i] = j - i
                break
    return result


# ---------------- Approach 2: Optimal (Monotonic Stack of indices) ----------------
# Idea: the stack holds days still waiting for a warmer day (temperatures decreasing).
#       When today is warmer than the day on top, that day's answer is (today - that day).
# Time: O(n)   Space: O(n)
def daily_temperatures_optimal(temperatures):
    n = len(temperatures)
    result = [0] * n
    stack = []                              # indices of days waiting
    for today in range(n):
        while stack and temperatures[stack[-1]] < temperatures[today]:
            day = stack.pop()
            result[day] = today - day       # found the warmer day for 'day'
        stack.append(today)
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    temps = [73, 74, 75, 71, 69, 72, 76, 73]    # expected [1, 1, 4, 2, 1, 1, 0, 0]
    print("Brute  :", daily_temperatures_brute(temps))
    print("Optimal:", daily_temperatures_optimal(temps))
