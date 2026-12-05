"""
#108  Decode String   [Medium | Should]
Category : Stack & Queue  ->  Basic Stack
Link     : https://leetcode.com/problems/decode-string/
Problem  : Decode a string like 3[a2[c]] -> accaccacc  (k[encoded] means repeat encoded k times).

How to run (open a terminal inside the "python" folder):
    python3 07_stack_and_queue/108_decode_string.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: find an INNERMOST group like 2[c] (no brackets inside) with a regex and replace
#       it by its expansion. Repeat until no brackets remain.
# Time: O(n * depth * output)   Space: O(output)
import re


def decode_string_brute(s):
    pattern = re.compile(r"(\d+)\[([a-z]*)\]")      # number [ letters ]
    while "[" in s:
        s = pattern.sub(lambda m: m.group(2) * int(m.group(1)), s)
    return s


# ---------------- Approach 2: Optimal (Stack) ----------------
# Idea: scan the string. On '[' save the text so far and the repeat count on a stack
#       and start fresh. On ']' pop them and glue:  saved_text + current_text * count.
# Time: O(output length)   Space: O(depth)
def decode_string_optimal(s):
    stack = []
    current = ""
    number = 0
    for ch in s:
        if ch.isdigit():
            number = number * 10 + int(ch)  # numbers can have several digits (e.g. 12)
        elif ch == "[":
            stack.append((current, number)) # remember where we were
            current, number = "", 0
        elif ch == "]":
            previous, count = stack.pop()
            current = previous + current * count
        else:
            current += ch
    return current


# ---------------- Test ----------------
if __name__ == "__main__":
    for s in ("3[a]2[bc]", "3[a2[c]]", "2[abc]3[cd]ef"):    # expected aaabcbc, accaccacc, abcabccdcdcdef
        print("Brute  :", decode_string_brute(s))
        print("Optimal:", decode_string_optimal(s))
