"""
#67  Reverse Words in a String   [Medium | Should]
Category : Strings  ->  Two Pointers
Link     : https://leetcode.com/problems/reverse-words-in-a-string/
Problem  : Reverse the order of the words in a string (trim extra spaces).

How to run (open a terminal inside the "python" folder):
    python3 02_strings/067_reverse_words_in_a_string.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: scan character by character, collect words by hand, then join them backwards.
# Time: O(n)   Space: O(n)
def reverse_words_brute(s):
    words = []
    current = ""
    for ch in s:
        if ch == " ":
            if current != "":               # a word just ended
                words.append(current)
                current = ""
        else:
            current += ch
    if current != "":
        words.append(current)
    result = ""
    for i in range(len(words) - 1, -1, -1):
        result += words[i]
        if i != 0:
            result += " "
    return result


# ---------------- Approach 2: Optimal (built-in split + reverse) ----------------
# Idea: split() with no arguments already removes extra spaces. Reverse and join.
# Time: O(n)   Space: O(n)
def reverse_words_optimal(s):
    return " ".join(s.split()[::-1])


# ---------------- Test ----------------
if __name__ == "__main__":
    s = "  the sky   is blue "               # expected "blue is sky the"
    print("Brute  :", reverse_words_brute(s))
    print("Optimal:", reverse_words_optimal(s))
