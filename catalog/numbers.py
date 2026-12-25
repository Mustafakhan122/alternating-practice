from . import lc


@lc("powx-n", "Exponentiation by squaring", (2.0, -2, 0.25), (5.0, 0, 1.0), (-2.0, 3, -8.0))
def power(x, n):
    if n < 0:
        x, n = 1 / x, -n
    result = 1.0
    while n:
        if n & 1:
            result *= x
        x *= x
        n >>= 1
    return result


@lc("reverse-integer", "Signed bounds", (123, 321), (-120, -21), (1534236469, 0))
def reverse(x):
    result = int(str(abs(x))[::-1]) * (-1 if x < 0 else 1)
    return result if -2**31 <= result < 2**31 else 0


@lc("divide-two-integers", "Binary long division",
    (10, 3, 3), (-7, 2, -3), (-2147483648, -1, 2147483647))
def divide(a, b):
    x, y = abs(a), abs(b)
    quotient = 0
    for i in range(31, -1, -1):
        if y << i <= x:
            x -= y << i
            quotient |= 1 << i
    return -quotient if (a < 0) != (b < 0) else min(quotient, 2**31 - 1)


@lc("fraction-to-recurring-decimal", "First position of a remainder",
    (1, 6, "0.1(6)"), (-4, 2, "-2"), (0, -2, "0"), (1, 7, "0.(142857)"))
def decimal(a, b):
    sign = "-" if a * b < 0 else ""
    b = abs(b)
    whole, r = divmod(abs(a), b)
    prefix = sign + str(whole)
    if not r:
        return prefix
    digits, seen = [], {}
    while r and r not in seen:
        seen[r] = len(digits)
        digit, r = divmod(r * 10, b)
        digits.append(str(digit))
    if r:
        digits.insert(seen[r], "(")
        digits.append(")")
    return prefix + "." + "".join(digits)


@lc("factorial-trailing-zeroes", "Count factors of five", (25, 6), (0, 0), (10, 2))
def zeros(n):
    total = 0
    while n:
        n //= 5
        total += n
    return total


@lc("count-primes", "Sieve of Eratosthenes", (10, 4), (0, 0), (2, 0), (100, 25))
def prime_count(n):
    from math import isqrt
    sieve = bytearray([1]) * n
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            sieve[p*p:n:p] = bytes(len(range(p*p, n, p)))
    return sum(sieve[2:])


@lc("sum-of-square-numbers", "Integer square roots", (5, True), (3, False), (0, True))
def sum_squares(n):
    from math import isqrt
    return any(isqrt(n - a*a)**2 == n - a*a for a in range(isqrt(n) + 1))


@lc("bitwise-and-of-numbers-range", "Clear varying low bits", (5, 7, 4), (0, 0, 0), (1, 8, 0))
def range_and(left, right):
    while left < right:
        right &= right - 1
    return right


@lc("single-number-ii", "Bit counts modulo three",
    ([2, 2, 3, 2], 3), ([-5], -5), ([0, 0, 0, -2], -2))
def unique(nums):
    once = twice = 0
    for x in nums:
        once = (once ^ x) & ~twice
        twice = (twice ^ x) & ~once
    return once


@lc("single-number-iii", "Partition by a differing bit",
    ([1, 2, 1, 3, 2, 5], [3, 5]), ([-1, 0], [-1, 0]))
def two_unique(nums):
    from functools import reduce
    from operator import xor
    both = reduce(xor, nums)
    bit = both & -both
    a = reduce(xor, (x for x in nums if x & bit))
    return sorted([a, a ^ both])


@lc("sum-of-two-integers", "Carry propagation", (1, 2, 3), (-4, 3, -1), (-8, -2, -10))
def add(a, b):
    mask = 0xffffffff
    while b:
        a, b = (a ^ b) & mask, ((a & b) << 1) & mask
    return a if a <= 0x7fffffff else ~(a ^ mask)


@lc("gray-code", "Reflected binary code", (2, [0, 1, 3, 2]), (1, [0, 1]))
def gray(n):
    return [i ^ (i >> 1) for i in range(1 << n)]


@lc("total-hamming-distance", "Count differing bits",
    ([4, 14, 2], 6), ([1], 0), ([0, 1, 1], 2))
def hamming(nums):
    total = 0
    for i in range(30):
        ones = sum((x >> i) & 1 for x in nums)
        total += ones * (len(nums) - ones)
    return total


@lc("count-number-of-maximum-bitwise-or-subsets", "Subset counts",
    ([3, 1], 2), ([2, 2, 2], 7), ([1, 2], 1))
def max_or(nums):
    from collections import Counter
    counts = Counter({0: 1})
    for x in nums:
        for bits, n in list(counts.items()):
            counts[bits | x] += n
    return counts[max(counts)]


@lc("xor-queries-of-a-subarray", "Prefix XOR",
    ([1, 3, 4, 8], [[0, 1], [1, 2], [0, 3]], [2, 7, 14]), ([7], [[0, 0]], [7]))
def xor_queries(nums, queries):
    from itertools import accumulate
    from operator import xor
    prefix = list(accumulate(nums, xor, initial=0))
    return [prefix[b + 1] ^ prefix[a] for a, b in queries]


@lc("minimum-flips-to-make-a-or-b-equal-to-c", "Bit masks",
    (2, 6, 5, 3), (1, 2, 3, 0), (1, 1, 2, 3))
def flips(a, b, c):
    return ((a | b) ^ c).bit_count() + (a & b & ~c).bit_count()


@lc("minimize-xor", "Greedy bit placement", (3, 5, 3), (1, 12, 3), (15, 1, 8))
def minimize_xor(a, b):
    while a.bit_count() > b.bit_count():
        a &= a - 1
    while a.bit_count() < b.bit_count():
        a |= a + 1
    return a


@lc("maximum-xor-for-each-query", "Complement in a fixed mask",
    ([0, 1, 1, 3], 2, [0, 3, 2, 3]), ([0], 1, [1]))
def maximum_xor(nums, bits):
    from itertools import accumulate
    from operator import xor
    mask = (1 << bits) - 1
    return [mask ^ x for x in accumulate(nums, xor)][::-1]


@lc("find-the-prefix-common-array-of-two-arrays", "Size of the prefix intersection",
    ([1, 3, 2, 4], [3, 1, 2, 4], [0, 2, 3, 4]), ([1], [1], [1]))
def prefix_common(a, b):
    seen = set()
    result = []
    for i, (x, y) in enumerate(zip(a, b), 1):
        seen.update((x, y))
        result.append(2 * i - len(seen))
    return result


@lc("find-the-winner-of-the-circular-game", "Josephus recurrence",
    (5, 2, 3), (1, 1, 1), (6, 5, 1))
def winner(n, k):
    index = 0
    for size in range(1, n + 1):
        index = (index + k) % size
    return index + 1


@lc("bulb-switcher", "Odd divisor counts", (3, 1), (0, 0), (16, 4))
def bulbs(n):
    from math import isqrt
    return isqrt(n)


@lc("water-and-jug-problem", "GCD feasibility",
    (3, 5, 4, True), (2, 6, 5, False), (1, 2, 4, False))
def can_measure(a, b, target):
    from math import gcd
    return target <= a + b and target % gcd(a, b) == 0


@lc("mirror-reflection", "Parity after scaling", (2, 1, 2), (3, 1, 1), (3, 2, 0))
def receptor(p, q):
    from math import gcd
    g = gcd(p, q)
    return 2 if p // g % 2 == 0 else q // g % 2


@lc("reordered-power-of-2", "Digit signature", (46, True), (10, False), (1, True))
def reordered(n):
    digits = sorted(str(n))
    return any(sorted(str(1 << i)) == digits for i in range(30))


@lc("next-greater-element-iii", "Next permutation",
    (12, 21), (21, -1), (12443322, 13222344), (1999999999, -1))
def next_number(n):
    a = list(str(n))
    for i in range(len(a) - 2, -1, -1):
        if a[i] < a[i + 1]:
            j = len(a) - 1
            while a[j] <= a[i]:
                j -= 1
            a[i], a[j] = a[j], a[i]
            result = int("".join(a[:i + 1] + a[:i:-1]))
            return result if result < 2**31 else -1
    return -1


@lc("maximum-swap", "Last occurrence", (2736, 7236), (9973, 9973), (98368, 98863))
def swap(n):
    digits = list(str(n))
    last = {d: i for i, d in enumerate(digits)}
    for i, x in enumerate(digits):
        for d in "9876543210":
            if d > x and last.get(d, -1) > i:
                j = last[d]
                digits[i], digits[j] = d, x
                return int("".join(digits))
    return n


@lc("nth-digit", "Decimal blocks", (3, 3), (11, 0), (190, 1))
def digit(n):
    width, start = 1, 1
    while n > 9 * start * width:
        n -= 9 * start * width
        start *= 10
        width += 1
    q, r = divmod(n - 1, width)
    return int(str(start + q)[r])


@lc("numbers-with-same-consecutive-differences", "Digit expansion",
    (3, 7, [181, 292, 707, 818, 929]), (2, 9, [90]), (2, 0, [11, 22, 33, 44, 55, 66, 77, 88, 99]))
def numbers(n, k):
    result = list(range(1, 10))
    for _ in range(n - 1):
        result = [10 * x + d for x in result for d in range(10) if abs(x % 10 - d) == k]
    return result


@lc("sequential-digits", "Substring enumeration",
    (100, 300, [123, 234]), (10, 11, []), (789, 1234, [789, 1234]))
def sequential(low, high):
    s = "123456789"
    nums = [int(s[i:i + n]) for n in range(2, 10) for i in range(10 - n)]
    return [x for x in nums if low <= x <= high]


@lc("minimum-moves-to-equal-array-elements-ii", "Median",
    ([1, 10, 2, 9], 16), ([1], 0), ([-2, 2], 4))
def moves(nums):
    median = sorted(nums)[len(nums) // 2]
    return sum(abs(x - median) for x in nums)


@lc("minimum-moves-to-equal-array-elements", "Subtract from one element",
    ([1, 2, 3], 3), ([4, 4], 0), ([-2, 2], 4))
def increments(nums):
    return sum(nums) - min(nums) * len(nums)


@lc("find-polygon-with-the-largest-perimeter", "Sorted prefix",
    ([5, 5, 5], 15), ([1, 2, 3], -1), ([3, 3, 4, 100], 10))
def perimeter(nums):
    total, best = 0, -1
    for x in sorted(nums):
        if x < total:
            best = total + x
        total += x
    return best
