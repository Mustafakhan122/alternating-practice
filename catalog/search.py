from . import lc


@lc("search-in-rotated-sorted-array", "Binary search",
    ([4, 5, 6, 7, 0, 1, 2], 0, 4), ([3], 1, -1), ([5, 1], 5, 0))
def search(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        if nums[left] <= nums[mid]:
            go_left = nums[left] <= target < nums[mid]
        else:
            go_left = not nums[mid] < target <= nums[right]
        if go_left:
            right = mid - 1
        else:
            left = mid + 1
    return -1


@lc("find-minimum-in-rotated-sorted-array", "Binary search",
    ([4, 5, 1, 2, 3], 1), ([2], 2), ([1, 3], 1))
def minimum(nums):
    left, right = 0, len(nums) - 1
    while left < right:
        mid = (left + right) // 2
        if nums[mid] > nums[right]:
            left = mid + 1
        else:
            right = mid
    return nums[left]


@lc("find-first-and-last-position-of-element-in-sorted-array", "Lower and upper bounds",
    ([1, 2, 2, 3], 2, [1, 2]), ([], 1, [-1, -1]), ([1], 1, [0, 0]))
def bounds(nums, target):
    from bisect import bisect_left, bisect_right
    a, b = bisect_left(nums, target), bisect_right(nums, target)
    return [a, b - 1] if a < b else [-1, -1]


@lc("find-peak-element", "Slope search", ([1, 2, 3, 1], 2), ([3], 0), ([4, 2], 0))
def peak(nums):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < nums[mid + 1]:
            lo = mid + 1
        else:
            hi = mid
    return lo


@lc("single-element-in-a-sorted-array", "Pair alignment",
    ([1, 1, 2, 3, 3], 2), ([4], 4), ([1, 2, 2], 1))
def single(nums):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] == nums[mid ^ 1]:
            lo = mid + 1
        else:
            hi = mid
    return nums[lo]


@lc("search-a-2d-matrix", "Virtual sorted array",
    ([[1, 3], [5, 7]], 5, True), ([[1]], 2, False), ([[2, 4]], 3, False))
def contains(matrix, target):
    from bisect import bisect_left
    width = len(matrix[0])
    indices = range(len(matrix) * width)
    def cell(i):
        return matrix[i // width][i % width]
    pos = bisect_left(indices, target, key=cell)
    return pos < len(indices) and cell(pos) == target


@lc("search-a-2d-matrix-ii", "Staircase search",
    ([[1, 4], [2, 5]], 2, True), ([[1]], 0, False), ([[1, 4], [2, 5]], 3, False))
def staircase(matrix, target):
    j = len(matrix[0]) - 1
    for row in matrix:
        while j >= 0 and row[j] > target:
            j -= 1
        if j < 0:
            return False
        if row[j] == target:
            return True
    return False


@lc("koko-eating-bananas", "Binary search on speed",
    ([3, 6, 7, 11], 8, 4), ([1], 10, 1), ([2, 9], 2, 9))
def speed(piles, hours):
    lo, hi = 1, max(piles)
    while lo < hi:
        mid = (lo + hi) // 2
        if sum((x + mid - 1) // mid for x in piles) <= hours:
            hi = mid
        else:
            lo = mid + 1
    return lo


@lc("capacity-to-ship-packages-within-d-days", "Greedy feasibility",
    ([1, 2, 3, 1, 1], 4, 3), ([4, 2], 1, 6), ([2], 1, 2))
def capacity(weights, days):
    lo, hi = max(weights), sum(weights)
    while lo < hi:
        limit = (lo + hi) // 2
        used, load = 1, 0
        for w in weights:
            if load + w > limit:
                used += 1
                load = 0
            load += w
        if used <= days:
            hi = limit
        else:
            lo = limit + 1
    return lo


@lc("minimum-time-to-complete-trips", "Search on time",
    ([1, 2, 3], 5, 3), ([2], 1, 2), ([3, 3], 4, 6))
def min_time(times, trips):
    lo, hi = 1, min(times) * trips
    while lo < hi:
        mid = (lo + hi) // 2
        if sum(mid // t for t in times) >= trips:
            hi = mid
        else:
            lo = mid + 1
    return lo


@lc("successful-pairs-of-spells-and-potions", "Sorted threshold",
    ([5, 1, 3], [1, 2, 3, 4, 5], 7, [4, 0, 3]), ([1], [1], 1, [1]))
def successful(spells, potions, threshold):
    from bisect import bisect_left
    potions.sort()
    return [len(potions) - bisect_left(potions, (threshold + x - 1) // x) for x in spells]


@lc("h-index", "Sorted citations", ([3, 0, 6, 1, 5], 3), ([0], 0), ([1, 1], 1))
def h_index(citations):
    for h, count in enumerate(sorted(citations, reverse=True), 1):
        if count < h:
            return h - 1
    return len(citations)


@lc("h-index-ii", "Binary search", ([0, 1, 3, 5, 6], 3), ([0], 0), ([4, 4], 2))
def sorted_h_index(citations):
    lo, hi = 0, len(citations)
    while lo < hi:
        h = (lo + hi + 1) // 2
        if citations[-h] >= h:
            lo = h
        else:
            hi = h - 1
    return lo


@lc("find-k-closest-elements", "Locate the best window",
    ([1, 2, 3, 4, 5], 4, 3, [1, 2, 3, 4]), ([2], 1, 9, [2]))
def closest(arr, k, x):
    lo, hi = 0, len(arr) - k
    while lo < hi:
        mid = (lo + hi) // 2
        if x - arr[mid] > arr[mid + k] - x:
            lo = mid + 1
        else:
            hi = mid
    return arr[lo:lo + k]


@lc("kth-largest-element-in-an-array", "Size-k heap",
    ([3, 2, 1, 5, 6, 4], 2, 5), ([-1], 1, -1), ([3, 3, 1], 2, 3))
def kth_largest(nums, k):
    from heapq import nlargest
    return nlargest(k, nums)[-1]


@lc("kth-smallest-element-in-a-sorted-matrix", "Merge sorted rows",
    ([[1, 5], [3, 8]], 3, 5), ([[-1]], 1, -1), ([[2, 2], [2, 3]], 2, 2))
def kth_smallest(matrix, k):
    from heapq import merge
    from itertools import islice
    return next(islice(merge(*matrix), k - 1, k))


@lc("k-closest-points-to-origin", "Squared distance",
    ([[1, 3], [-2, 2]], 1, [[-2, 2]]), ([[0, 0]], 1, [[0, 0]]))
def nearest(points, k):
    from heapq import nsmallest
    return nsmallest(k, points, key=lambda p: p[0] ** 2 + p[1] ** 2)


@lc("minimize-maximum-of-array", "Prefix lower bound",
    ([3, 7, 1, 6], 5), ([10, 1], 10), ([0], 0))
def minimize(nums):
    from itertools import accumulate
    return max((s + i - 1) // i for i, s in enumerate(accumulate(nums), 1))


@lc("find-right-interval", "Binary search on starts",
    ([[3, 4], [2, 3], [1, 2]], [-1, 0, 1]), ([[1, 1]], [0]))
def right_intervals(intervals):
    from bisect import bisect_left
    starts = sorted((a, i) for i, (a, b) in enumerate(intervals))
    starts.append((float("inf"), -1))
    return [starts[bisect_left(starts, (b,))][1] for a, b in intervals]


@lc("non-overlapping-intervals", "Earliest finish",
    ([[1, 2], [2, 3], [1, 3]], 1), ([[1, 2]], 0), ([[0, 2], [0, 2]], 1))
def remove_overlaps(intervals):
    end, removed = float("-inf"), 0
    for a, b in sorted(intervals, key=lambda p: p[1]):
        if a < end:
            removed += 1
        else:
            end = b
    return removed


@lc("minimum-number-of-arrows-to-burst-balloons", "Interval stabbing",
    ([[10, 16], [2, 8], [1, 6], [7, 12]], 2), ([[1, 2], [2, 3]], 1))
def arrows(points):
    last, count = float("-inf"), 0
    for left, right in sorted(points, key=lambda p: p[1]):
        if left > last:
            last = right
            count += 1
    return count


@lc("insert-interval", "Merge a sorted sequence",
    ([[1, 3], [6, 9]], [2, 5], [[1, 5], [6, 9]]), ([], [1, 2], [[1, 2]]))
def insert(intervals, new):
    before, after = [], []
    a, b = new
    for x, y in intervals:
        if y < a:
            before.append([x, y])
        elif x > b:
            after.append([x, y])
        else:
            a, b = min(a, x), max(b, y)
    return before + [[a, b]] + after


@lc("interval-list-intersections", "Two pointers",
    ([[0, 2], [5, 9]], [[1, 5]], [[1, 2], [5, 5]]), ([], [[1, 2]], []))
def intersections(a, b):
    i = j = 0
    result = []
    while i < len(a) and j < len(b):
        lo = max(a[i][0], b[j][0])
        hi = min(a[i][1], b[j][1])
        if lo <= hi:
            result.append([lo, hi])
        if a[i][1] < b[j][1]:
            i += 1
        else:
            j += 1
    return result


@lc("car-pooling", "Difference events",
    ([[2, 1, 5], [3, 3, 7]], 4, False), ([[3, 1, 2], [3, 2, 3]], 3, True))
def car_pool(trips, capacity):
    from itertools import accumulate
    events = [0] * 1001
    for n, start, end in trips:
        events[start] += n
        events[end] -= n
    return max(accumulate(events)) <= capacity


@lc("corporate-flight-bookings", "Difference array",
    ([[1, 2, 10], [2, 3, 20]], 3, [10, 30, 20]), ([[1, 1, 5]], 1, [5]))
def bookings(records, n):
    from itertools import accumulate
    delta = [0] * (n + 1)
    for start, end, seats in records:
        delta[start - 1] += seats
        delta[end] -= seats
    return list(accumulate(delta[:-1]))


@lc("minimum-number-of-groups-to-divide-intervals", "Sweep line",
    ([[1, 2], [2, 3], [5, 6]], 2), ([[1, 1]], 1), ([[1, 2], [3, 4]], 1))
def groups(intervals):
    events = [(x, 1) for x, y in intervals] + [(y + 1, -1) for x, y in intervals]
    active = best = 0
    for _, delta in sorted(events):
        active += delta
        best = max(best, active)
    return best


@lc("two-sum-ii-input-array-is-sorted", "Two pointers",
    ([2, 7, 11, 15], 9, [1, 2]), ([-1, 0], -1, [1, 2]))
def pair(nums, target):
    i, j = 0, len(nums) - 1
    while i < j:
        s = nums[i] + nums[j]
        if s == target:
            return [i + 1, j + 1]
        if s < target:
            i += 1
        else:
            j -= 1


@lc("3sum-closest", "Sorted two pointers", ([-1, 2, 1, -4], 1, 2), ([0, 0, 0], 1, 0))
def closest_sum(nums, target):
    nums.sort()
    best = sum(nums[:3])
    for i in range(len(nums) - 2):
        a, b = i + 1, len(nums) - 1
        while a < b:
            s = nums[i] + nums[a] + nums[b]
            if abs(s - target) < abs(best - target):
                best = s
            if s < target:
                a += 1
            else:
                b -= 1
    return best


@lc("4sum-ii", "Meet in the middle",
    ([1, 2], [-2, -1], [-1, 2], [0, 2], 2), ([0], [0], [0], [0], 1))
def quadruples(a, b, c, d):
    from collections import Counter
    pairs = Counter(x + y for x in a for y in b)
    return sum(pairs[-x - y] for x in c for y in d)


@lc("valid-triangle-number", "Largest side sweep",
    ([2, 2, 3, 4], 3), ([0, 1, 1], 0), ([3, 3, 3], 1))
def triangles(nums):
    nums.sort()
    count = 0
    for k in range(2, len(nums)):
        i, j = 0, k - 1
        while i < j:
            if nums[i] + nums[j] > nums[k]:
                count += j - i
                j -= 1
            else:
                i += 1
    return count


@lc("magnetic-force-between-two-balls", "Maximum feasible spacing",
    ([1, 2, 3, 4, 7], 3, 3), ([2, 9], 2, 7))
def spacing(positions, m):
    positions.sort()
    lo, hi = 1, positions[-1] - positions[0]
    while lo < hi:
        gap = (lo + hi + 1) // 2
        used, last = 1, positions[0]
        for x in positions[1:]:
            if x - last >= gap:
                used += 1
                last = x
        if used >= m:
            lo = gap
        else:
            hi = gap - 1
    return lo


@lc("minimum-limit-of-balls-in-a-bag", "Binary search on penalty",
    ([9], 2, 3), ([2, 4, 8, 2], 4, 2), ([1], 1, 1))
def penalty(nums, operations):
    lo, hi = 1, max(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if sum((x - 1) // mid for x in nums) <= operations:
            hi = mid
        else:
            lo = mid + 1
    return lo
