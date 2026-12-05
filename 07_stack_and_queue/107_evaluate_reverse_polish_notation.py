"""
#107  Evaluate Reverse Polish Notation   [Medium | Should]
Category : Stack & Queue  ->  Basic Stack
Link     : https://leetcode.com/problems/evaluate-reverse-polish-notation/
Problem  : Evaluate an arithmetic expression given in Reverse Polish Notation.

How to run (open a terminal inside the "python" folder):
    python3 07_stack_and_queue/107_evaluate_reverse_polish_notation.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: repeatedly find the FIRST operator in the token list, compute it with the two
#       numbers right before it, and replace those 3 tokens by the result.
# Time: O(n^2)   Space: O(n)
def apply_op(a, b, op):
    """Helper: do one calculation. Division truncates toward zero."""
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    return int(a / b)


def eval_rpn_brute(tokens):
    tokens = tokens[:]
    while len(tokens) > 1:
        for i, token in enumerate(tokens):
            if token in ("+", "-", "*", "/"):
                result = apply_op(int(tokens[i - 2]), int(tokens[i - 1]), token)
                tokens[i - 2:i + 1] = [str(result)]     # replace 3 tokens with the answer
                break
    return int(tokens[0])


# ---------------- Approach 2: Optimal (Stack) ----------------
# Idea: numbers go on the stack. When an operator arrives, pop the top two numbers
#       (second popped is the LEFT operand), compute, and push the result.
# Time: O(n)   Space: O(n)
def eval_rpn_optimal(tokens):
    stack = []
    for token in tokens:
        if token in ("+", "-", "*", "/"):
            b = stack.pop()                 # right operand
            a = stack.pop()                 # left operand
            stack.append(apply_op(a, b, token))
        else:
            stack.append(int(token))
    return stack[0]


# ---------------- Test ----------------
if __name__ == "__main__":
    for tokens in (["2", "1", "+", "3", "*"], ["4", "13", "5", "/", "+"]):   # expected 9, 6
        print("Brute  :", eval_rpn_brute(tokens))
        print("Optimal:", eval_rpn_optimal(tokens))
