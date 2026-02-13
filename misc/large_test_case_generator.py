
def build_input(cases):
    lines = [str(len(cases))]
    lines += [f"{x} {k} {m}" for (x, k, m) in cases]
    return "\n".join(lines)

inputs = []

# Input 1: Maximum x with minimum m (only jump length 1 allowed) -> huge answer, catches simulation/TLE
inputs.append(build_input([
    (10**18, 2, 1),
]))

# Input 2: m divisible by k, and m=k (largest jump forbidden) with maximum x -> tests "max jump is forbidden"
inputs.append(build_input([
    (10**18, 10**9, 10**9),
]))

# Input 3: m < k (no forbidden jumps at all) with very large x -> should behave like classic ceil(x/m)
inputs.append(build_input([
    (10**18 - 1, 10**9, 999_999_937),
]))

# Input 4: k=2 (only odd jumps), m even (so m forbidden) with maximum x -> parity + max-forbidden combo
inputs.append(build_input([
    (10**18, 2, 10**9),
]))

# Input 5: small k (many forbidden), large m and x -> stresses modular/adjustment logic at scale
inputs.append(build_input([
    (10**18 - 2, 3, 10**9),
]))

# Input 6: boundary m=k with large prime-ish k near 1e9 (so jump k forbidden, maxAllowed=k-1)
inputs.append(build_input([
    (10**18 - 12_345, 999_999_937, 999_999_937),
]))

# Input 7: Greedy trap: naive "take m repeatedly" leaves forbidden remainder (k), needs redistribution
# Here k=3, m=1e9; choose x = (q-1)*m + 3 so remainder is 3 (forbidden)
q = 10**18 // 10**9  # 1_000_000_000
inputs.append(build_input([
    ((q - 1) * 10**9 + 3, 3, 10**9),
]))

# Input 8: Misread-rule trap: x is multiple of k and x<=m, but single jump of length x is forbidden
inputs.append(build_input([
    (10**9, 10**9, 10**9),
]))

# Input 9: Multi-case mix (large x), includes duplicates to catch unintended state reuse
inputs.append(build_input([
    (10**18 - 7, 2, 10**9),
    (10**18 - 7, 2, 10**9),  # duplicate
    (10**18 - 123, 3, 10**9),
    (10**18 - 999_999, 10**9, 10**9),
    (10**18 - 42, 10**9, 999_999_937),
    (10**18 - 1, 999_999_937, 999_999_937),
    (10**18 - 555_555_555, 999_999_937, 999_999_938),  # m=k+1 (k forbidden, but m allowed)
    (10**18 - 314_159_265, 999_999_937, 999_999_936),  # m=k-1 (no forbidden since m<k)
    (10**18 - 271_828_182, 4, 10**9),                  # k=4 forbids multiples of 4
    (10**18 - 1_000_000_000, 5, 10**9),                # k=5, m divisible by 5 => m forbidden
    (10**18 - 9_999_999, 7, 999_999_999),              # k=7, large m not divisible by k
    (10**18 - 888_888_888, 999_999_937, 10**9),        # k close to m, only one forbidden multiple in range
    (10**18 - 777_777_777, 2, 999_999_999),            # k=2, m odd (max allowed = m)
    (10**18 - 666_666_666, 3, 999_999_999),            # k=3, 999,999,999 divisible by 3
    (10**18 - 555_555_555, 999_999_983, 999_999_982),  # m<k, dense allowed
    (10**18 - 444_444_444, 999_999_983, 999_999_983),  # m=k, largest forbidden
    (10**18 - 333_333_333, 6, 10**9),                  # composite k
    (10**18 - 222_222_222, 8, 10**9),                  # composite k
    (10**18 - 111_111_111, 9, 10**9),                  # composite k
    (10**18 - 101_010_101, 10**9, 2),                  # tiny m, huge k
]))

# Input 10: Stress t=1000, large x values and alternating regimes to break heavy per-test logic
cases_1000 = []
for i in range(1000):
    x = 10**18 - i * 1_000_003  # stays huge and positive
    if i % 4 == 0:
        k, m = 2, 10**9                 # parity-heavy, m forbidden
    elif i % 4 == 1:
        k, m = 3, 10**9                 # many forbidden, m allowed
    elif i % 4 == 2:
        k, m = 10**9, 10**9             # m divisible by k => m forbidden
    else:
        k, m = 10**9, 999_999_937       # m < k => no forbidden
    cases_1000.append((x, k, m))
inputs.append(build_input(cases_1000))

print("Test Cases: ")
for idx, inp in enumerate(inputs, 1):
    print(f"Input {idx}:")
    print(inp)
    if idx != len(inputs):
        print()
