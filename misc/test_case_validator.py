
import sys
import re

def main():
    data = sys.stdin.read()
    if data == "":
        print("False")
        return

    lines = data.splitlines()
    if not lines:
        print("False")
        return

    # Strictly no empty/blank lines and no leading/trailing spaces on any line
    for ln in lines:
        if ln == "" or ln.strip() == "":
            print("False")
            return
        if ln != ln.strip():
            print("False")
            return

    # First line: exactly one non-negative integer token (no other chars)
    if not re.fullmatch(r"\d+", lines[0]):
        print("False")
        return
    try:
        t = int(lines[0])
    except Exception:
        print("False")
        return
    if not (1 <= t <= 1000):
        print("False")
        return

    # Must have exactly t test case lines
    if len(lines) != 1 + t:
        print("False")
        return

    for i in range(1, 1 + t):
        line = lines[i]

        # Only digits and spaces; forbid tabs/other whitespace
        if not re.fullmatch(r"[0-9 ]+", line):
            print("False")
            return

        parts = line.split()  # splits on runs of spaces
        if len(parts) != 3:
            print("False")
            return

        try:
            x = int(parts[0])
            k = int(parts[1])
            m = int(parts[2])
        except Exception:
            print("False")
            return

        if not (1 <= x <= 10**18):
            print("False")
            return
        if not (2 <= k <= 10**9):
            print("False")
            return
        if not (1 <= m <= 10**9):
            print("False")
            return

        # Structural property: at least one allowed jump length exists in [1, m]
        # Allowed count = m - floor(m/k); must be > 0.
        if m - (m // k) <= 0:
            print("False")
            return

    print("True")

if __name__ == "__main__":
    main()
