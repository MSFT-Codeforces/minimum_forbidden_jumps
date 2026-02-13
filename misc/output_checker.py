
import os
import re
from typing import List, Tuple

_INT_RE = re.compile(r"^[0-9]+$")


def _normalize_newlines(s: str) -> str:
    return s.replace("\r\n", "\n").replace("\r", "\n")


def _count_trailing_newlines(s: str) -> int:
    i = len(s) - 1
    cnt = 0
    while i >= 0 and s[i] == "\n":
        cnt += 1
        i -= 1
    return cnt


def _parse_input(input_text: str) -> Tuple[int, List[Tuple[int, int, int]]]:
    s = _normalize_newlines(input_text)
    toks = s.split()
    if not toks:
        raise ValueError("input is empty")

    try:
        t = int(toks[0])
    except Exception as e:
        raise ValueError("failed to parse t") from e

    if t < 1:
        raise ValueError(f"t must be >= 1, got {t}")
    # Constraints say t <= 1000; keep as a sanity check (inputs are assumed valid).
    if t > 1000:
        raise ValueError(f"t must be <= 1000, got {t}")

    need = 1 + 3 * t
    if len(toks) < need:
        raise ValueError(f"too few integers: expected {need}, got {len(toks)}")

    cases: List[Tuple[int, int, int]] = []
    idx = 1
    for ci in range(1, t + 1):
        try:
            x = int(toks[idx])
            k = int(toks[idx + 1])
            m = int(toks[idx + 2])
        except Exception as e:
            raise ValueError(f"failed to parse x,k,m for case {ci}") from e

        # Sanity-check constraints from statement
        if not (1 <= x <= 10**18):
            raise ValueError(f"case {ci}: x out of range [1..1e18], got {x}")
        if not (2 <= k <= 10**9):
            raise ValueError(f"case {ci}: k out of range [2..1e9], got {k}")
        if not (1 <= m <= 10**9):
            raise ValueError(f"case {ci}: m out of range [1..1e9], got {m}")

        cases.append((x, k, m))
        idx += 3

    return t, cases


def check(input_text: str, output_text: str) -> tuple[bool, str]:
    try:
        t, cases = _parse_input(input_text)
    except Exception as e:
        return (False, f"Checker error: invalid input: {e}")

    out = _normalize_newlines(output_text)

    # Strict EOF rule: allow at most one trailing newline
    trailing_nl = _count_trailing_newlines(out)
    if trailing_nl > 1:
        return (False, "Output has more than one trailing newline at EOF")
    if trailing_nl == 1:
        out = out[:-1]

    if out == "":
        return (False, f"Expected exactly {t} lines, got 0")

    lines = out.split("\n")
    if len(lines) != t:
        if len(lines) < t:
            return (False, f"Expected exactly {t} lines, got {len(lines)} (missing output for some test cases)")
        else:
            # len(lines) > t
            extra_preview = lines[t] if t < len(lines) else ""
            return (False, f"Expected exactly {t} lines, got {len(lines)} (extra output starting at line {t+1}: '{extra_preview}')")

    for i, (line, (x, k, m)) in enumerate(zip(lines, cases), start=1):
        if line == "":
            return (False, f"Case {i}: empty line; expected one integer")

        # No leading/trailing whitespace allowed
        if line != line.strip():
            return (False, f"Case {i}: leading/trailing whitespace is not allowed")

        # No internal whitespace allowed (must be exactly one token per line)
        if any(ch.isspace() for ch in line):
            return (False, f"Case {i}: whitespace inside line is not allowed; expected a single integer")

        if not _INT_RE.fullmatch(line):
            return (False, f"Case {i}: expected a non-negative integer, got '{line}'")

        try:
            ans = int(line)
        except Exception:
            return (False, f"Case {i}: failed to parse integer from '{line}'")

        # Necessary validity checks (do not verify optimality in general)
        if ans < 1:
            return (False, f"Case {i}: answer must be >= 1, got {ans}")

        # Each move length a satisfies 1 <= a <= m, so total sum in ans moves is at least ans and at most ans*m.
        # Therefore ans <= x and ans >= ceil(x/m) are necessary.
        if ans > x:
            return (False, f"Case {i}: answer cannot exceed x={x} (minimum sum in ans moves is ans), got {ans}")

        lb = (x + m - 1) // m
        if ans < lb:
            return (False, f"Case {i}: answer {ans} is too small; at least ceil(x/m)={lb} moves are necessary")

        # Trivially determined constraints:
        # If ans == 1, the single jump must be allowed and within [1..m].
        if ans == 1:
            if x > m:
                return (False, f"Case {i}: answer is 1 but x={x} > m={m}, cannot reach in one move")
            if x % k == 0:
                return (False, f"Case {i}: answer is 1 but jump length x={x} is divisible by k={k} (forbidden)")

        # If m == 1, only jump length 1 is possible (k>=2 ensures 1 is allowed).
        if m == 1 and ans != x:
            return (False, f"Case {i}: m=1 implies only jump=1 is allowed, so answer must be x={x}, got {ans}")

        # If k == 2, only odd jumps are allowed, so parity(ans) must equal parity(x).
        if k == 2 and ((ans ^ x) & 1):
            return (False, f"Case {i}: k=2 allows only odd jumps; sum parity requires ans%2 == x%2, but {ans}%2 != {x}%2")

    return (True, "OK")


if __name__ == "__main__":
    in_path = os.environ.get("INPUT_PATH")
    out_path = os.environ.get("OUTPUT_PATH")
    if not in_path or not out_path:
        raise SystemExit(0)
    with open(in_path, "r", encoding="utf-8") as f:
        input_text_ = f.read()
    with open(out_path, "r", encoding="utf-8") as f:
        output_text_ = f.read()
    ok_, _reason_ = check(input_text_, output_text_)
    print("True" if ok_ else "False")
