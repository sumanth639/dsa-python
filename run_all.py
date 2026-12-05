"""
run_all.py - runs every Python solution and tells you if a file crashed.

How to run (from inside the "python" folder):
    python3 run_all.py            # run everything
    python3 run_all.py trees      # run only the "trees" folder
"""
import glob
import os
import subprocess
import sys

here = os.path.dirname(os.path.abspath(__file__))
only = sys.argv[1] if len(sys.argv) > 1 else ""

files = sorted(glob.glob(os.path.join(here, "*", "*.py")))
failed = 0
for path in files:
    folder = os.path.basename(os.path.dirname(path))
    if only and only not in folder:
        continue
    result = subprocess.run([sys.executable, path], capture_output=True, text=True, cwd=here)
    status = "OK  " if result.returncode == 0 else "FAIL"
    if result.returncode != 0:
        failed += 1
    print(status, folder + "/" + os.path.basename(path))
print("\nDone. Failed files:", failed)
