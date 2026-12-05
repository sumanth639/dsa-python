"""
#125  Letter Combinations of a Phone Number   [Medium | Should]
Category : Recursion & Backtracking  ->  Permutations / Generation
Link     : https://leetcode.com/problems/letter-combinations-of-a-phone-number/
Problem  : Given digits 2-9 (like a phone keypad), return all possible letter combinations.

How to run (open a terminal inside the "python" folder):
    python3 08_recursion_and_backtracking/125_letter_combinations_of_a_phone_number.py
"""

# ---------------- Approach 1: Brute Force (iterative expansion) ----------------
# Idea: start with [""] . For each digit, replace every existing string by that string
#       plus each letter of the digit.   [""] -> ["a","b","c"] -> ["ad","ae","af","bd",...]
# Time: O(4^n * n)   Space: O(4^n * n)
PHONE = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl",
         "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}


def letter_combinations_brute(digits):
    if not digits:
        return []
    results = [""]
    for digit in digits:
        new_results = []
        for prefix in results:
            for letter in PHONE[digit]:
                new_results.append(prefix + letter)
        results = new_results
    return results


# ---------------- Approach 2: Optimal (Backtracking) ----------------
# Idea: choose one letter for digit 0, then recurse for digit 1, and so on. When all
#       digits have a letter, save the word. Same work, but only O(n) extra memory.
# Time: O(4^n * n)   Space: O(n) recursion
def letter_combinations_optimal(digits):
    if not digits:
        return []
    result = []
    path = []

    def backtrack(index):
        if index == len(digits):
            result.append("".join(path))
            return
        for letter in PHONE[digits[index]]:
            path.append(letter)             # choose
            backtrack(index + 1)            # explore
            path.pop()                      # un-choose

    backtrack(0)
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    digits = "23"                           # expected ad ae af bd be bf cd ce cf
    print("Brute  :", sorted(letter_combinations_brute(digits)))
    print("Optimal:", sorted(letter_combinations_optimal(digits)))
