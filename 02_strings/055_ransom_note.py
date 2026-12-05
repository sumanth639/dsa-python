"""
#55  Ransom Note   [Easy | Must]
Category : Strings  ->  Counting / Frequency
Link     : https://leetcode.com/problems/ransom-note/
Problem  : Can ransomNote be built from the letters of magazine (each letter used once)?

How to run (open a terminal inside the "python" folder):
    python3 02_strings/055_ransom_note.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: for every letter of the note, find it in the magazine and cross it out.
# Time: O(n * m)   Space: O(m)
def can_construct_brute(ransom_note, magazine):
    letters = list(magazine)
    for ch in ransom_note:
        if ch in letters:
            letters.remove(ch)              # use up that letter
        else:
            return False
    return True


# ---------------- Approach 2: Optimal (Frequency counting) ----------------
# Idea: count the magazine letters once, then spend one count per note letter.
# Time: O(n + m)   Space: O(1) (26 letters)
def can_construct_optimal(ransom_note, magazine):
    count = {}
    for ch in magazine:
        count[ch] = count.get(ch, 0) + 1
    for ch in ransom_note:
        if count.get(ch, 0) == 0:           # no copy of this letter left
            return False
        count[ch] -= 1
    return True


# ---------------- Test ----------------
if __name__ == "__main__":
    print("Brute  :", can_construct_brute("aa", "aab"))      # expected True
    print("Optimal:", can_construct_optimal("aa", "aab"))
    print("Brute  :", can_construct_brute("aa", "ab"))       # expected False
    print("Optimal:", can_construct_optimal("aa", "ab"))
