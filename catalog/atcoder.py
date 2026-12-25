from . import at


@at("abc146_c", "Buy an Integer", "Binary search",
    (10, 7, 100, 9), (100, 10, 10, 0), (1, 1, 10**18, 10**9))
def affordable(a, b, budget):
    lo, hi = 0, 10**9
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if a * mid + b * len(str(mid)) <= budget:
            lo = mid
        else:
            hi = mid - 1
    return lo


@at("abc129_c", "Typical Stairs", "Blocked steps",
    (6, [1, 3], 2), (3, [], 3), (4, [1, 2], 0))
def stairs(n, broken):
    blocked = set(broken)
    a, b = 0, 1
    for step in range(1, n + 1):
        a, b = b, 0 if step in blocked else (a + b) % 1_000_000_007
    return b


@at("abc131_c", "Anti-Division", "Inclusion-exclusion",
    (4, 9, 2, 3, 2), (1, 10, 1, 5, 0), (1, 6, 3, 3, 4))
def neither(a, b, c, d):
    from math import lcm
    def count(x):
        return x - x // c - x // d + x // lcm(c, d)
    return count(b) - count(a - 1)


@at("abc135_c", "City Savers", "Greedy sweep",
    ([3, 5, 2], [4, 5], 9), ([1, 2], [10], 3), ([0, 5, 0], [2, 1], 3))
def monsters(cities, heroes):
    total = 0
    for i, power in enumerate(heroes):
        left = min(power, cities[i])
        right = min(power - left, cities[i + 1])
        total += left + right
        cities[i + 1] -= right
    return total


@at("abc136_c", "Build Stairs", "Greedy minimum height",
    ([1, 2, 1, 1, 3], "Yes"), ([4, 2], "No"), ([5], "Yes"))
def build(heights):
    last = 0
    for h in heights:
        if h < last:
            return "No"
        last = max(last, h - 1)
    return "Yes"


@at("abc137_c", "Green Bin", "Anagram pairs",
    (["abcdefghij", "jihgfedcba", "bacdefghij"], 3), (["aaaaaaaaaa", "bbbbbbbbbb"], 0))
def pairs(words):
    from collections import Counter
    counts = Counter(tuple(sorted(w)) for w in words)
    return sum(n * (n - 1) // 2 for n in counts.values())


@at("abc139_c", "Lower", "Run lengths",
    ([10, 4, 8, 7, 3], 2), ([1], 0), ([3, 3, 3], 2))
def lower(heights):
    run = best = 0
    for x, y in zip(heights, heights[1:]):
        run = run + 1 if x >= y else 0
        best = max(best, run)
    return best


@at("abc140_c", "Maximal Value", "Adjacent constraints",
    ([2, 5, 3], 10), ([7], 14), ([1, 1], 3))
def maximal(b):
    return b[0] + b[-1] + sum(map(min, b, b[1:]))


@at("abc141_c", "Attack Survival", "Score offsets",
    (3, 2, [1, 1, 2], ["Yes", "No", "No"]), (1, 1, [1], ["Yes"]))
def survive(n, k, winners):
    from collections import Counter
    count = Counter(winners)
    return ["Yes" if k + count[i] > len(winners) else "No" for i in range(1, n + 1)]


@at("abc142_c", "Go to School", "Inverse permutation",
    ([2, 3, 1], [3, 1, 2]), ([1], [1]))
def order(arrivals):
    result = [0] * len(arrivals)
    for student, position in enumerate(arrivals, 1):
        result[position - 1] = student
    return result


@at("abc143_c", "Slimes", "Count runs", ("aabbbaca", 5), ("a", 1), ("aaaa", 1))
def slimes(s):
    return 1 + sum(a != b for a, b in zip(s, s[1:]))


@at("abc144_c", "Walk on Multiplication Table", "Factor pairs",
    (10, 5), (1, 0), (49, 12))
def walk(n):
    from math import isqrt
    a = isqrt(n)
    while n % a:
        a -= 1
    return a + n // a - 2


@at("abc145_c", "Average Length", "Expected edge contribution",
    ([(0, 0), (3, 4)], 5.0), ([(0, 0), (3, 0), (0, 4)], 8.0))
def expected_length(points):
    from itertools import combinations
    from math import dist
    return 2 * sum(dist(a, b) for a, b in combinations(points, 2)) / len(points)


@at("abc147_c", "HonestOrUnkind2", "Bitmask consistency with one-based testimony",
    ([[(2, 1)], [(1, 1)], [(1, 0)]], 2), ([[], []], 2))
def honest(testimony):
    best = 0
    for mask in range(1 << len(testimony)):
        if all((mask >> (x - 1)) & 1 == y
               for i, claims in enumerate(testimony) if mask >> i & 1 for x, y in claims):
            best = max(best, mask.bit_count())
    return best


@at("abc149_c", "Next Prime", "Trial division", (20, 23), (2, 2), (49, 53))
def next_prime(x):
    from math import isqrt
    while any(x % d == 0 for d in range(2, isqrt(x) + 1)):
        x += 1
    return x


@at("abc150_c", "Count Order", "Lehmer code",
    ([1, 3, 2], [3, 1, 2], 3), ([1, 2], [1, 2], 0))
def difference(p, q):
    from math import factorial
    def rank(a):
        return sum(sum(y < x for y in a[i+1:]) * factorial(len(a)-i-1)
                   for i, x in enumerate(a))
    return abs(rank(p) - rank(q))


@at("abc153_c", "Fennec vs Monster", "Remove largest hit points",
    ([8, 3, 5], 1, 8), ([9], 2, 0), ([4, 7], 0, 11))
def attacks(health, k):
    return sum(sorted(health, reverse=True)[k:])


@at("abc158_c", "Tax Increase", "Integer arithmetic",
    (2, 2, 25), (2, 1, -1), (8, 10, 100))
def price(a, b):
    return next((x for x in range(1, 10*b + 10) if x * 8 // 100 == a and x // 10 == b), -1)


@at("abc159_c", "Maximum Volume", "Arithmetic and geometric means",
    (3, 1.0), (12, 64.0))
def volume(length):
    return (length / 3) ** 3


@at("abc161_c", "Replacing Integer", "Remainders",
    (7, 4, 1), (0, 2, 0), (10, 5, 0))
def replace(n, k):
    return min(n % k, k - n % k)


@at("abc127_d", "Integer Cards", "Greedy replacement",
    ([5, 1, 4], [(2, 3), (1, 8)], 17), ([8], [(10, 3)], 8))
def cards(values, offers):
    values.sort()
    index = 0
    for count, value in sorted(offers, key=lambda p: -p[1]):
        for _ in range(count):
            if index == len(values) or values[index] >= value:
                return sum(values)
            values[index] = value
            index += 1
    return sum(values)


@at("abc130_d", "Enough Array", "Sliding window",
    ([1, 2, 3, 4], 5, 5), ([3], 4, 0), ([2], 2, 1))
def enough(nums, k):
    left = total = count = 0
    for x in nums:
        total += x
        while total >= k:
            total -= nums[left]
            left += 1
        count += left
    return count


@at("abc131_d", "Megalomania", "Earliest deadline",
    ([(2, 4), (1, 1)], "Yes"), ([(2, 2), (2, 3)], "No"))
def feasible(jobs):
    elapsed = 0
    for duration, deadline in sorted(jobs, key=lambda x: x[1]):
        elapsed += duration
        if elapsed > deadline:
            return "No"
    return "Yes"


@at("abc133_d", "Rain Flows into Dams", "Alternating sums",
    ([2, 2, 2], [2, 2, 2]), ([3, 5, 4], [2, 4, 6]))
def dams(a):
    result = [sum(a[::2]) - sum(a[1::2])]
    for x in a[:-1]:
        result.append(2*x - result[-1])
    return result


@at("abc135_d", "Digits Parade", "Remainder states modulo 13",
    ("?", 1), ("18", 1), ("??", 8), ("00", 0))
def parade(s):
    counts = [1] + [0] * 12
    for c in s:
        new = [0] * 13
        for digit in range(10) if c == "?" else [int(c)]:
            for r, n in enumerate(counts):
                new[(10*r + digit) % 13] += n
        counts = [n % 1_000_000_007 for n in new]
    return counts[5]


@at("abc137_d", "Summer Vacation", "Maximum heap",
    (2, [(1, 2), (1, 4), (2, 5)], 9), (1, [(2, 5)], 0))
def rewards(days, jobs):
    from heapq import heappush, heappop
    jobs.sort(reverse=True)
    available, total = [], 0
    for remaining in range(1, days + 1):
        while jobs and jobs[-1][0] <= remaining:
            heappush(available, -jobs.pop()[1])
        if available:
            total -= heappop(available)
    return total


@at("abc139_d", "ModSum", "Sum of individual upper bounds", (5, 10), (1, 0), (10, 45))
def mod_sum(n):
    return n * (n - 1) // 2


@at("abc141_d", "Powerful Discount Tickets", "Heap",
    ([8, 3, 5], 2, 9), ([1], 3, 0), ([10, 10], 2, 10))
def discount(prices, tickets):
    from heapq import heapify, heapreplace
    heap = [-p for p in prices]
    heapify(heap)
    for _ in range(tickets):
        heapreplace(heap, -(-heap[0] // 2))
    return -sum(heap)


@at("abc143_d", "Triangles", "Binary search on the third side",
    ([2, 3, 4, 5], 3), ([1, 2, 3], 0))
def triangle_count(sides):
    from bisect import bisect_left
    sides.sort()
    return sum(bisect_left(sides, sides[i] + sides[j], j + 1) - j - 1
               for j in range(len(sides)) for i in range(j))


@at("abc145_d", "Knight", "Solve move counts then count orderings",
    (3, 3, 2), (1, 1, 0), (2, 1, 1))
def knight(x, y):
    mod = 1_000_000_007
    a, b = 2*x - y, 2*y - x
    if min(a, b) < 0 or a % 3 or b % 3:
        return 0
    a, b = a // 3, b // 3
    top = bottom = 1
    for i in range(1, a + 1):
        top = top * (i + b) % mod
        bottom = bottom * i % mod
    return top * pow(bottom, -1, mod) % mod


@at("abc146_d", "Coloring Edges on Tree", "BFS; return color count and edge colors",
    ([(1, 2), (2, 3), (2, 4)], (3, [1, 2, 3])), ([(1, 2)], (1, [1])))
def color(edges):
    adj = [[] for _ in range(len(edges) + 2)]
    for i, (a, b) in enumerate(edges):
        adj[a].append((b, i))
        adj[b].append((a, i))
    result = [0] * len(edges)
    queue = [(1, 0, 0)]
    for v, parent, avoid in queue:
        c = 1
        for w, i in adj[v]:
            if w != parent:
                c += c == avoid
                result[i] = c
                queue.append((w, v, c))
                c += 1
    return max(result), result


@at("abc147_d", "Xor Sum 4", "Count pairs per bit",
    ([1, 2, 3], 6), ([7, 7], 0), ([1, 2], 3))
def xor_sum(a):
    answer = 0
    for i in range(60):
        n = sum(x >> i & 1 for x in a)
        answer += n * (len(a) - n) * (1 << i)
    return answer % 1_000_000_007


@at("abc148_d", "Brick Break", "Greedy subsequence",
    ([2, 1, 2, 4, 3], 2), ([3, 2], -1), ([1], 0))
def bricks(a):
    kept = 0
    for x in a:
        if x == kept + 1:
            kept += 1
    return len(a) - kept if kept else -1


@at("abc149_d", "Prediction and Restriction", "Independent residue classes",
    (2, 3, 4, 5, "sssss", 9), (1, 3, 4, 5, "rsp", 12))
def rps(k, rock, scissors, paper, moves):
    reward = {"s": rock, "p": scissors, "r": paper}
    wins = list(moves)
    total = 0
    for i, move in enumerate(moves):
        if i >= k and wins[i - k] == move:
            wins[i] = None
        else:
            total += reward[move]
    return total


@at("abc151_d", "Maze Master", "BFS from every open cell",
    (["...", ".#.", "..."], 4), (["."], 0), (["..."], 2))
def diameter(rows):
    cells = {(i, j) for i, row in enumerate(rows) for j, c in enumerate(row) if c == "."}
    best = 0
    for start in cells:
        dist = {start: 0}
        queue = [start]
        for i, j in queue:
            for p in ((i-1, j), (i+1, j), (i, j-1), (i, j+1)):
                if p in cells and p not in dist:
                    dist[p] = dist[i, j] + 1
                    queue.append(p)
        best = max(best, max(dist.values()))
    return best


@at("abc153_d", "Caracal vs Monster", "Complete binary tree",
    (3, 3), (1, 1), (8, 15))
def hits(h):
    return (1 << h.bit_length()) - 1


@at("abc154_d", "Dice in Line", "Sliding expected value",
    ([1, 2, 2, 4, 5], 3, 7.0), ([1], 1, 1.0))
def dice(sides, k):
    value = best = sum(sides[:k])
    for i in range(k, len(sides)):
        value += sides[i] - sides[i - k]
        best = max(best, value)
    return (best + k) / 2


@at("abc156_d", "Bouquet", "Binomial exclusions",
    (4, 1, 3, 7), (3, 1, 2, 1))
def bouquets(n, a, b):
    mod = 1_000_000_007
    def choose(k):
        num = den = 1
        for i in range(k):
            num = num * (n - i) % mod
            den = den * (i + 1) % mod
        return num * pow(den, -1, mod) % mod
    return (pow(2, n, mod) - 1 - choose(a) - choose(b)) % mod


@at("abc157_d", "Friend Suggestions", "Connected components and blocked pairs",
    (4, [(1, 2), (2, 3)], [(3, 4)], [1, 0, 1, 0]),
    (3, [(1, 2), (2, 3)], [(1, 3)], [0, 0, 0]))
def suggestions(n, friends, blocks):
    adj = [set() for _ in range(n + 1)]
    for a, b in friends:
        adj[a].add(b)
        adj[b].add(a)
    group = [0] * (n + 1)
    counts = [0] * (n + 1)
    for v in range(1, n + 1):
        if group[v]:
            continue
        group[v] = v
        queue = [v]
        for x in queue:
            for y in adj[x]:
                if not group[y]:
                    group[y] = v
                    queue.append(y)
        for x in queue:
            counts[x] = len(queue) - 1 - len(adj[x])
    for a, b in blocks:
        if group[a] == group[b]:
            counts[a] -= 1
            counts[b] -= 1
    return counts[1:]


@at("abc158_d", "String Formation", "Lazy reversal; queries as tuples",
    ("a", [(2, 1, "b"), (1,), (2, 2, "c")], "abc"), ("ab", [(1,)], "ba"))
def formation(s, queries):
    from collections import deque
    chars, flipped = deque(s), False
    for query in queries:
        if query[0] == 1:
            flipped = not flipped
        elif (query[1] == 1) != flipped:
            chars.appendleft(query[2])
        else:
            chars.append(query[2])
    return "".join(reversed(chars) if flipped else chars)


@at("dp_a", "Frog 1", "Minimum jump cost",
    ([10, 30, 40, 20], 30), ([5, 5], 0))
def frog(heights):
    a, b = 0, abs(heights[1] - heights[0])
    for i in range(2, len(heights)):
        a, b = b, min(b + abs(heights[i] - heights[i-1]), a + abs(heights[i] - heights[i-2]))
    return b


@at("dp_b", "Frog 2", "Bounded jump length",
    ([10, 30, 40, 50, 20], 3, 30), ([5, 8], 1, 3), ([3, 9, 3], 2, 0))
def jumps(h, k):
    cost = [0]
    for i in range(1, len(h)):
        cost.append(min(cost[j] + abs(h[i] - h[j]) for j in range(max(0, i-k), i)))
    return cost[-1]


@at("dp_c", "Vacation", "Day and last activity",
    ([[10, 40, 70], [20, 50, 80], [30, 60, 90]], 210), ([[5, 2, 1]], 5))
def vacation(days):
    a = b = c = 0
    for x, y, z in days:
        a, b, c = x + max(b, c), y + max(a, c), z + max(a, b)
    return max(a, b, c)


@at("dp_d", "Knapsack 1", "Reverse capacity loop",
    (8, [(3, 30), (4, 50), (5, 60)], 90), (3, [(4, 1)], 0), (5, [(2, 4)], 4))
def knapsack(capacity, items):
    best = [0] * (capacity + 1)
    for w, v in items:
        for i in range(capacity, w - 1, -1):
            best[i] = max(best[i], best[i-w] + v)
    return best[-1]


@at("dp_e", "Knapsack 2", "Minimum weight by value",
    (8, [(3, 30), (4, 50), (5, 60)], 90), (10**9, [(10**9, 7)], 7))
def best_value(capacity, items):
    weight = [0]
    for w, v in items:
        weight += [capacity + 1] * v
        for i in range(len(weight) - 1, v - 1, -1):
            weight[i] = min(weight[i], w + weight[i-v])
    return max(i for i, w in enumerate(weight) if w <= capacity)


@at("dp_f", "LCS", "Compact table and reconstruction",
    ("abcde", "ace", "ace"), ("x", "y", ""), ("a", "aa", "a"))
def common(a, b):
    from array import array
    dp = [array("H", [0]) * (len(b) + 1)]
    for x in a:
        row = array("H", [0])
        for j, y in enumerate(b):
            row.append(dp[-1][j] + 1 if x == y else max(row[-1], dp[-1][j+1]))
        dp.append(row)
    i, j, rev = len(a), len(b), []
    while i and j:
        if a[i-1] == b[j-1]:
            rev.append(a[i-1])
            i -= 1
            j -= 1
        elif dp[i-1][j] > dp[i][j-1]:
            i -= 1
        else:
            j -= 1
    return "".join(reversed(rev))


@at("dp_g", "Longest Path", "Topological dynamic programming",
    (4, [(1, 2), (1, 3), (2, 4), (3, 4)], 2), (2, [(1, 2)], 1))
def longest(n, edges):
    adj = [[] for _ in range(n+1)]
    degree = [0] * (n+1)
    dist = [0] * (n+1)
    for a, b in edges:
        adj[a].append(b)
        degree[b] += 1
    queue = [i for i in range(1, n+1) if degree[i] == 0]
    for v in queue:
        for w in adj[v]:
            dist[w] = max(dist[w], dist[v] + 1)
            degree[w] -= 1
            if degree[w] == 0:
                queue.append(w)
    return max(dist)


@at("dp_h", "Grid 1", "Grid paths modulo a prime",
    (["...", ".#.", "..."], 2), ([".#", "#."], 0), (["..", ".."], 2))
def grid_paths(grid):
    ways = [1] + [0] * (len(grid[0]) - 1)
    for row in grid:
        for j, c in enumerate(row):
            if c == "#":
                ways[j] = 0
            elif j:
                ways[j] = (ways[j] + ways[j-1]) % 1_000_000_007
    return ways[-1]


@at("dp_i", "Coins", "Distribution of heads",
    ([0.5, 0.5, 0.5], 0.5), ([0.25], 0.25), ([0.75, 0.75, 0.75], 0.84375))
def majority(probabilities):
    dp = [1.0]
    for p in probabilities:
        dp.append(0.0)
        for j in range(len(dp)-1, 0, -1):
            dp[j] = dp[j] * (1-p) + dp[j-1] * p
        dp[0] *= 1-p
    return sum(dp[len(dp)//2:])


@at("dp_k", "Stones", "Winning states",
    ([2, 3], 5, "Second"), ([1], 3, "First"), ([3], 2, "Second"))
def stones(moves, k):
    win = [False]
    for n in range(1, k+1):
        win.append(any(not win[n-x] for x in moves if x <= n))
    return "First" if win[k] else "Second"


@at("dp_l", "Deque", "Optimal score difference",
    ([10, 80, 90, 30], 10), ([4], 4), ([1, 5], 4))
def deque_score(a):
    dp = a.copy()
    for length in range(2, len(a)+1):
        for i in range(len(a)-length+1):
            dp[i] = max(a[i] - dp[i+1], a[i+length-1] - dp[i])
    return dp[0]


@at("dp_m", "Candies", "Sliding sums of counts",
    ([1, 2, 3], 4, 5), ([0, 0], 1, 0), ([3], 0, 1))
def candies(limits, k):
    mod = 1_000_000_007
    dp = [1] + [0] * k
    for limit in limits:
        window = 0
        new = []
        for i, value in enumerate(dp):
            window += value
            if i > limit:
                window -= dp[i-limit-1]
            new.append(window % mod)
        dp = new
    return dp[k]


@at("dp_n", "Slimes", "Interval dynamic programming",
    ([10, 20, 30, 40], 190), ([2, 3], 5), ([3, 1, 2], 9))
def merge_cost(a):
    from itertools import accumulate
    sums = list(accumulate(a, initial=0))
    n = len(a)
    dp = [[0] * n for _ in a]
    for j in range(n):
        for i in range(j-1, -1, -1):
            dp[i][j] = sums[j+1] - sums[i] + min(dp[i][k] + dp[k+1][j] for k in range(i, j))
    return dp[0][-1]


@at("dp_o", "Matching", "Subset dynamic programming",
    ([[1, 1], [1, 1]], 2), ([[0]], 0), ([[1, 0], [0, 1]], 1))
def match(matrix):
    allowed = [sum(x << i for i, x in enumerate(row)) for row in matrix]
    dp = [0] * (1 << len(matrix))
    dp[0] = 1
    for mask in range(len(dp) - 1):
        choices = allowed[mask.bit_count()] & ~mask
        while choices:
            bit = choices & -choices
            dp[mask | bit] = (dp[mask | bit] + dp[mask]) % 1_000_000_007
            choices -= bit
    return dp[-1]


@at("dp_p", "Independent Set", "Tree dynamic programming",
    (3, [(1, 2), (2, 3)], 5), (1, [], 2), (2, [(1, 2)], 3))
def colorings(n, edges):
    adj = [[] for _ in range(n+1)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    order = [(1, 0)]
    for v, parent in order:
        order.extend((w, v) for w in adj[v] if w != parent)
    white, black = [1] * (n+1), [1] * (n+1)
    mod = 1_000_000_007
    for v, parent in reversed(order):
        black[parent] = black[parent] * white[v] % mod
        white[parent] = white[parent] * (white[v] + black[v]) % mod
    return white[0]


@at("dp_q", "Flowers", "Fenwick tree of maximum beauty",
    ([3, 1, 4, 2], [10, 20, 30, 40], 60), ([1], [5], 5))
def flowers(heights, beauty):
    tree = [0] * (len(heights)+1)
    for h, value in zip(heights, beauty):
        i, best = h-1, 0
        while i:
            best = max(best, tree[i])
            i -= i & -i
        while h < len(tree):
            tree[h] = max(tree[h], best + value)
            h += h & -h
    return max(tree)


@at("dp_r", "Walk", "Matrix exponentiation",
    ([[0, 1], [1, 1]], 2, 5), ([[0]], 3, 0), ([[1]], 10**12, 1))
def walks(matrix, k):
    mod = 1_000_000_007
    n = len(matrix)
    def multiply(a, b):
        cols = list(zip(*b))
        return [[sum(x*y for x, y in zip(row, col)) % mod for col in cols] for row in a]
    result = [[int(i == j) for i in range(n)] for j in range(n)]
    while k:
        if k & 1:
            result = multiply(result, matrix)
        matrix = multiply(matrix, matrix)
        k >>= 1
    return sum(map(sum, result)) % mod


@at("dp_s", "Digit Sum", "Digit DP with a tight prefix",
    ("30", 4, 6), ("9", 1, 9), ("1", 2, 0))
def digit_sum(bound, d):
    mod = 1_000_000_007
    smaller, tight = [0] * d, 0
    for digit in map(int, bound):
        new = [0] * d
        for r, count in enumerate(smaller):
            for x in range(10):
                new[(r+x) % d] += count
        for x in range(digit):
            new[(tight+x) % d] += 1
        smaller = [x % mod for x in new]
        tight = (tight + digit) % d
    return (smaller[0] + (tight == 0) - 1) % mod


@at("dp_t", "Permutation", "Rank DP with prefix sums",
    ("<>", 2), ("<<<", 1), ("><>", 5))
def permutations(signs):
    dp = [1]
    for sign in signs:
        total = sum(dp)
        prefix, new = 0, []
        for x in dp + [0]:
            new.append((prefix if sign == "<" else total - prefix) % 1_000_000_007)
            prefix += x
        dp = new
    return sum(dp) % 1_000_000_007


@at("dp_x", "Tower", "Sort by weight plus strength, then knapsack",
    ([(2, 1, 5), (3, 2, 7)], 12), ([(4, 1, 3), (5, 2, 9)], 9))
def tower(blocks):
    best = {0: 0}
    for w, strength, value in sorted(blocks, key=lambda row: row[0] + row[1]):
        for weight, score in list(best.items()):
            if weight <= strength:
                best[weight+w] = max(best.get(weight+w, 0), score + value)
    return max(best.values())
