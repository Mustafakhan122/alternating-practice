from . import cf


@cf("279B", "Books", "Sliding window",
    ([3, 1, 2, 1], 5, 3), ([4], 3, 0), ([5], 5, 1))
def books(times, budget):
    left = total = best = 0
    for i, t in enumerate(times):
        total += t
        while total > budget:
            total -= times[left]
            left += 1
        best = max(best, i - left + 1)
    return best


@cf("474B", "Worms", "Prefix sums and lower bounds",
    ([2, 7, 3, 4, 9], [1, 25, 11], [1, 5, 3]), ([3], [3], [1]))
def piles(counts, queries):
    from itertools import accumulate
    from bisect import bisect_left
    ends = list(accumulate(counts))
    return [bisect_left(ends, x) + 1 for x in queries]


@cf("363B", "Fence", "Minimum fixed window",
    ([1, 2, 6, 1, 1, 7, 1], 3, 3), ([1], 1, 1), ([4, 1, 2], 2, 2))
def start(heights, k):
    from itertools import accumulate
    sums = list(accumulate(heights, initial=0))
    return 1 + min(range(len(heights)-k+1), key=lambda i: sums[i+k] - sums[i])


@cf("706B", "Interesting drink", "Upper bounds",
    ([3, 10, 8, 6, 11], [1, 10, 11], [0, 4, 5]), ([2, 2], [2], [2]))
def shops(prices, budgets):
    from bisect import bisect_right
    prices.sort()
    return [bisect_right(prices, x) for x in budgets]


@cf("230A", "Dragons", "Greedy ordering",
    (2, [(1, 99), (100, 0)], "YES"), (5, [(5, 100)], "NO"))
def dragons(strength, enemies):
    for enemy, bonus in sorted(enemies):
        if strength <= enemy:
            return "NO"
        strength += bonus
    return "YES"


@cf("160A", "Twins", "Largest first", ([3, 3], 2), ([9, 1, 2], 1), ([4], 1))
def coins(values):
    total, taken = sum(values), 0
    for i, value in enumerate(sorted(values, reverse=True), 1):
        taken += value
        if taken * 2 > total:
            return i


@cf("158B", "Taxi", "Capacity packing",
    ([1, 2, 4, 3, 3], 4), ([1, 1, 1, 1], 1), ([2, 2, 2, 1, 1], 2))
def taxis(groups):
    from collections import Counter
    c = Counter(groups)
    ones = max(0, c[1] - c[3] - 2 * (c[2] % 2))
    return c[4] + c[3] + (c[2] + 1) // 2 + (ones + 3) // 4


@cf("489B", "BerSU Ball", "Sorted matching",
    ([1, 4, 6, 2], [5, 1, 5, 7, 9], 3), ([1], [3], 0), ([1, 1], [1], 1))
def couples(a, b):
    b.sort()
    j = result = 0
    for x in sorted(a):
        while j < len(b) and b[j] < x - 1:
            j += 1
        if j < len(b) and b[j] <= x + 1:
            j += 1
            result += 1
    return result


@cf("337A", "Puzzles", "Sorted windows",
    (4, [10, 12, 10, 7, 5, 22], 5), (2, [3, 3], 0))
def puzzles(n, sizes):
    sizes.sort()
    return min(b - a for a, b in zip(sizes, sizes[n-1:]))


@cf("450A", "Jzzhu and Children", "Last maximum round",
    ([1, 3, 1, 4, 2], 2, 4), ([2, 2], 1, 2))
def last_child(needs, m):
    return max(((x - 1) // m, i) for i, x in enumerate(needs, 1))[1]


@cf("492B", "Vanya and Lanterns", "Largest uncovered gap",
    (15, [15, 5, 3, 7, 9, 14, 0], 2.5), (10, [3], 7.0))
def radius(length, lamps):
    lamps.sort()
    gap = max((b - a for a, b in zip(lamps, lamps[1:])), default=0)
    return float(max(lamps[0], length - lamps[-1], gap / 2))


@cf("514A", "Chewbacca and Number", "Digit minimization",
    (4545, 4444), (99, 90), (1, 1))
def invert(n):
    result = 0
    for i, d in enumerate(map(int, str(n))):
        result = result * 10 + (9 if not i and d == 9 else min(d, 9-d))
    return result


@cf("1352C", "K-th Not Divisible by n", "Block arithmetic",
    (3, 7, 10), (2, 1, 1), (2, 5, 9))
def kth(n, k):
    return k + (k - 1) // (n - 1)


@cf("1352A", "Sum of Round Numbers", "Return nonzero place values",
    (5009, [9, 5000]), (1, [1]), (10000, [10000]))
def parts(n):
    return [int(d) * 10**i for i, d in enumerate(str(n)[::-1]) if d != "0"]


@cf("160B", "Unlucky Ticket", "Sorted strict matching",
    ("123678", "YES"), ("1212", "NO"), ("91", "YES"))
def ticket(s):
    m = len(s) // 2
    a, b = sorted(s[:m]), sorted(s[m:])
    return "YES" if all(x < y for x, y in zip(a, b)) or all(x > y for x, y in zip(a, b)) else "NO"


@cf("520B", "Two Buttons", "Reverse greedy search",
    (4, 6, 2), (10, 1, 9), (1, 8, 3))
def buttons(start, target):
    count = 0
    while target > start:
        target = target + 1 if target % 2 else target // 2
        count += 1
    return count + start - target


@cf("550A", "Two Substrings", "Try both orders",
    ("ABBA", "YES"), ("ABA", "NO"), ("BAAB", "YES"))
def substrings(s):
    def ordered(a, b):
        i = s.find(a)
        return i >= 0 and s.find(b, i + 2) >= 0
    return "YES" if ordered("AB", "BA") or ordered("BA", "AB") else "NO"


@cf("451B", "Sort the Array", "Reverse the mismatch interval",
    ([1, 3, 2, 4], (2, 3)), ([1, 2], (1, 1)), ([3, 1, 2], None))
def segment(a):
    target = sorted(a)
    diff = [i for i, x in enumerate(a) if x != target[i]]
    if not diff:
        return 1, 1
    lo, hi = diff[0], diff[-1] + 1
    return (lo + 1, hi) if a[lo:hi][::-1] == target[lo:hi] else None


@cf("466A", "Cheap Travel", "Compare full and partial passes",
    (6, 2, 1, 2, 6), (5, 3, 2, 3, 6), (1, 4, 2, 9, 2))
def fare(n, m, single, bundle):
    q, r = divmod(n, m)
    return min(n * single, q * bundle + min(bundle, r * single))


@cf("479C", "Exams", "Earliest feasible dates",
    ([(5, 2), (3, 1), (6, 1)], 6), ([(3, 2)], 2))
def last_exam(exams):
    day = 0
    for official, early in sorted(exams):
        day = early if day <= early else official
    return day


@cf("455A", "Boredom", "Weighted independent set",
    ([1, 2, 3], 4), ([2, 2, 3, 3, 3, 4], 9), ([10], 10))
def points(nums):
    from collections import Counter
    counts = Counter(nums)
    a = b = 0
    for x in range(1, max(nums) + 1):
        a, b = b, max(b, a + counts[x] * x)
    return b


@cf("466C", "Number of Ways", "Two prefix targets",
    ([1, 2, 3, 0, 3], 2), ([0, 0, 0, 0], 3), ([1, -1], 0))
def splits(a):
    part, rem = divmod(sum(a), 3)
    if rem:
        return 0
    first = result = prefix = 0
    for x in a[:-1]:
        prefix += x
        if prefix == 2 * part:
            result += first
        first += prefix == part
    return result


@cf("433B", "Kuriyama Mirai's Stones", "Two prefix arrays",
    ([6, 2, 4], [(1, 1, 2), (2, 1, 2)], [8, 6]), ([5], [(2, 1, 1)], [5]))
def sums(values, queries):
    from itertools import accumulate
    prefix = [list(accumulate(a, initial=0)) for a in (values, sorted(values))]
    return [prefix[t-1][r] - prefix[t-1][l-1] for t, l, r in queries]


@cf("276C", "Little Girl and Maximum Sum", "Rearrangement inequality",
    ([5, 3, 2], [(1, 2), (2, 3)], 15), ([7], [(1, 1)], 7))
def max_sum(a, ranges):
    from itertools import accumulate
    delta = [0] * (len(a) + 1)
    for l, r in ranges:
        delta[l-1] += 1
        delta[r] -= 1
    counts = sorted(accumulate(delta[:-1]))
    return sum(x * times for x, times in zip(sorted(a), counts))


@cf("313B", "Ilya and Queries", "Prefix counts of equal neighbors",
    ("abbc", [(1, 4), (1, 2)], [1, 0]), ("aaa", [(1, 3)], [2]))
def neighbors(s, queries):
    from itertools import accumulate
    count = list(accumulate((a == b for a, b in zip(s, s[1:])), initial=0))
    return [count[r-1] - count[l-1] for l, r in queries]


@cf("1520D", "Same Differences", "Group by value minus index",
    ([3, 5, 1, 4, 6, 6], 1), ([1, 2, 3], 3), ([2], 0))
def same(a):
    from collections import Counter
    counts = Counter(x-i for i, x in enumerate(a))
    return sum(n * (n-1) // 2 for n in counts.values())


@cf("1538C", "Number of Pairs", "Bounds on the second element",
    ([1, 2, 3, 4], 4, 5, 3), ([2, 2, 2], 4, 4, 3), ([1, 1], 3, 4, 0))
def pair_count(a, low, high):
    from bisect import bisect_left, bisect_right
    a.sort()
    return sum(bisect_right(a, high-x, i+1) - bisect_left(a, low-x, i+1)
               for i, x in enumerate(a))


@cf("1538B", "Friends and Candies", "Count donors",
    ([1, 2, 3], 1), ([1, 2], -1), ([4, 4], 0))
def donors(candies):
    avg, remainder = divmod(sum(candies), len(candies))
    return -1 if remainder else sum(x > avg for x in candies)


@cf("1472C", "Long Jumps", "Reverse dynamic programming",
    ([1, 2, 3, 4], 7), ([2], 2), ([1, 1, 1], 3))
def long_jumps(a):
    dp = a.copy()
    for i in range(len(a)-1, -1, -1):
        if i + a[i] < len(a):
            dp[i] += dp[i + a[i]]
    return max(dp)


@cf("1364A", "XXXXX", "Trim the nearest nonmultiple",
    ([1, 2, 3], 3, 2), ([2, 4], 2, -1), ([1, 1], 3, 2))
def longest(a, x):
    if sum(a) % x:
        return len(a)
    return max((max(i, len(a)-1-i) for i, v in enumerate(a) if v % x), default=-1)


@cf("1352D", "Alice, Bob and Candies", "Two-ended simulation",
    ([1, 2, 3, 4, 5], (3, 10, 5)), ([7], (1, 7, 0)))
def eat(candies):
    from collections import deque
    q = deque(candies)
    previous = turns = 0
    totals = [0, 0]
    while q:
        amount = 0
        while q and amount <= previous:
            amount += q.pop() if turns % 2 else q.popleft()
        totals[turns % 2] += amount
        previous = amount
        turns += 1
    return turns, *totals


@cf("1352E", "Special Elements", "Bounded subarray sums",
    ([1, 2, 3, 1, 4], 2), ([1, 1, 1], 0), ([1, 1, 2, 2], 2))
def special(a):
    found = set()
    for i, total in enumerate(a):
        for j in range(i + 1, len(a)):
            total += a[j]
            if total > len(a):
                break
            found.add(total)
    return sum(x in found for x in a)


@cf("1374C", "Move Brackets", "Minimum prefix balance",
    ("))((", 2), ("()()", 0), (")(", 1))
def moves(s):
    from itertools import accumulate
    return -min(accumulate((1 if c == "(" else -1 for c in s), initial=0))


@cf("1374D", "Zero Remainder Array", "Group equal delays",
    ([1, 2, 3, 4, 5], 2, 6), ([3, 6], 3, 0), ([4], 5, 2))
def finish(a, k):
    from collections import Counter
    delays = Counter(-x % k for x in a if x % k)
    return max((d + (n-1)*k + 1 for d, n in delays.items()), default=0)


@cf("1399C", "Boats Competition", "Pair frequencies by weight sum",
    ([1, 2, 3, 4], 2), ([1], 0), ([1, 1, 1, 1], 2))
def boats(weights):
    from collections import Counter
    c = Counter(weights)
    return max(sum(min(c[w], c[s-w]) for w in c) // 2 for s in range(2, 2*max(weights)+1))


@cf("1399D", "Binary String To Subsequences", "Return count and alternating group IDs",
    ("0011", (2, [1, 2, 2, 1])), ("101", (1, [1, 1, 1])))
def alternating(s):
    ends = [[], []]
    groups, total = [], 0
    for x in map(int, s):
        if ends[1-x]:
            group = ends[1-x].pop()
        else:
            total += 1
            group = total
        groups.append(group)
        ends[x].append(group)
    return total, groups


@cf("1512C", "A-B Palindrome", "Fill mirrored pairs",
    (3, 2, "0???0", "01010"), (2, 2, "01??", "0110"), (1, 1, "??", "-1"))
def complete(a, b, s):
    chars = list(s)
    for i in range(len(s)):
        if chars[i] == "?":
            chars[i] = chars[~i]
        elif chars[~i] not in (chars[i], "?"):
            return "-1"
    left = [a - chars.count("0"), b - chars.count("1")]
    for i in range((len(s)+1)//2):
        if chars[i] == "?":
            size = 1 if 2*i + 1 == len(s) else 2
            bit = int(left[0] < size)
            chars[i] = chars[~i] = str(bit)
            left[bit] -= size
    return "".join(chars) if left == [0, 0] else "-1"


@cf("1512D", "Corrupted Array", "Test the two largest sum candidates",
    ([1, 2, 3, 8, 6], [1, 2, 3]), ([1, 1, 1, 1], None), ([2, 2, 1], [2]))
def restore(nums):
    nums.sort()
    if sum(nums[:-2]) == nums[-2]:
        return nums[:-2]
    other = sum(nums[:-1]) - nums[-1]
    tail = nums[:-1]
    if other in tail:
        tail.remove(other)
        return tail
    return None


@cf("1512E", "Permutation by Sum", "Greedy segment construction",
    (5, 2, 3, 7, [1, 2, 5, 3, 4]), (3, 1, 2, 2, None), (1, 1, 1, 1, [1]))
def construct(n, left, right, target):
    size = right - left + 1
    chosen = list(range(1, size+1))
    extra = target - sum(chosen)
    if not 0 <= extra <= size * (n-size):
        return None
    for i in range(size-1, -1, -1):
        delta = min(extra, n-size)
        chosen[i] += delta
        extra -= delta
    others = sorted(set(range(1, n+1)) - set(chosen))
    return others[:left-1] + chosen + others[left-1:]


@cf("1520C", "Not Adjacent Matrix", "Odd values followed by evens",
    (3, [[1, 3, 5], [7, 9, 2], [4, 6, 8]]), (2, None), (1, [[1]]))
def matrix(n):
    if n == 2:
        return None
    order = list(range(1, n*n+1, 2)) + list(range(2, n*n+1, 2))
    return [order[i:i+n] for i in range(0, n*n, n)]


@cf("1520E", "Arranging The Sheep", "Median of adjusted positions",
    ("*..*.*", 3), ("...", 0), ("***", 0))
def sheep(s):
    positions = []
    for i, c in enumerate(s):
        if c == "*":
            positions.append(i - len(positions))
    if not positions:
        return 0
    median = positions[len(positions)//2]
    return sum(abs(x - median) for x in positions)


@cf("1551C", "Interesting Story", "Sort by dominance",
    (["a", "abc", "aa", "b"], 4), (["ab", "cd"], 0), (["eee"], 1))
def story(words):
    best = 0
    for c in "abcde":
        scores = sorted((2*w.count(c) - len(w) for w in words), reverse=True)
        balance = 0
        for i, x in enumerate(scores, 1):
            balance += x
            if balance <= 0:
                break
            best = max(best, i)
    return best


@cf("1609B", "William the Oblivious", "Update nearby triples",
    ("abcabc", [(3, "a"), (3, "c")], [1, 2]), ("a", [(1, "b")], [0]))
def occurrences(s, queries):
    chars, total = list(s), s.count("abc")
    result = []
    for pos, c in queries:
        i = pos - 1
        start = max(i - 2, 0)
        total -= "".join(chars[start:i+3]).count("abc")
        chars[i] = c
        total += "".join(chars[start:i+3]).count("abc")
        result.append(total)
    return result


@cf("1613C", "Poisoned Dagger", "Search on duration",
    ([1, 3, 7], 8, 3), ([10], 100, 100), ([1, 2], 1, 1))
def poison(attacks, health):
    gaps = [y-x for x, y in zip(attacks, attacks[1:])]
    lo, hi = 1, health
    while lo < hi:
        mid = (lo + hi) // 2
        if mid + sum(min(g, mid) for g in gaps) >= health:
            hi = mid
        else:
            lo = mid + 1
    return lo


@cf("1624C", "Division by Two and Permutation", "Largest unused ancestor",
    ([1, 4, 3], "YES"), ([1, 1], "NO"), ([16], "YES"))
def permutation(a):
    used = set()
    for x in sorted(a, reverse=True):
        while x > len(a) or x in used:
            x //= 2
        if not x:
            return "NO"
        used.add(x)
    return "YES"


@cf("1676E", "Eating Queries", "Descending prefix sums",
    ([1, 2, 4], [4, 5, 8], [1, 2, -1]), ([2], [1], [1]))
def portions(a, queries):
    from itertools import accumulate
    from bisect import bisect_left
    sums = list(accumulate(sorted(a, reverse=True)))
    return [bisect_left(sums, x) + 1 if x <= sums[-1] else -1 for x in queries]


@cf("1676F", "Longest Strike", "Consecutive frequency-qualified values",
    ([1, 1, 2, 2, 4], 2, (1, 2)), ([1, 2], 2, None), ([3], 1, (3, 3)))
def strike(nums, k):
    from collections import Counter
    last = best = None
    for x, count in sorted(Counter(nums).items()):
        if count < k:
            continue
        if last is None or last + 1 != x:
            start = x
        last = x
        if best is None or x - start > best[1] - best[0]:
            best = start, x
    return best


@cf("1690D", "Black and White Stripe", "Fixed window",
    ("WBWBB", 3, 1), ("WW", 1, 1), ("BBB", 2, 0))
def repaint(s, k):
    white = best = s[:k].count("W")
    for i in range(k, len(s)):
        white += (s[i] == "W") - (s[i-k] == "W")
        best = min(best, white)
    return best


@cf("1690E", "Price Maximization", "Pair large and small remainders",
    ([1, 2, 3, 4], 3, 3), ([1, 1], 4, 0), ([5, 5], 2, 5))
def price(nums, k):
    remainders = sorted(x % k for x in nums)
    total = sum(x // k for x in nums)
    i, j = 0, len(nums)-1
    while i < j:
        if remainders[i] + remainders[j] >= k:
            total += 1
            j -= 1
        i += 1
    return total


@cf("1703E", "Mirror Grid", "Rotation orbits",
    (["10", "00"], 1), (["1"], 0), (["10", "01"], 2))
def mirrors(grid):
    n, cost = len(grid), 0
    for i in range(n//2):
        for j in range((n+1)//2):
            x, y, ones = i, j, 0
            for _ in range(4):
                ones += int(grid[x][y])
                x, y = y, n-1-x
            cost += min(ones, 4-ones)
    return cost


@cf("1703F", "Yet Another Problem About Pairs Satisfying an Inequality", "Binary search on indices",
    ([0, 0, 2, 3], 3), ([1, 2, 3], 0), ([0], 0))
def index_pairs(a):
    from bisect import bisect_left
    earlier = []
    answer = 0
    for j, x in enumerate(a, 1):
        if x < j:
            answer += bisect_left(earlier, x)
            earlier.append(j)
    return answer


@cf("1703G", "Good Key, Bad Key", "Split paid and halving keys",
    ([8, 4, 2], 3, 7), ([1], 4, 0), ([10], 0, 10))
def keys(values, k):
    score = best = 0
    for i, x in enumerate(values):
        free = sum(v >> shift for shift, v in enumerate(values[i:i+30], 1))
        best = max(best, score + free)
        score += x - k
    return max(best, score)


@cf("1742E", "Scuza", "Prefix maximum and cumulative height",
    ([2, 1, 4], [1, 2, 5], [0, 3, 7]), ([2], [2], [2]))
def climb(steps, queries):
    from bisect import bisect_right
    from itertools import accumulate
    high = list(accumulate(steps, max))
    sums = list(accumulate(steps, initial=0))
    return [sums[bisect_right(high, x)] for x in queries]


@cf("1791F", "Range Update Point Query", "Fenwick difference tree and digit sums",
    ([99, 5], [(1, 1, 2), (2, 1), (1, 1, 1), (2, 1)], [18, 9]),
    ([123], [(2, 1)], [123]))
def updates(nums, operations):
    tree = [0] * (len(nums)+1)
    def add(i, delta):
        while i < len(tree):
            tree[i] += delta
            i += i & -i
    result = []
    for op in operations:
        if op[0] == 1:
            add(op[1], 1)
            add(op[2]+1, -1)
        else:
            i, count = op[1], 0
            x = nums[i-1]
            while i:
                count += tree[i]
                i -= i & -i
            while count and x > 9:
                x = sum(map(int, str(x)))
                count -= 1
            result.append(x)
    return result


@cf("580C", "Kefa and Park", "Iterative tree DFS",
    ([1, 1, 0, 0], 1, [(1, 2), (1, 3), (3, 4)], 1), ([1, 1], 1, [(1, 2)], 0))
def restaurants(cats, limit, edges):
    adj = [[] for _ in range(len(cats)+1)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    stack, count = [(1, 0, 0)], 0
    while stack:
        v, parent, run = stack.pop()
        run = run + 1 if cats[v-1] else 0
        if run <= limit:
            count += v != 1 and len(adj[v]) == 1
            stack.extend((w, v, run) for w in adj[v] if w != parent)
    return count


@cf("189A", "Cut Ribbon", "Maximum unbounded pieces",
    (5, 5, 3, 2, 2), (7, 5, 5, 2, 2), (9, 3, 3, 3, 3))
def cut(n, a, b, c):
    dp = [0] + [-n] * n
    for length in (a, b, c):
        for i in range(length, n+1):
            dp[i] = max(dp[i], 1 + dp[i-length])
    return dp[n]


@cf("474D", "Flowers", "Prefix sums over composition counts",
    (2, [(1, 3), (2, 3), (4, 4)], [6, 5, 5]), (1, [(1, 2)], [6]))
def flowers(k, queries):
    from itertools import accumulate
    mod = 1_000_000_007
    dp = [1]
    for i in range(1, max(r for l, r in queries)+1):
        dp.append((dp[-1] + (dp[i-k] if i >= k else 0)) % mod)
    sums = list(accumulate(dp))
    return [(sums[r] - sums[l-1]) % mod for l, r in queries]


@cf("295A", "Greg and Array", "Nested difference arrays",
    ([1, 2, 3], [(1, 2, 1), (2, 3, 2)], [(1, 2), (1, 1)], [3, 6, 5]),
    ([5], [(1, 1, 2)], [(1, 1)], [7]))
def apply(nums, operations, ranges):
    from itertools import accumulate
    counts = [0] * (len(operations)+1)
    for l, r in ranges:
        counts[l-1] += 1
        counts[r] -= 1
    delta = [0] * (len(nums)+1)
    for (l, r, d), count in zip(operations, accumulate(counts)):
        delta[l-1] += count*d
        delta[r] -= count*d
    return [x+d for x, d in zip(nums, accumulate(delta))]


@cf("20C", "Dijkstra?", "Return shortest undirected path",
    (3, [(1, 2, 1), (2, 3, 2), (1, 3, 9)], [1, 2, 3]), (3, [(1, 2, 1)], -1))
def shortest(n, edges):
    from heapq import heappop, heappush
    adj = [[] for _ in range(n+1)]
    for a, b, w in edges:
        adj[a].append((b, w))
        adj[b].append((a, w))
    dist, parent, heap = {1: 0}, {}, [(0, 1)]
    while heap:
        cost, v = heappop(heap)
        if v == n:
            path = [v]
            while path[-1] != 1:
                path.append(parent[path[-1]])
            return path[::-1]
        if cost == dist[v]:
            for w, d in adj[v]:
                if cost+d < dist.get(w, float("inf")):
                    dist[w], parent[w] = cost+d, v
                    heappush(heap, (cost+d, w))
    return -1


@cf("545C", "Woodcutters", "Greedy occupied boundary",
    ([(1, 2), (2, 1), (5, 10), (10, 9), (19, 1)], 3), ([(3, 1)], 1))
def fell(trees):
    end, count = float("-inf"), 0
    for i, (x, height) in enumerate(trees):
        if x-height > end:
            end, count = x, count+1
        elif i+1 == len(trees) or x+height < trees[i+1][0]:
            end, count = x+height, count+1
        else:
            end = x
    return count
