from . import hard


@hard("n-queens-ii", "Bitmask backtracking", (4, 2), (1, 1), (2, 0), (8, 92))
def queens(n):
    full = (1 << n) - 1
    def count(cols, left, right):
        if cols == full:
            return 1
        choices = full & ~(cols | left | right)
        total = 0
        while choices:
            bit = choices & -choices
            choices -= bit
            total += count(cols | bit, (left | bit) << 1, (right | bit) >> 1)
        return total
    return count(0, 0, 0)


@hard("permutation-sequence", "Factorial number system", (3, 3, "213"), (1, 1, "1"), (4, 24, "4321"))
def permutation(n, k):
    from math import factorial
    available = list(map(str, range(1, n+1)))
    k -= 1
    result = ""
    while available:
        i, k = divmod(k, factorial(len(available)-1))
        result += available.pop(i)
    return result


@hard("regular-expression-matching", "Pattern prefix states",
      ("aab", "c*a*b", True), ("mississippi", "mis*is*p*.", False), ("ab", ".*", True))
def matches(s, pattern):
    from functools import cache
    @cache
    def match(i, j):
        if j == len(pattern):
            return i == len(s)
        ok = i < len(s) and pattern[j] in (s[i], ".")
        if j+1 < len(pattern) and pattern[j+1] == "*":
            return match(i, j+2) or (ok and match(i+1, j))
        return ok and match(i+1, j+1)
    return match(0, 0)


@hard("wildcard-matching", "Backtrack to the latest star",
      ("adceb", "*a*b", True), ("acdcb", "a*c?b", False), ("", "**", True))
def wildcard(s, p):
    i = j = start = 0
    star = -1
    while i < len(s):
        if j < len(p) and p[j] in (s[i], "?"):
            i += 1
            j += 1
        elif j < len(p) and p[j] == "*":
            star, start = j, i
            j += 1
        elif star >= 0:
            start += 1
            i, j = start, star+1
        else:
            return False
    return all(c == "*" for c in p[j:])


@hard("distinct-subsequences", "Reverse prefix counts",
      ("rabbbit", "rabbit", 3), ("babgbag", "bag", 5), ("a", "aa", 0))
def distinct(s, t):
    counts = [1] + [0] * len(t)
    for x in s:
        for i in range(len(t)-1, -1, -1):
            if x == t[i]:
                counts[i+1] += counts[i]
    return counts[-1]


@hard("word-break-ii", "Memoized sentence construction",
      ("catsanddog", ["cat", "cats", "and", "sand", "dog"], ["cat sand dog", "cats and dog"]),
      ("a", ["b"], []))
def sentences(s, words):
    from functools import cache
    @cache
    def visit(i):
        if i == len(s):
            return [""]
        return [(w + " " + tail).rstrip() for w in words if s.startswith(w, i)
                for tail in visit(i + len(w))]
    return visit(0)


@hard("shortest-palindrome", "KMP prefix function",
      ("aacecaaa", "aaacecaaa"), ("abcd", "dcbabcd"), ("", ""))
def shortest_palindrome(s):
    text = s + "#" + s[::-1]
    pi = [0] * len(text)
    for i in range(1, len(text)):
        j = pi[i-1]
        while j and text[i] != text[j]:
            j = pi[j-1]
        pi[i] = j + (text[i] == text[j])
    return s[pi[-1]:][::-1] + s


@hard("minimum-insertion-steps-to-make-a-string-palindrome", "Interval DP in one row",
      ("mbadm", 2), ("zzazz", 0), ("a", 0))
def insertions(s):
    dp = [0] * len(s)
    for i in range(len(s)-2, -1, -1):
        diagonal = 0
        for j in range(i+1, len(s)):
            old = dp[j]
            dp[j] = diagonal if s[i] == s[j] else 1 + min(dp[j-1], dp[j])
            diagonal = old
    return dp[-1]


@hard("palindrome-partitioning-ii", "Expand centers in order",
      ("aab", 1), ("a", 0), ("abc", 2), ("abba", 0))
def cuts(s):
    best = list(range(-1, len(s)))
    for i in range(len(s)):
        for right in (i, i+1):
            left = i
            while left >= 0 and right < len(s) and s[left] == s[right]:
                best[right+1] = min(best[right+1], best[left]+1)
                left -= 1
                right += 1
    return best[-1]


@hard("burst-balloons", "Choose the last balloon in an interval",
      ([3, 1, 5, 8], 167), ([1, 5], 10), ([0], 0))
def coins(nums):
    values = [1] + nums + [1]
    n = len(values)
    dp = [[0] * n for _ in values]
    for j in range(2, n):
        for i in range(j-2, -1, -1):
            ends = values[i] * values[j]
            dp[i][j] = max(dp[i][k] + ends*values[k] + dp[k][j] for k in range(i+1, j))
    return dp[0][-1]


@hard("minimum-cost-to-cut-a-stick", "Interval DP over cut coordinates",
      (7, [1, 3, 4, 5], 16), (10, [2], 10))
def cost(n, cuts):
    from functools import cache
    pos = [0] + sorted(cuts) + [n]
    @cache
    def solve(i, j):
        if j == i+1:
            return 0
        return pos[j]-pos[i] + min(solve(i, k) + solve(k, j) for k in range(i+1, j))
    return solve(0, len(pos)-1)


@hard("dungeon-game", "Reverse health requirements",
      ([[-2, -3, 3], [-5, -10, 1], [10, 30, -5]], 7), ([[0]], 1), ([[-3]], 4))
def minimum_health(grid):
    n = len(grid[0])
    dp = [float("inf")] * (n+1)
    dp[n-1] = 1
    for row in reversed(grid):
        for j in range(n-1, -1, -1):
            dp[j] = max(1, min(dp[j], dp[j+1]) - row[j])
    return dp[0]


@hard("best-time-to-buy-and-sell-stock-iii", "Two transactions",
      ([3, 3, 5, 0, 0, 3, 1, 4], 6), ([7, 5, 2], 0), ([2], 0))
def trades(prices):
    buy1 = buy2 = -prices[0]
    sell1 = sell2 = 0
    for p in prices:
        buy1 = max(buy1, -p)
        sell1 = max(sell1, buy1+p)
        buy2 = max(buy2, sell1-p)
        sell2 = max(sell2, buy2+p)
    return sell2


@hard("best-time-to-buy-and-sell-stock-iv", "Transaction-indexed DP",
      (2, [3, 2, 6, 5, 0, 3], 7), (1, [2, 1], 0), (4, [1, 3, 1, 3], 4))
def profit(k, prices):
    buy = [-prices[0]] * (k+1)
    sell = [0] * (k+1)
    for p in prices:
        for i in range(1, k+1):
            buy[i] = max(buy[i], sell[i-1]-p)
            sell[i] = max(sell[i], buy[i]+p)
    return sell[k]


@hard("arithmetic-slices-ii-subsequence", "Difference-indexed counts",
      ([2, 4, 6, 8, 10], 7), ([7, 7, 7, 7, 7], 16), ([1], 0))
def arithmetic(a):
    from collections import Counter
    dp = [Counter() for _ in a]
    total = 0
    for i, x in enumerate(a):
        for j in range(i):
            d = x - a[j]
            total += dp[j][d]
            dp[i][d] += dp[j][d] + 1
    return total


@hard("student-attendance-record-ii", "Absences and consecutive late states",
      (1, 3), (2, 8), (3, 19), (4, 43))
def records(n):
    mod = 1_000_000_007
    a, b, c, d, e, f = 1, 0, 0, 0, 0, 0
    for _ in range(n):
        a, b, c, d, e, f = (a+b+c) % mod, a, b, (a+b+c+d+e+f) % mod, d, e
    return (a+b+c+d+e+f) % mod


@hard("count-vowels-permutation", "Transition counts", (1, 5), (2, 10), (5, 68))
def vowels(n):
    mod = 1_000_000_007
    a = e = i = o = u = 1
    for _ in range(n-1):
        a, e, i, o, u = (e+i+u) % mod, (a+i) % mod, (e+o) % mod, i, (i+o) % mod
    return (a+e+i+o+u) % mod


@hard("number-of-digit-one", "Contribution per decimal position",
      (13, 6), (0, 0), (100, 21))
def ones(n):
    place, count = 1, 0
    while place <= n:
        high, remainder = divmod(n, place*10)
        count += high*place + min(place, max(0, remainder-place+1))
        place *= 10
    return count


@hard("count-all-valid-pickup-and-delivery-options", "Insert an ordered pair",
      (1, 1), (2, 6), (3, 90))
def orders(n):
    result = 1
    for i in range(2, n+1):
        result = result * i * (2*i-1) % 1_000_000_007
    return result


@hard("super-egg-drop", "Floors reachable after each move", (2, 6, 3), (1, 5, 5), (3, 14, 4))
def drops(k, floors):
    reach = [0] * (k+1)
    moves = 0
    while reach[k] < floors:
        for i in range(k, 0, -1):
            reach[i] += reach[i-1]+1
        moves += 1
    return moves


@hard("frog-jump", "Reachable jump lengths",
      ([0, 1, 3, 5, 6, 8, 12, 17], True), ([0, 2], False), ([0, 1], True))
def cross(stones):
    reachable = {x: set() for x in stones}
    reachable[0].add(0)
    for x in stones:
        for k in reachable[x]:
            for jump in (k-1, k, k+1):
                if jump > 0 and x+jump in reachable:
                    reachable[x+jump].add(jump)
    return bool(reachable[stones[-1]])


@hard("word-ladder", "Breadth-first search",
      ("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"], 5),
      ("a", "c", ["b"], 0), ("a", "c", ["c"], 2))
def ladder(start, end, words):
    from string import ascii_lowercase
    unseen = set(words)
    unseen.discard(start)
    queue = [(start, 1)]
    for word, depth in queue:
        if word == end:
            return depth
        for i in range(len(word)):
            for c in ascii_lowercase:
                nxt = word[:i] + c + word[i+1:]
                if nxt in unseen:
                    unseen.remove(nxt)
                    queue.append((nxt, depth+1))
    return 0


@hard("swim-in-rising-water", "Priority flood",
      ([[0, 2], [1, 3]], 3), ([[0]], 0), ([[3, 1], [2, 0]], 3))
def swim(grid):
    from heapq import heappop, heappush
    queue = [(grid[0][0], 0, 0)]
    seen = {(0, 0)}
    n, time = len(grid), 0
    while queue:
        height, i, j = heappop(queue)
        time = max(time, height)
        if i == j == n-1:
            return time
        for x, y in ((i+1, j), (i-1, j), (i, j+1), (i, j-1)):
            if 0 <= x < n and 0 <= y < n and (x, y) not in seen:
                seen.add((x, y))
                heappush(queue, (grid[x][y], x, y))


@hard("shortest-path-visiting-all-nodes", "Multi-source BFS on subsets",
      ([[1, 2, 3], [0], [0], [0]], 4), ([[]], 0), ([[1], [0, 2], [1]], 2))
def visit_all(graph):
    n = len(graph)
    queue = [(x, 1 << x, 0) for x in range(n)]
    seen = {(x, mask) for x, mask, _ in queue}
    for x, mask, steps in queue:
        if mask == (1 << n)-1:
            return steps
        for y in graph[x]:
            state = (y, mask | (1 << y))
            if state not in seen:
                seen.add(state)
                queue.append((*state, steps+1))


@hard("longest-increasing-path-in-a-matrix", "Topological DP by height",
      ([[9, 9, 4], [6, 6, 8], [2, 1, 1]], 4), ([[1]], 1), ([[2, 2]], 1))
def increasing(matrix):
    order = sorted((x, i, j) for i, row in enumerate(matrix) for j, x in enumerate(row))
    dp = {}
    for value, i, j in order:
        neighbors = ((i-1, j), (i+1, j), (i, j-1), (i, j+1))
        dp[i, j] = 1 + max((dp[x, y] for x, y in neighbors
                            if (x, y) in dp and matrix[x][y] < value), default=0)
    return max(dp.values())


@hard("sum-of-distances-in-tree", "Rerooting with subtree sizes",
      (6, [[0, 1], [0, 2], [2, 3], [2, 4], [2, 5]], [8, 12, 6, 10, 10, 10]),
      (1, [], [0]), (2, [[0, 1]], [1, 1]))
def distances(n, edges):
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    order = [(0, -1)]
    for v, parent in order:
        order.extend((w, v) for w in adj[v] if w != parent)
    size, result = [1] * n, [0] * n
    for v, parent in reversed(order[1:]):
        size[parent] += size[v]
        result[parent] += result[v] + size[v]
    for v, parent in order[1:]:
        result[v] = result[parent] + n - 2*size[v]
    return result


@hard("reconstruct-itinerary", "Lexicographic Eulerian trail",
      ([["JFK", "KUL"], ["JFK", "NRT"], ["NRT", "JFK"]], ["JFK", "NRT", "JFK", "KUL"]),
      ([["JFK", "SFO"]], ["JFK", "SFO"]))
def itinerary(tickets):
    from collections import defaultdict
    edges = defaultdict(list)
    for a, b in sorted(tickets, reverse=True):
        edges[a].append(b)
    stack, path = ["JFK"], []
    while stack:
        out = edges[stack[-1]]
        if out:
            stack.append(out.pop())
        else:
            path.append(stack.pop())
    return path[::-1]
