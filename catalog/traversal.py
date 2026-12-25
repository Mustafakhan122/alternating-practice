from . import lc


@lc("course-schedule", "Topological sort",
    (2, [[1, 0]], True), (2, [[1, 0], [0, 1]], False), (1, [], True))
def can_finish(n, prerequisites):
    edges = [[] for _ in range(n)]
    degree = [0] * n
    for course, before in prerequisites:
        edges[before].append(course)
        degree[course] += 1
    queue = [i for i in range(n) if not degree[i]]
    for v in queue:
        for w in edges[v]:
            degree[w] -= 1
            if degree[w] == 0:
                queue.append(w)
    return len(queue) == n


@lc("number-of-islands", "Flood fill on rows of digits",
    (["110", "010", "001"], 2), (["0"], 0), (["1"], 1))
def islands(rows):
    land = {(i, j) for i, row in enumerate(rows) for j, x in enumerate(row) if x == "1"}
    count = 0
    while land:
        count += 1
        stack = [land.pop()]
        while stack:
            i, j = stack.pop()
            for pos in ((i+1, j), (i-1, j), (i, j+1), (i, j-1)):
                if pos in land:
                    stack.append(pos)
                    land.remove(pos)
    return count


@lc("number-of-provinces", "Connected components",
    ([[1, 1, 0], [1, 1, 0], [0, 0, 1]], 2), ([[1]], 1))
def provinces(matrix):
    unseen = set(range(len(matrix)))
    total = 0
    while unseen:
        queue = [unseen.pop()]
        total += 1
        for x in queue:
            for y, linked in enumerate(matrix[x]):
                if linked and y in unseen:
                    unseen.remove(y)
                    queue.append(y)
    return total


@lc("is-graph-bipartite", "Two-coloring",
    ([[1, 2], [0, 2], [0, 1]], False), ([[], [2], [1]], True), ([[]], True))
def bipartite(graph):
    color = {}
    for v in range(len(graph)):
        if v in color:
            continue
        color[v] = 0
        queue = [v]
        for x in queue:
            for y in graph[x]:
                if y not in color:
                    color[y] = 1 - color[x]
                    queue.append(y)
                elif color[y] == color[x]:
                    return False
    return True


@lc("keys-and-rooms", "Reachability", ([[1], [2], []], True), ([[], [0]], False), ([[]], True))
def rooms(keys):
    seen, stack = {0}, [0]
    while stack:
        for key in keys[stack.pop()]:
            if key not in seen:
                seen.add(key)
                stack.append(key)
    return len(seen) == len(keys)


@lc("all-paths-from-source-to-target", "Enumerate DAG paths",
    ([[1, 2], [3], [3], []], [[0, 1, 3], [0, 2, 3]]), ([[], []], []))
def all_paths(graph):
    result = []
    def visit(path):
        if path[-1] == len(graph) - 1:
            result.append(path)
        for w in graph[path[-1]]:
            visit(path + [w])
    visit([0])
    return result


@lc("network-delay-time", "Dijkstra",
    ([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2, 2), ([[1, 2, 1]], 2, 2, -1))
def delay(times, n, source):
    from heapq import heappop, heappush
    edges = [[] for _ in range(n + 1)]
    for a, b, cost in times:
        edges[a].append((b, cost))
    queue, seen = [(0, source)], set()
    while queue:
        cost, v = heappop(queue)
        if v in seen:
            continue
        seen.add(v)
        if len(seen) == n:
            return cost
        for w, distance in edges[v]:
            heappush(queue, (cost + distance, w))
    return -1


@lc("cheapest-flights-within-k-stops", "Bounded Bellman-Ford",
    (3, [[0, 1, 2], [1, 2, 3], [0, 2, 8]], 0, 2, 1, 5),
    (3, [[0, 1, 2], [1, 2, 3]], 0, 2, 0, -1))
def cheapest(n, flights, src, dst, k):
    costs = [float("inf")] * n
    costs[src] = 0
    for _ in range(k + 1):
        new = costs.copy()
        for a, b, price in flights:
            new[b] = min(new[b], costs[a] + price)
        costs = new
    return costs[dst] if costs[dst] < float("inf") else -1


@lc("redundant-connection", "Disjoint sets",
    ([[1, 2], [1, 3], [2, 3]], [2, 3]), ([[1, 2], [2, 3], [1, 3]], [1, 3]))
def redundant(edges):
    parent = list(range(len(edges) + 1))
    def root(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v
    for x, y in edges:
        a, b = root(x), root(y)
        if a == b:
            return [x, y]
        parent[a] = b


@lc("rotting-oranges", "Multi-source BFS",
    ([[2, 1, 1], [1, 1, 0], [0, 1, 1]], 4), ([[1]], -1), ([[0]], 0))
def minutes(grid):
    fresh, queue = set(), []
    for i, row in enumerate(grid):
        for j, value in enumerate(row):
            if value == 1:
                fresh.add((i, j))
            elif value == 2:
                queue.append((i, j, 0))
    time = 0
    for i, j, time in queue:
        for p in ((i-1, j), (i+1, j), (i, j-1), (i, j+1)):
            if p in fresh:
                fresh.remove(p)
                queue.append((*p, time + 1))
    return -1 if fresh else time


@lc("01-matrix", "Multi-source BFS",
    ([[0, 1], [1, 1]], [[0, 1], [1, 2]]), ([[0]], [[0]]))
def distances(grid):
    rows, cols = len(grid), len(grid[0])
    queue = [(i, j) for i in range(rows) for j in range(cols) if not grid[i][j]]
    seen = set(queue)
    for i, j in queue:
        for x, y in ((i-1, j), (i+1, j), (i, j-1), (i, j+1)):
            if 0 <= x < rows and 0 <= y < cols and (x, y) not in seen:
                seen.add((x, y))
                grid[x][y] = grid[i][j] + 1
                queue.append((x, y))
    return grid


@lc("shortest-path-in-binary-matrix", "Eight-direction BFS",
    ([[0, 1], [1, 0]], 2), ([[1]], -1), ([[0]], 1))
def path_length(grid):
    if grid[0][0]:
        return -1
    n = len(grid)
    grid[0][0] = 1
    queue = [(0, 0, 1)]
    for i, j, d in queue:
        if i == j == n - 1:
            return d
        for x in range(max(i - 1, 0), min(i + 2, n)):
            for y in range(max(j - 1, 0), min(j + 2, n)):
                if not grid[x][y]:
                    grid[x][y] = 1
                    queue.append((x, y, d + 1))
    return -1


@lc("path-with-minimum-effort", "Minimax Dijkstra",
    ([[1, 2, 2], [3, 8, 2], [5, 3, 5]], 2), ([[3]], 0))
def effort(grid):
    from heapq import heappop, heappush
    m, n = len(grid), len(grid[0])
    queue, seen = [(0, 0, 0)], set()
    while queue:
        cost, i, j = heappop(queue)
        if (i, j) == (m - 1, n - 1):
            return cost
        if (i, j) in seen:
            continue
        seen.add((i, j))
        for x, y in ((i-1, j), (i+1, j), (i, j-1), (i, j+1)):
            if 0 <= x < m and 0 <= y < n:
                heappush(queue, (max(cost, abs(grid[x][y] - grid[i][j])), x, y))


@lc("jump-game-iii", "Graph reachability", ([4, 2, 3, 0, 3, 1, 2], 5, True), ([1, 1], 0, False))
def reach_zero(nums, start):
    seen, queue = {start}, [start]
    for i in queue:
        if not nums[i]:
            return True
        for j in (i - nums[i], i + nums[i]):
            if 0 <= j < len(nums) and j not in seen:
                seen.add(j)
                queue.append(j)
    return False


@lc("find-champion-ii", "Unique source in a DAG",
    (3, [[0, 1], [1, 2]], 0), (3, [[0, 1]], -1), (1, [], 0))
def champion(n, edges):
    candidates = set(range(n)).difference(b for a, b in edges)
    return candidates.pop() if len(candidates) == 1 else -1


@lc("minimum-number-of-vertices-to-reach-all-nodes", "DAG sources",
    (4, [[0, 1], [2, 3]], [0, 2]), (2, [[1, 0]], [1]))
def sources(n, edges):
    incoming = {b for a, b in edges}
    return [x for x in range(n) if x not in incoming]


@lc("maximal-network-rank", "Pair degrees",
    (4, [[0, 1], [0, 3], [1, 2], [1, 3]], 4), (2, [], 0))
def rank(n, roads):
    adj = [set() for _ in range(n)]
    for x, y in roads:
        adj[x].add(y)
        adj[y].add(x)
    return max(len(adj[x]) + len(adj[y]) - (y in adj[x]) for x in range(n) for y in range(x))


@lc("minimum-height-trees", "Leaf trimming",
    (4, [[1, 0], [1, 2], [1, 3]], [1]), (1, [], [0]), (2, [[0, 1]], [0, 1]))
def centers(n, edges):
    adj = [set() for _ in range(n)]
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    leaves = [v for v in range(n) if len(adj[v]) <= 1]
    while n > 2:
        n -= len(leaves)
        new = []
        for a in leaves:
            b = adj[a].pop()
            adj[b].remove(a)
            if len(adj[b]) == 1:
                new.append(b)
        leaves = new
    return sorted(leaves)


@lc("permutations", "Incremental insertion",
    ([1, 2], [[1, 2], [2, 1]]), ([3], [[3]]))
def permutations(nums):
    result = [[]]
    for x in nums:
        result = [p[:i] + [x] + p[i:] for p in result for i in range(len(p), -1, -1)]
    return result


@lc("subsets", "Power set doubling", ([1, 2], [[], [1], [2], [1, 2]]), ([0], [[], [0]]))
def subsets(nums):
    result = [[]]
    for x in nums:
        result += [part + [x] for part in result]
    return result


@lc("subsets-ii", "Extend only the last batch on duplicates",
    ([1, 2, 2], [[], [1], [2], [1, 2], [2, 2], [1, 2, 2]]), ([0], [[], [0]]))
def distinct_subsets(nums):
    nums.sort()
    result, start = [[]], 0
    for i, x in enumerate(nums):
        begin = start if i and nums[i - 1] == x else 0
        start = len(result)
        result += [p + [x] for p in result[begin:]]
    return result


@lc("combinations", "Lexicographic combinations",
    (3, 2, [[1, 2], [1, 3], [2, 3]]), (1, 1, [[1]]))
def combinations(n, k):
    from itertools import combinations
    return [list(p) for p in combinations(range(1, n + 1), k)]


@lc("combination-sum", "Backtracking with reuse",
    ([2, 3, 6, 7], 7, [[2, 2, 3], [7]]), ([2], 1, []))
def combination_sum(nums, target):
    nums.sort()
    result = []
    def visit(start, left, prefix):
        if not left:
            result.append(prefix)
        for i in range(start, len(nums)):
            if nums[i] > left:
                break
            visit(i, left - nums[i], prefix + [nums[i]])
    visit(0, target, [])
    return result


@lc("combination-sum-iii", "Enumerate bounded choices",
    (3, 7, [[1, 2, 4]]), (4, 1, []), (3, 9, [[1, 2, 6], [1, 3, 5], [2, 3, 4]]))
def sum_digits(k, n):
    from itertools import combinations
    return [list(p) for p in combinations(range(1, 10), k) if sum(p) == n]


@lc("generate-parentheses", "Pruned backtracking",
    (2, ["(())", "()()"]), (1, ["()"]))
def parentheses(n):
    result = []
    def visit(s, opened, closed):
        if closed == n:
            result.append(s)
        if opened < n:
            visit(s + "(", opened + 1, closed)
        if closed < opened:
            visit(s + ")", opened, closed + 1)
    visit("", 0, 0)
    return result


@lc("letter-combinations-of-a-phone-number", "Cartesian product",
    ("23", ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]), ("9", ["w", "x", "y", "z"]))
def letters(digits):
    from itertools import product
    keys = ["abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"]
    return ["".join(row) for row in product(*(keys[int(c)-2] for c in digits))] if digits else []


@lc("palindrome-partitioning", "Backtracking",
    ("aab", [["a", "a", "b"], ["aa", "b"]]), ("a", [["a"]]))
def partitions(s):
    if not s:
        return [[]]
    result = []
    for i in range(1, len(s) + 1):
        prefix = s[:i]
        if prefix == prefix[::-1]:
            result.extend([prefix] + tail for tail in partitions(s[i:]))
    return result


@lc("restore-ip-addresses", "Enumerate split points",
    ("25525511135", ["255.255.11.135", "255.255.111.35"]), ("0000", ["0.0.0.0"]), ("123", []))
def addresses(s):
    from itertools import combinations
    if len(s) > 12:
        return []
    result = []
    for i, j, k in combinations(range(1, len(s)), 3):
        parts = [s[:i], s[i:j], s[j:k], s[k:]]
        if all(str(int(p)) == p and int(p) <= 255 for p in parts):
            result.append(".".join(parts))
    return result


@lc("word-search", "DFS on rows of letters",
    (["ABCE", "SFCS", "ADEE"], "ABCCED", True), (["AB"], "ABA", False), (["A"], "A", True))
def find_word(board, word):
    used = set()
    def search(i, j, k):
        if not (0 <= i < len(board) and 0 <= j < len(board[0])):
            return False
        if (i, j) in used or board[i][j] != word[k]:
            return False
        if k == len(word) - 1:
            return True
        used.add((i, j))
        found = any(search(x, y, k + 1) for x, y in ((i-1, j), (i+1, j), (i, j-1), (i, j+1)))
        used.remove((i, j))
        return found
    return any(search(i, j, 0) for i in range(len(board)) for j in range(len(board[0])))


@lc("beautiful-arrangement", "Memoized subset search", (2, 2), (1, 1), (3, 3))
def arrangements(n):
    from functools import cache
    @cache
    def count(mask):
        i = mask.bit_count() + 1
        if i > n:
            return 1
        return sum(count(mask | 1 << x) for x in range(1, n + 1)
                   if not mask & (1 << x) and (x % i == 0 or i % x == 0))
    return count(0)


@lc("generate-binary-strings-without-adjacent-zeros", "Pruned construction",
    (2, ["01", "10", "11"]), (1, ["0", "1"]))
def valid_strings(n):
    strings = [""]
    for _ in range(n):
        strings = [s + c for s in strings for c in ("1" if s.endswith("0") else "01")]
    return strings


@lc("find-unique-binary-string", "Cantor diagonalization",
    (["01", "10"], "11"), (["1"], "0"))
def unique_binary(nums):
    return "".join("1" if row[i] == "0" else "0" for i, row in enumerate(nums))
