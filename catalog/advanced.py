from . import hard


@hard("trapping-rain-water", "Two running maxima",
      ([4, 2, 0, 3, 2, 5], 9), ([1], 0), ([2, 0, 2], 2))
def trapped(height):
    i, j = 0, len(height) - 1
    left = right = total = 0
    while i <= j:
        if left <= right:
            left = max(left, height[i])
            total += left - height[i]
            i += 1
        else:
            right = max(right, height[j])
            total += right - height[j]
            j -= 1
    return total


@hard("sliding-window-maximum", "Monotonic deque",
      ([1, 3, -1, -3, 5, 3, 6, 7], 3, [3, 3, 5, 5, 6, 7]), ([1], 1, [1]), ([3, 3, 2], 2, [3, 3]))
def maxima(nums, k):
    from collections import deque
    queue, out = deque(), []
    for i, x in enumerate(nums):
        while queue and queue[0] <= i - k:
            queue.popleft()
        while queue and nums[queue[-1]] <= x:
            queue.pop()
        queue.append(i)
        if i >= k - 1:
            out.append(nums[queue[0]])
    return out


@hard("minimum-window-substring", "Sliding deficit counts",
      ("ADOBECODEBANC", "ABC", "BANC"), ("a", "aa", ""), ("aa", "aa", "aa"))
def min_window(s, t):
    from collections import Counter
    need = Counter(t)
    left = start = 0
    missing, width = len(t), len(s) + 1
    for right, c in enumerate(s):
        missing -= need[c] > 0
        need[c] -= 1
        while missing == 0:
            if right - left + 1 < width:
                start, width = left, right - left + 1
            need[s[left]] += 1
            missing += need[s[left]] > 0
            left += 1
    return s[start:start + width] if width <= len(s) else ""


@hard("first-missing-positive", "In-place cyclic placement",
      ([3, 4, -1, 1], 2), ([1, 1], 2), ([1, 2, 3], 4))
def missing(nums):
    n = len(nums)
    for i in range(n):
        while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
            j = nums[i] - 1
            nums[i], nums[j] = nums[j], nums[i]
    return next((i for i, x in enumerate(nums, 1) if x != i), n + 1)


@hard("candy", "Two directional passes", ([1, 0, 2], 5), ([1, 2, 2], 4), ([4], 1))
def candy(ratings):
    counts = [1] * len(ratings)
    for i in range(1, len(ratings)):
        if ratings[i] > ratings[i-1]:
            counts[i] = counts[i-1] + 1
    for i in range(len(ratings)-2, -1, -1):
        if ratings[i] > ratings[i+1]:
            counts[i] = max(counts[i], counts[i+1] + 1)
    return sum(counts)


@hard("largest-rectangle-in-histogram", "Increasing stack",
      ([2, 1, 5, 6, 2, 3], 10), ([0], 0), ([2, 2], 4))
def area(heights):
    stack, best = [], 0
    for i, h in enumerate(heights + [0]):
        start = i
        while stack and stack[-1][1] >= h:
            start, old = stack.pop()
            best = max(best, old * (i-start))
        stack.append((start, h))
    return best


@hard("maximal-rectangle", "Histogram per row of binary digits",
      (["10100", "10111", "11111", "10010"], 6), (["0"], 0), (["11", "11"], 4))
def rectangle(matrix):
    heights = [0] * (len(matrix[0]) + 1)
    best = 0
    for row in matrix:
        for i, x in enumerate(row):
            heights[i] = heights[i] + 1 if x == "1" else 0
        stack = [-1]
        for i, h in enumerate(heights):
            while heights[stack[-1]] > h:
                high = heights[stack.pop()]
                best = max(best, high * (i - stack[-1] - 1))
            stack.append(i)
    return best


@hard("longest-valid-parentheses", "Index stack",
      (")()())", 4), ("", 0), ("(()", 2))
def longest(s):
    stack, best = [-1], 0
    for i, c in enumerate(s):
        if c == "(":
            stack.append(i)
        else:
            stack.pop()
            if stack:
                best = max(best, i-stack[-1])
            else:
                stack.append(i)
    return best


@hard("shortest-subarray-with-sum-at-least-k", "Monotonic prefix deque",
      ([2, -1, 2], 3, 3), ([1, 2], 4, -1), ([84, -37, 32, 40, 95], 167, 3))
def shortest(nums, k):
    from collections import deque
    from itertools import accumulate
    queue, best = deque(), len(nums)+1
    for i, total in enumerate(accumulate(nums, initial=0)):
        while queue and total - queue[0][1] >= k:
            best = min(best, i - queue.popleft()[0])
        while queue and total <= queue[-1][1]:
            queue.pop()
        queue.append((i, total))
    return best if best <= len(nums) else -1


@hard("subarrays-with-k-different-integers", "Difference of two windows",
      ([1, 2, 1, 2, 3], 2, 7), ([1], 1, 1), ([1, 1], 2, 0))
def exactly_k(nums, k):
    def at_most(limit):
        left = total = 0
        counts = {}
        for i, x in enumerate(nums):
            counts[x] = counts.get(x, 0) + 1
            while len(counts) > limit:
                y = nums[left]
                counts[y] -= 1
                if not counts[y]:
                    del counts[y]
                left += 1
            total += i - left + 1
        return total
    return at_most(k) - at_most(k-1)


@hard("count-subarrays-with-fixed-bounds", "Last valid endpoints",
      ([1, 3, 5, 2, 7, 5], 1, 5, 2), ([1, 1, 1], 1, 1, 6), ([2, 2], 1, 3, 0))
def bounded(nums, low, high):
    bad = a = b = -1
    total = 0
    for i, x in enumerate(nums):
        if x < low or x > high:
            bad = i
        if x == low:
            a = i
        if x == high:
            b = i
        total += max(0, min(a, b)-bad)
    return total


@hard("count-subarrays-with-score-less-than-k", "Monotone window score",
      ([2, 1, 4, 3, 5], 10, 6), ([1], 1, 0), ([1, 1], 5, 3))
def scores(nums, k):
    total = left = result = 0
    for i, x in enumerate(nums):
        total += x
        while total * (i-left+1) >= k:
            total -= nums[left]
            left += 1
        result += i-left+1
    return result


@hard("find-minimum-in-rotated-sorted-array-ii", "Binary search with ties",
      ([2, 2, 2, 0, 1], 0), ([1, 1], 1), ([1, 0, 1, 1], 0))
def minimum(nums):
    left, right = 0, len(nums)-1
    while left < right:
        mid = (left+right)//2
        if nums[mid] > nums[right]:
            left = mid+1
        elif nums[mid] < nums[right]:
            right = mid
        else:
            right -= 1
    return nums[left]


@hard("median-of-two-sorted-arrays", "Balanced partition",
      ([1, 3], [2], 2.0), ([1, 2], [3, 4], 2.5), ([], [7], 7.0))
def median(a, b):
    if len(a) > len(b):
        a, b = b, a
    n, m = len(a), len(b)
    low, high = 0, n
    while low <= high:
        i = (low+high)//2
        j = (n+m+1)//2 - i
        x = a[i-1] if i else float("-inf")
        y = b[j-1] if j else float("-inf")
        u = a[i] if i < n else float("inf")
        v = b[j] if j < m else float("inf")
        if x > v:
            high = i-1
        elif y > u:
            low = i+1
        elif (n+m) % 2:
            return float(max(x, y))
        else:
            return (max(x, y) + min(u, v)) / 2


@hard("split-array-largest-sum", "Search on the largest segment",
      ([7, 2, 5, 10, 8], 2, 18), ([0], 1, 0), ([1, 2, 3], 3, 3))
def split(nums, k):
    lo, hi = max(nums), sum(nums)
    while lo < hi:
        mid = (lo+hi)//2
        groups, total = 1, 0
        for x in nums:
            if total + x > mid:
                groups += 1
                total = 0
            total += x
        if groups <= k:
            hi = mid
        else:
            lo = mid+1
    return lo


@hard("find-k-th-smallest-pair-distance", "Two-pointer counting and binary search",
      ([1, 3, 1], 1, 0), ([1, 6, 1], 3, 5), ([1, 2], 1, 1))
def distance(nums, k):
    nums.sort()
    lo, hi = 0, nums[-1]-nums[0]
    while lo < hi:
        mid = (lo+hi)//2
        left = count = 0
        for i, x in enumerate(nums):
            while x - nums[left] > mid:
                left += 1
            count += i-left
        if count >= k:
            hi = mid
        else:
            lo = mid+1
    return lo


@hard("kth-smallest-number-in-multiplication-table", "Count entries per row",
      (3, 3, 5, 3), (2, 3, 6, 6), (1, 1, 1, 1))
def table(m, n, k):
    lo, hi = 1, m*n
    while lo < hi:
        mid = (lo+hi)//2
        if sum(min(n, mid//i) for i in range(1, m+1)) >= k:
            hi = mid
        else:
            lo = mid+1
    return lo


@hard("nth-magical-number", "Inclusion-exclusion and search", (4, 2, 3, 6), (1, 2, 2, 2), (3, 4, 6, 8))
def magical(n, a, b):
    from math import lcm
    common = lcm(a, b)
    lo, hi = 1, min(a, b)*n
    while lo < hi:
        x = (lo+hi)//2
        if x//a + x//b - x//common >= n:
            hi = x
        else:
            lo = x+1
    return lo % 1_000_000_007


@hard("russian-doll-envelopes", "Strict LIS with reversed ties",
      ([[5, 4], [6, 4], [6, 7], [2, 3]], 3), ([[3, 2], [3, 4]], 1))
def nesting(envelopes):
    from bisect import bisect_left
    tails = []
    for _, h in sorted(envelopes, key=lambda e: (e[0], -e[1])):
        i = bisect_left(tails, h)
        tails[i:i+1] = [h]
    return len(tails)


@hard("maximum-profit-in-job-scheduling", "Weighted intervals",
      ([1, 2, 3, 3], [3, 4, 5, 6], [50, 10, 40, 70], 120), ([1], [2], [3], 3))
def profit(start, end, values):
    from bisect import bisect_right
    times, best = [0], [0]
    for finish, begin, value in sorted(zip(end, start, values)):
        take = value + best[bisect_right(times, begin)-1]
        times.append(finish)
        best.append(max(best[-1], take))
    return best[-1]


@hard("course-schedule-iii", "Replace the longest course",
      ([[100, 200], [200, 1300], [1000, 1250], [2000, 3200]], 3), ([[5, 1]], 0))
def courses(items):
    from heapq import heappop, heappush
    heap, total = [], 0
    for duration, deadline in sorted(items, key=lambda p: p[1]):
        heappush(heap, -duration)
        total += duration
        if total > deadline:
            total += heappop(heap)
    return len(heap)


@hard("ipo", "Capital sweep and profit heap",
      (2, 0, [1, 2, 3], [0, 1, 1], 4), (3, 0, [1], [2], 0))
def capital(k, money, profits, costs):
    from heapq import heappop, heappush
    waiting, available = sorted(zip(costs, profits), reverse=True), []
    for _ in range(k):
        while waiting and waiting[-1][0] <= money:
            heappush(available, -waiting.pop()[1])
        if not available:
            break
        money -= heappop(available)
    return money


@hard("reducing-dishes", "Greedy suffix contributions",
      ([-1, -8, 0, 5, -9], 14), ([-2], 0), ([4, 3, 2], 20))
def satisfaction(values):
    total = score = 0
    for x in sorted(values, reverse=True):
        total += x
        if total <= 0:
            break
        score += total
    return score


@hard("patching-array", "Extend representable prefix",
      ([1, 3], 6, 1), ([], 7, 3), ([1, 2, 2], 5, 0))
def patches(nums, n):
    missing, i, result = 1, 0, 0
    while missing <= n:
        if i < len(nums) and nums[i] <= missing:
            missing += nums[i]
            i += 1
        else:
            missing *= 2
            result += 1
    return result


@hard("minimum-number-of-taps-to-open-to-water-a-garden", "Greedy interval cover",
      (5, [3, 4, 1, 1, 0, 0], 1), (3, [0, 0, 0, 0], -1), (2, [1, 0, 1], 2))
def taps(n, ranges):
    reach = [0] * (n+1)
    for i, r in enumerate(ranges):
        start = max(0, i-r)
        reach[start] = max(reach[start], i+r)
    far = end = used = 0
    for i in range(n):
        far = max(far, reach[i])
        if i == end:
            if far <= i:
                return -1
            used += 1
            end = far
    return used


@hard("minimum-number-of-refueling-stops", "Retroactive greedy heap",
      (100, 10, [[10, 60], [20, 30], [30, 30], [60, 40]], 2),
      (100, 1, [[10, 100]], -1), (1, 1, [], 0))
def refuel(target, fuel, stations):
    from heapq import heappop, heappush
    heap, stops = [], 0
    for position, amount in stations + [[target, 0]]:
        while fuel < position and heap:
            fuel -= heappop(heap)
            stops += 1
        if fuel < position:
            return -1
        heappush(heap, -amount)
    return stops


@hard("maximum-performance-of-a-team", "Descending efficiency and speed heap",
      ([2, 10, 3, 1, 5, 8], [5, 4, 3, 9, 7, 2], 2, 60), ([3], [7], 1, 21))
def performance(speed, efficiency, k):
    from heapq import heappop, heappush
    heap = []
    total = best = 0
    for e, s in sorted(zip(efficiency, speed), reverse=True):
        heappush(heap, s)
        total += s
        if len(heap) > k:
            total -= heappop(heap)
        best = max(best, total*e)
    return best % 1_000_000_007
