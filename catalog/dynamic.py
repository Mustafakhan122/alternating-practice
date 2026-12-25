from . import lc


@lc("coin-change", "Unbounded knapsack", ([1, 2, 5], 11, 3), ([2], 3, -1), ([1], 0, 0))
def min_coins(coins, amount):
    dp = [0] + [amount + 1] * amount
    for c in coins:
        for i in range(c, amount + 1):
            dp[i] = min(dp[i], dp[i - c] + 1)
    return dp[-1] if dp[-1] <= amount else -1


@lc("coin-change-ii", "Count combinations", (5, [1, 2, 5], 4), (3, [2], 0), (0, [3], 1))
def combinations(amount, coins):
    dp = [1] + [0] * amount
    for c in coins:
        for i in range(c, amount + 1):
            dp[i] += dp[i - c]
    return dp[-1]


@lc("house-robber", "Rolling dynamic programming", ([2, 7, 9, 3, 1], 12), ([0], 0), ([2, 1, 2], 4))
def rob(nums):
    prev = best = 0
    for x in nums:
        prev, best = best, max(best, prev + x)
    return best


@lc("house-robber-ii", "Break a cycle", ([2, 3, 2], 3), ([2], 2), ([1, 2, 3, 1], 4))
def rob_circle(nums):
    def linear(values):
        a = b = 0
        for x in values:
            a, b = b, max(b, a + x)
        return b
    return max(nums[0], linear(nums[1:]), linear(nums[:-1]))


@lc("longest-increasing-subsequence", "Binary search on tails",
    ([10, 9, 2, 5, 3, 7, 101, 18], 4), ([7, 7], 1), ([1], 1))
def lis(nums):
    from bisect import bisect_left
    tails = []
    for x in nums:
        i = bisect_left(tails, x)
        tails[i:i + 1] = [x]
    return len(tails)


@lc("longest-common-subsequence", "Rolling rows", ("abcde", "ace", 3), ("a", "b", 0), ("aa", "a", 1))
def lcs(a, b):
    row = [0] * (len(b) + 1)
    for x in a:
        old, row = row, [0]
        for j, y in enumerate(b):
            row.append(old[j] + 1 if x == y else max(row[-1], old[j + 1]))
    return row[-1]


@lc("edit-distance", "Levenshtein recurrence", ("horse", "ros", 3), ("", "ab", 2), ("a", "a", 0))
def distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        old, row = row, [i]
        for j, y in enumerate(b):
            row.append(min(old[j] + (x != y), old[j + 1] + 1, row[-1] + 1))
    return row[-1]


@lc("unique-paths", "Binomial coefficient", (3, 7, 28), (1, 1, 1), (2, 5, 5))
def paths(m, n):
    from math import comb
    return comb(m + n - 2, n - 1)


@lc("unique-paths-ii", "Grid dynamic programming",
    ([[0, 0, 0], [0, 1, 0], [0, 0, 0]], 2), ([[1]], 0), ([[0]], 1))
def unblocked(grid):
    dp = [1] + [0] * (len(grid[0]) - 1)
    for row in grid:
        for j, blocked in enumerate(row):
            if blocked:
                dp[j] = 0
            elif j:
                dp[j] += dp[j - 1]
    return dp[-1]


@lc("minimum-path-sum", "Grid dynamic programming",
    ([[1, 3, 1], [1, 5, 1], [4, 2, 1]], 7), ([[0]], 0), ([[1, 2]], 3))
def cheapest(grid):
    dp = [float("inf")] * (len(grid[0]) + 1)
    dp[1] = 0
    for row in grid:
        for j, cost in enumerate(row, 1):
            dp[j] = cost + min(dp[j], dp[j - 1])
    return dp[-1]


@lc("triangle", "Bottom-up paths",
    ([[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]], 11), ([[-5]], -5))
def triangle(rows):
    costs = rows[-1]
    for row in rows[-2::-1]:
        costs = [x + min(costs[i], costs[i + 1]) for i, x in enumerate(row)]
    return costs[0]


@lc("minimum-falling-path-sum", "Neighbor transitions", ([[2, 1], [3, 4]], 4), ([[-9]], -9))
def falling(matrix):
    costs = matrix[0]
    for row in matrix[1:]:
        costs = [x + min(costs[max(0, i - 1):i + 2]) for i, x in enumerate(row)]
    return min(costs)


@lc("partition-equal-subset-sum", "Subset bitset",
    ([1, 5, 11, 5], True), ([1, 2, 5], False), ([1], False))
def partition(nums):
    target, odd = divmod(sum(nums), 2)
    bits = 1
    for x in nums:
        bits |= bits << x
    return not odd and bool(bits & (1 << target))


@lc("last-stone-weight-ii", "Subset bitset", ([2, 7, 4, 1, 8, 1], 1), ([5], 5), ([3, 3], 0))
def last_weight(stones):
    possible = 1
    for weight in stones:
        possible |= possible << weight
    total = sum(stones)
    best = possible & ((1 << (total // 2 + 1)) - 1)
    return total - 2 * (best.bit_length() - 1)


@lc("target-sum", "Count signed sums", ([1, 1, 1, 1, 1], 3, 5), ([0], 0, 2), ([1], 0, 0))
def target_sum(nums, target):
    from collections import Counter
    counts = Counter({0: 1})
    for x in nums:
        new = Counter()
        for s, ways in counts.items():
            new[s + x] += ways
            new[s - x] += ways
        counts = new
    return counts[target]


@lc("decode-ways", "One or two digits", ("226", 3), ("06", 0), ("10", 1))
def decodings(s):
    a, b = 1, int(s[0] != "0")
    for i in range(1, len(s)):
        a, b = b, b * (s[i] != "0") + a * ("10" <= s[i - 1:i + 1] <= "26")
    return b


@lc("word-break", "Reachable string prefixes",
    ("leetcode", ["leet", "code"], True), ("abc", ["ab"], False), ("aa", ["a"], True))
def word_break(s, words):
    valid = {0}
    for i in range(1, len(s) + 1):
        if any(i - len(w) in valid and s.startswith(w, i - len(w)) for w in words):
            valid.add(i)
    return len(s) in valid


@lc("perfect-squares", "Four-square theorem", (12, 3), (13, 2), (1, 1), (7, 4))
def squares(n):
    from math import isqrt
    while n % 4 == 0:
        n //= 4
    if n % 8 == 7:
        return 4
    for i in range(isqrt(n) + 1):
        x = n - i * i
        if isqrt(x) ** 2 == x:
            return 2 if i else 1
    return 3


@lc("integer-break", "Greedy factors of three", (10, 36), (2, 1), (4, 4))
def max_product(n):
    if n <= 3:
        return n - 1
    product = 1
    while n > 4:
        n -= 3
        product *= 3
    return product * n


@lc("unique-binary-search-trees", "Catalan numbers", (3, 5), (1, 1), (5, 42))
def trees(n):
    from math import comb
    return comb(2 * n, n) // (n + 1)


@lc("combination-sum-iv", "Count ordered sequences",
    ([1, 2, 3], 4, 7), ([2], 1, 0), ([1], 3, 1))
def ordered(nums, target):
    dp = [1]
    for i in range(1, target + 1):
        dp.append(sum(dp[i - x] for x in nums if x <= i))
    return dp[-1]


@lc("best-time-to-buy-and-sell-stock-ii", "Positive increments",
    ([7, 1, 5, 3, 6, 4], 7), ([4], 0), ([3, 2, 1], 0))
def trading(prices):
    return sum(max(0, b - a) for a, b in zip(prices, prices[1:]))


@lc("best-time-to-buy-and-sell-stock-with-cooldown", "Trading states",
    ([1, 2, 3, 0, 2], 3), ([1], 0), ([2, 1], 0))
def cooldown(prices):
    hold, free, sold = -prices[0], 0, 0
    for p in prices[1:]:
        hold, free, sold = max(hold, free - p), max(free, sold), hold + p
    return max(free, sold)


@lc("best-time-to-buy-and-sell-stock-with-transaction-fee", "Trading states",
    ([1, 3, 2, 8, 4, 9], 2, 8), ([1, 2], 2, 0))
def profit(prices, fee):
    hold, cash = -prices[0], 0
    for p in prices[1:]:
        hold, cash = max(hold, cash - p), max(cash, hold + p - fee)
    return cash


@lc("delete-and-earn", "Sparse house robber", ([3, 4, 2], 6), ([2, 2, 3, 3, 3, 4], 9), ([1], 1))
def earn(nums):
    from collections import Counter
    counts = Counter(nums)
    last = before = best = 0
    for x in sorted(counts):
        take = x * counts[x] + (before if last + 1 == x else best)
        before, best, last = best, max(best, take), x
    return best


@lc("arithmetic-slices", "Consecutive differences", ([1, 2, 3, 4], 3), ([1], 0), ([0, 0, 0], 1))
def slices(nums):
    total = run = 0
    for a, b, c in zip(nums, nums[1:], nums[2:]):
        run = run + 1 if a + c == 2 * b else 0
        total += run
    return total


@lc("longest-arithmetic-subsequence-of-given-difference", "Best length by endpoint",
    ([1, 2, 3, 4], 1, 4), ([4, 4], 0, 2), ([3, 1], -2, 2))
def arithmetic(nums, diff):
    best = {}
    for x in nums:
        best[x] = best.get(x - diff, 0) + 1
    return max(best.values())


@lc("wiggle-subsequence", "Last direction", ([1, 7, 4, 9, 2, 5], 6), ([1, 1], 1), ([1, 2, 3], 2))
def wiggle(nums):
    up = down = 1
    for a, b in zip(nums, nums[1:]):
        if b > a:
            up = down + 1
        elif b < a:
            down = up + 1
    return max(up, down)


@lc("domino-and-tromino-tiling", "Tiling recurrence", (3, 5), (1, 1), (5, 24))
def tilings(n):
    a, b, c = 1, 1, 2
    for _ in range(3, n + 1):
        a, b, c = b, c, (2 * c + a) % 1_000_000_007
    return 1 if n == 1 else c


@lc("knight-dialer", "Walk counts", (1, 10), (2, 20), (3, 46))
def dial(n):
    moves = [(4, 6), (6, 8), (7, 9), (4, 8), (0, 3, 9), (), (0, 1, 7), (2, 6), (1, 3), (2, 4)]
    counts = [1] * 10
    for _ in range(n - 1):
        counts = [sum(counts[i] for i in adjacent) % 1_000_000_007 for adjacent in moves]
    return sum(counts) % 1_000_000_007


@lc("count-ways-to-build-good-strings", "Length recurrence",
    (3, 3, 1, 1, 8), (2, 3, 1, 2, 5), (1, 1, 1, 1, 2))
def good_strings(low, high, zero, one):
    dp = [1]
    for i in range(1, high + 1):
        dp.append(sum(dp[i - k] for k in (zero, one) if i >= k) % 1_000_000_007)
    return sum(dp[low:]) % 1_000_000_007


@lc("count-sorted-vowel-strings", "Stars and bars", (1, 5), (2, 15), (3, 35))
def vowels(n):
    from math import comb
    return comb(n + 4, 4)
