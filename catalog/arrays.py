from . import lc


@lc("product-of-array-except-self", "Prefix and suffix products",
    ([1, 2, 3, 4], [24, 12, 8, 6]), ([0, 2, 0], [0, 0, 0]), ([-1, 0], [0, -1]))
def product_except_self(nums):
    result = [1] * len(nums)
    left = right = 1
    for i, value in enumerate(nums):
        result[i] *= left
        result[~i] *= right
        left *= value
        right *= nums[~i]
    return result


@lc("container-with-most-water", "Two pointers",
    ([1, 8, 6, 2, 5, 4, 8, 3, 7], 49), ([0, 2], 0), ([5, 5], 5))
def max_area(height):
    i, j, best = 0, len(height) - 1, 0
    while i < j:
        best = max(best, min(height[i], height[j]) * (j - i))
        if height[i] < height[j]:
            i += 1
        else:
            j -= 1
    return best


@lc("subarray-sum-equals-k", "Prefix counts",
    ([1, 1, 1], 2, 2), ([0, 0, 0], 0, 6), ([1, -1, 0], 0, 3))
def count_subarrays(nums, k):
    counts = {0: 1}
    total = answer = 0
    for x in nums:
        total += x
        answer += counts.get(total - k, 0)
        counts[total] = counts.get(total, 0) + 1
    return answer


@lc("longest-consecutive-sequence", "Hash set",
    ([100, 4, 200, 1, 3, 2], 4), ([], 0), ([2, 2, 1], 2))
def longest_run(nums):
    values = set(nums)
    best = 0
    for start in values:
        if start - 1 not in values:
            end = start + 1
            while end in values:
                end += 1
            best = max(best, end - start)
    return best


@lc("maximum-subarray", "Kadane's algorithm",
    ([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6), ([-3, -2], -2), ([0], 0))
def max_subarray(nums):
    best = ending = nums[0]
    for x in nums[1:]:
        ending = max(x, x + ending)
        best = max(best, ending)
    return best


@lc("maximum-product-subarray", "Extremes ending at each position",
    ([2, 3, -2, 4], 6), ([-2, 0, -1], 0), ([-2, 3, -4], 24))
def max_product(nums):
    low = high = best = nums[0]
    for x in nums[1:]:
        candidates = x, low * x, high * x
        low, high = min(candidates), max(candidates)
        best = max(best, high)
    return best


@lc("rotate-array", "Return the rotated array",
    ([1, 2, 3], 4, [3, 1, 2]), ([5], 0, [5]), ([4, 5], 2, [4, 5]))
def rotate(nums, k):
    k %= len(nums)
    nums[:] = nums[-k:] + nums[:-k]
    return nums


@lc("find-the-duplicate-number", "Floyd cycle detection",
    ([1, 3, 4, 2, 2], 2), ([1, 1], 1), ([3, 3, 3, 3], 3))
def find_duplicate(nums):
    slow = fast = 0
    while True:
        slow, fast = nums[slow], nums[nums[fast]]
        if slow == fast:
            break
    slow = 0
    while slow != fast:
        slow, fast = nums[slow], nums[fast]
    return slow


@lc("minimum-size-subarray-sum", "Sliding window",
    (7, [2, 3, 1, 2, 4, 3], 2), (10, [4], 0), (3, [3], 1))
def min_length(target, nums):
    best = len(nums) + 1
    left = total = 0
    for right, x in enumerate(nums):
        total += x
        while total >= target:
            best = min(best, right - left + 1)
            total -= nums[left]
            left += 1
    return best if best <= len(nums) else 0


@lc("subarray-product-less-than-k", "Sliding product",
    ([10, 5, 2, 6], 100, 8), ([1], 1, 0), ([2, 2], 5, 3))
def count_products(nums, k):
    if k <= 1:
        return 0
    left = count = 0
    product = 1
    for right, x in enumerate(nums):
        product *= x
        while product >= k:
            product //= nums[left]
            left += 1
        count += right - left + 1
    return count


@lc("top-k-frequent-elements", "Frequency table",
    ([1, 1, 1, 2, 2, 3], 2, [1, 2]), ([-1], 1, [-1]))
def most_frequent(nums, k):
    from collections import Counter
    return [x for x, _ in Counter(nums).most_common(k)]


@lc("majority-element-ii", "Two-candidate voting",
    ([3, 2, 3], [3]), ([2, 1], [1, 2]), ([1, 2, 3], []))
def majorities(nums):
    a = b = None
    x = y = 0
    for n in nums:
        if n == a:
            x += 1
        elif n == b:
            y += 1
        elif not x:
            a, x = n, 1
        elif not y:
            b, y = n, 1
        else:
            x -= 1
            y -= 1
    return sorted(v for v in (a, b) if nums.count(v) > len(nums) // 3)


@lc("continuous-subarray-sum", "First occurrence of each remainder",
    ([23, 2, 4, 6, 7], 6, True), ([1, 0], 2, False), ([0, 0], 3, True))
def has_multiple(nums, k):
    first = {0: -1}
    total = 0
    for i, x in enumerate(nums):
        total = (total + x) % k
        if i - first.setdefault(total, i) >= 2:
            return True
    return False


@lc("contiguous-array", "Balanced prefix counts",
    ([0, 1, 1, 0], 4), ([1], 0), ([0, 1, 0], 2))
def balanced_length(nums):
    first = {0: -1}
    balance = best = 0
    for i, bit in enumerate(nums):
        balance += 2 * bit - 1
        best = max(best, i - first.setdefault(balance, i))
    return best


@lc("subarray-sums-divisible-by-k", "Remainder pairs",
    ([4, 5, 0, -2, -3, 1], 5, 7), ([1], 2, 0), ([0, 0], 3, 3))
def divisible_subarrays(nums, k):
    from collections import Counter
    from itertools import accumulate
    counts = Counter(x % k for x in accumulate(nums, initial=0))
    return sum(n * (n - 1) // 2 for n in counts.values())


@lc("max-consecutive-ones-iii", "Window with a zero budget",
    ([1, 0, 1, 0, 1], 1, 3), ([0], 0, 0), ([0, 0], 2, 2))
def longest_ones(nums, k):
    left = 0
    for bit in nums:
        k -= 1 - bit
        if k < 0:
            k += 1 - nums[left]
            left += 1
    return len(nums) - left


@lc("fruit-into-baskets", "At most two types",
    ([1, 2, 1], 3), ([0, 1, 2, 2], 3), ([1], 1))
def total_fruit(fruits):
    last = {}
    left = best = 0
    for i, fruit in enumerate(fruits):
        last[fruit] = i
        if len(last) > 2:
            left = last.pop(min(last, key=last.get)) + 1
        best = max(best, i - left + 1)
    return best


@lc("minimum-operations-to-reduce-x-to-zero", "Longest retained subarray",
    ([1, 1, 4, 2, 3], 5, 2), ([3], 3, 1), ([4, 5], 1, -1))
def min_operations(nums, x):
    target = sum(nums) - x
    seen = {0: -1}
    total, best = 0, -1
    for i, val in enumerate(nums):
        total += val
        seen[total] = i
        if total - target in seen:
            best = max(best, i - seen[total - target])
    return len(nums) - best if best >= 0 else -1


@lc("maximum-points-you-can-obtain-from-cards", "Complement window",
    ([1, 2, 3, 4, 5, 6, 1], 3, 12), ([9], 1, 9), ([8, 1, 7], 2, 15))
def max_points(cards, k):
    score = best = sum(cards[:k])
    for i in range(1, k + 1):
        score += cards[-i] - cards[k - i]
        best = max(best, score)
    return best


@lc("k-radius-subarray-averages", "Prefix sums",
    ([2, 4, 6, 9], 1, [-1, 4, 6, -1]), ([5], 0, [5]), ([8], 2, [-1]))
def averages(nums, k):
    from itertools import accumulate
    sums = list(accumulate(nums, initial=0))
    result = [-1] * len(nums)
    for i in range(k, len(nums) - k):
        result[i] = (sums[i + k + 1] - sums[i - k]) // (2 * k + 1)
    return result


@lc("minimum-swaps-to-group-all-1s-together-ii", "Circular window",
    ([0, 1, 0, 1, 1, 0, 0], 1), ([1, 0, 1], 0), ([0], 0))
def min_swaps(nums):
    k = sum(nums)
    current = best = sum(nums[:k])
    for i in range(len(nums)):
        current += nums[(i + k) % len(nums)] - nums[i]
        best = max(best, current)
    return k - best


@lc("number-of-smooth-descent-periods-of-a-stock", "Run lengths",
    ([3, 2, 1, 4], 7), ([1], 1), ([9, 9], 2))
def descent_periods(prices):
    run = total = 0
    for i, x in enumerate(prices):
        run = run + 1 if i and prices[i - 1] == x + 1 else 1
        total += run
    return total


@lc("count-number-of-nice-subarrays", "Odd prefix counts",
    ([1, 1, 2, 1, 1], 3, 2), ([2, 4], 1, 0), ([2, 1, 4], 1, 4))
def nice_subarrays(nums, k):
    counts = {0: 1}
    total = odds = 0
    for x in nums:
        odds += x % 2
        total += counts.get(odds - k, 0)
        counts[odds] = counts.get(odds, 0) + 1
    return total


@lc("binary-subarrays-with-sum", "Prefix counts",
    ([1, 0, 1, 0, 1], 2, 4), ([0, 0], 0, 3), ([1], 0, 0))
def count_binary(nums, goal):
    counts = [0] * (len(nums) + 1)
    counts[0] = 1
    ones = result = 0
    for x in nums:
        ones += x
        if ones >= goal:
            result += counts[ones - goal]
        counts[ones] += 1
    return result


@lc("sum-of-absolute-differences-in-a-sorted-array", "Left and right sums",
    ([2, 3, 5], [4, 3, 5]), ([2, 2], [0, 0]))
def differences(nums):
    left, right = 0, sum(nums)
    result = []
    for i, x in enumerate(nums):
        right -= x
        result.append(i * x - left + right - (len(nums) - i - 1) * x)
        left += x
    return result


@lc("number-of-zero-filled-subarrays", "Run lengths",
    ([0, 0, 1, 0], 4), ([1], 0), ([0, 0, 0], 6))
def zero_subarrays(nums):
    run = total = 0
    for x in nums:
        run = 0 if x else run + 1
        total += run
    return total


@lc("gas-station", "Greedy restart",
    ([1, 2, 3, 4, 5], [3, 4, 5, 1, 2], 3), ([1], [2], -1), ([1], [1], 0))
def start_station(gas, cost):
    if sum(gas) < sum(cost):
        return -1
    tank = start = 0
    for i, (gain, expense) in enumerate(zip(gas, cost)):
        tank += gain - expense
        if tank < 0:
            tank, start = 0, i + 1
    return start


@lc("jump-game", "Reachable prefix",
    ([2, 3, 1, 1, 4], True), ([3, 2, 1, 0, 4], False), ([0], True))
def can_jump(nums):
    far = 0
    for i, x in enumerate(nums):
        if i > far:
            return False
        far = max(far, i + x)
    return True


@lc("jump-game-ii", "Greedy breadth-first layers",
    ([2, 3, 1, 1, 4], 2), ([0], 0), ([1, 1, 1], 2))
def min_jumps(nums):
    jumps = end = far = 0
    for i, x in enumerate(nums[:-1]):
        far = max(far, i + x)
        if i == end:
            jumps += 1
            end = far
    return jumps


@lc("increasing-triplet-subsequence", "Smallest tails",
    ([2, 1, 5, 0, 4, 6], True), ([1, 1, 2], False), ([5], False))
def increasing_triplet(nums):
    first = second = float("inf")
    for x in nums:
        if x <= first:
            first = x
        elif x <= second:
            second = x
        else:
            return True
    return False


@lc("maximum-sum-circular-subarray", "Two Kadane passes",
    ([5, -3, 5], 10), ([-3, -2], -2), ([1], 1))
def max_circular(nums):
    def best(values):
        high = current = values[0]
        for x in values[1:]:
            current = max(x, x + current)
            high = max(high, current)
        return high
    ordinary = best(nums)
    return ordinary if ordinary < 0 else max(ordinary, sum(nums) + best([-x for x in nums]))


@lc("find-all-duplicates-in-an-array", "Sign marking",
    ([4, 3, 2, 7, 8, 2, 3, 1], [2, 3]), ([1], []), ([1, 1], [1]))
def duplicates(nums):
    answer = []
    for x in nums:
        i = abs(x) - 1
        if nums[i] < 0:
            answer.append(i + 1)
        nums[i] = -nums[i]
    return answer
