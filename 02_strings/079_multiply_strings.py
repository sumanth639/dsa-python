"""
#79  Multiply Strings   [Medium | Should]
Category : Strings  ->  Parsing / Simulation
Link     : https://leetcode.com/problems/multiply-strings/
Problem  : Multiply two non-negative integers given as strings; return the product as a string.

How to run (open a terminal inside the "python" folder):
    python3 02_strings/079_multiply_strings.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: convert to integers, multiply, convert back. (Python ints can be huge.)
#       This is "cheating" in the real problem, but it is a good reference answer.
# Time: depends on the language   Space: O(n)
def multiply_brute(num1, num2):
    return str(int(num1) * int(num2))


# ---------------- Approach 2: Optimal (grade-school multiplication) ----------------
# Idea: digit i of num1 times digit j of num2 lands in positions i+j and i+j+1 of the answer.
#       Add into an array of digits and carry at the end.
# Time: O(n * m)   Space: O(n + m)
def multiply_optimal(num1, num2):
    if num1 == "0" or num2 == "0":
        return "0"
    n, m = len(num1), len(num2)
    result = [0] * (n + m)
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            product = int(num1[i]) * int(num2[j]) + result[i + j + 1]
            result[i + j + 1] = product % 10        # digit stays here
            result[i + j] += product // 10          # carry goes one place left
    # drop leading zeros
    start = 0
    while start < len(result) - 1 and result[start] == 0:
        start += 1
    return "".join(str(d) for d in result[start:])


# ---------------- Test ----------------
if __name__ == "__main__":
    for a, b in (("2", "3"), ("123", "456")):       # expected "6", "56088"
        print("Brute  :", multiply_brute(a, b))
        print("Optimal:", multiply_optimal(a, b))
