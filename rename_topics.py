"""
rename_topics.py - puts the topic folders in learning order (01_, 02_, ...).

How to run (open a terminal at the repository root):
    python3 rename_topics.py

Safe to run twice: folders that are already renamed are skipped.
It also fixes the "How to run" paths written inside each solution file.
"""
import os

ORDER = [
    "arrays",
    "strings",
    "hashing",
    "math_and_number_theory",
    "bit_manipulation",
    "linked_list",
    "stack_and_queue",
    "recursion_and_backtracking",
    "trees",
    "heap_priority_queue",
    "trie",
    "graphs",
    "greedy",
    "dynamic_programming",
]

here = os.path.dirname(os.path.abspath(__file__))

for i, name in enumerate(ORDER, start=1):
    new = f"{i:02d}_{name}"
    old_path = os.path.join(here, name)
    new_path = os.path.join(here, new)
    if not os.path.isdir(old_path):
        print("skip (not found / already renamed):", name)
        continue
    os.rename(old_path, new_path)

    # update the "python3 <folder>/file.py" line inside each file
    for fn in os.listdir(new_path):
        if not fn.endswith(".py"):
            continue
        fp = os.path.join(new_path, fn)
        with open(fp, encoding="utf-8") as f:
            text = f.read()
        fixed = text.replace(
            'How to run (open a terminal inside the "python" folder):',
            "How to run (open a terminal at the repository root):",
        )
        fixed = fixed.replace(f"python3 {name}/", f"python3 {new}/")
        if fixed != text:
            with open(fp, "w", encoding="utf-8", newline="") as f:
                f.write(fixed)
    print(f"{name:28} ->  {new}")

print("\nDone.")
