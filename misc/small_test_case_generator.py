
# Generates 15 small, diverse inputs for the problem "Minimum Forbidden Jumps"
# Output format (exact):
# Test Cases:
# Input 1:
# <input of test case 1>
#
# Input 2:
# <input of test case 2>
#
# ...
# Input 15:
# <input of test case 15>

def make_input(cases):
    s = [str(len(cases))]
    s += [f"{x} {k} {m}" for (x, k, m) in cases]
    return "\n".join(s) + "\n"

tests = []

# 1) Minimum boundary: x=1, m=1 (only jump 1 available)
tests.append(make_input([(1, 2, 1)]))

# 2) No forbidden lengths: m < k
tests.append(make_input([(7, 100, 5)]))

# 3) Boundary: m = k-1 (still no forbidden)
tests.append(make_input([(11, 6, 5)]))

# 4) Boundary: m = k, and x equals forbidden jump length (x=k)
tests.append(make_input([(5, 5, 5)]))

# 5) m divisible by k, and x=m (largest jump is forbidden)
tests.append(make_input([(6, 3, 6)]))

# 6) m divisible by k (largest jump forbidden), nontrivial x
tests.append(make_input([(17, 4, 8)]))

# 7) Interior forbidden values exist (k small-ish), m not divisible by k
tests.append(make_input([(10, 3, 7)]))

# 8) k=2 (only odd jumps), m odd, x odd (parity-sensitive)
tests.append(make_input([(9, 2, 5)]))

# 9) k=2, m even (max jump forbidden), x even (parity-sensitive + max forbidden)
tests.append(make_input([(8, 2, 4)]))

# 10) x divisible by k but reachable (catches misread "cannot land on multiples of k")
tests.append(make_input([(12, 4, 7)]))

# 11) Greedy pitfall: max jump allowed but leaves forbidden remainder
#     k=3, m=8, x=14: greedy 8 + 6 (forbidden) -> wrong if not adjusted; but 7+7 works.
tests.append(make_input([(14, 3, 8)]))

# 12) Another "x <= m but x forbidden" case: k=2, m=2, x=2 (jump 2 forbidden)
tests.append(make_input([(2, 2, 2)]))

# 13) Multi-test input (t>1) + duplicates + mixed regimes
tests.append(make_input([
    (14, 3, 8),   # greedy pitfall
    (14, 3, 8),   # duplicate
    (5, 5, 5),    # x forbidden within range
    (12, 4, 7),   # x divisible by k but reachable
    (9, 2, 5),    # k=2 parity
    (1, 2, 1),    # minimum boundary
]))

# 14) k close to m: almost all lengths allowed except exactly k; x = k forbidden as a jump
tests.append(make_input([(7, 7, 8)]))

# 15) Stress-ish (still small): many moves needed due to k=2 (only odd jumps), moderate x
tests.append(make_input([(60, 2, 3)]))

print("Test Cases:")
for i, inp in enumerate(tests, 1):
    print(f"Input {i}:")
    print(inp)
