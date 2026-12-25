from . import lc


@lc("longest-substring-without-repeating-characters", "Sliding window",
    ("abcabcbb", 3), ("", 0), ("abba", 2))
def longest_unique(s):
    last = {}
    start = best = 0
    for i, c in enumerate(s):
        start = max(start, last.get(c, -1) + 1)
        last[c] = i
        best = max(best, i - start + 1)
    return best


@lc("group-anagrams", "Sorted signature",
    (["eat", "tea", "bat"], [["eat", "tea"], ["bat"]]), ([""], [[""]]))
def anagrams(words):
    groups = {}
    for word in words:
        groups.setdefault(tuple(sorted(word)), []).append(word)
    return list(groups.values())


@lc("longest-palindromic-substring", "Expand around centers",
    ("babad", "bab"), ("cbbd", "bb"), ("x", "x"))
def palindrome(s):
    best = ""
    for i in range(len(s)):
        for j in (i, i + 1):
            left, right = i, j
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            if right - left - 1 > len(best):
                best = s[left + 1:right]
    return best


@lc("palindromic-substrings", "Odd and even centers",
    ("aaa", 6), ("abc", 3), ("abba", 6))
def count_palindromes(s):
    count = 0
    for center in range(2 * len(s) - 1):
        i, j = center // 2, (center + 1) // 2
        while i >= 0 and j < len(s) and s[i] == s[j]:
            count += 1
            i -= 1
            j += 1
    return count


@lc("zigzag-conversion", "Row simulation",
    ("PAYPALISHIRING", 3, "PAHNAPLSIIGYIR"), ("abc", 1, "abc"), ("a", 5, "a"))
def zigzag(s, rows):
    if rows == 1:
        return s
    lines = [[] for _ in range(rows)]
    cycle = 2 * (rows - 1)
    for i, c in enumerate(s):
        row = min(i % cycle, cycle - i % cycle)
        lines[row].append(c)
    return "".join(map("".join, lines))


@lc("integer-to-roman", "Greedy place values",
    (1994, "MCMXCIV"), (1, "I"), (3999, "MMMCMXCIX"))
def roman(n):
    out = ""
    for value, symbol in [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
                          (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
                          (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]:
        count, n = divmod(n, value)
        out += symbol * count
    return out


@lc("reverse-words-in-a-string", "Tokenization",
    ("  a good   example ", "example good a"), ("one", "one"))
def reverse_words(s):
    return " ".join(reversed(s.split()))


@lc("simplify-path", "Directory stack",
    ("/a/./b/../../c/", "/c"), ("/../", "/"), ("//.../x", "/.../x"))
def simplify(path):
    stack = []
    for name in path.split("/"):
        if name == "..":
            if stack:
                stack.pop()
        elif name not in ("", "."):
            stack.append(name)
    return "/" + "/".join(stack)


@lc("decode-string", "Nested stack",
    ("3[a2[c]]", "accaccacc"), ("10[z]", "zzzzzzzzzz"), ("abc", "abc"))
def decode(s):
    stack = []
    times, text = 0, ""
    for c in s:
        if c.isdigit():
            times = times * 10 + int(c)
        elif c == "[":
            stack.append((text, times))
            text, times = "", 0
        elif c == "]":
            before, repeat = stack.pop()
            text = before + repeat * text
        else:
            text += c
    return text


@lc("remove-k-digits", "Monotonic stack",
    ("1432219", 3, "1219"), ("10200", 1, "200"), ("10", 2, "0"))
def smallest(num, k):
    stack = []
    for digit in num:
        while stack and k and stack[-1] > digit:
            stack.pop()
            k -= 1
        stack.append(digit)
    return "".join(stack[:len(stack) - k]).lstrip("0") or "0"


@lc("remove-duplicate-letters", "Monotonic stack and last positions",
    ("cbacdcbc", "acdb"), ("aaaa", "a"), ("bcabc", "abc"))
def unique_letters(s):
    last = {c: i for i, c in enumerate(s)}
    stack = []
    for i, c in enumerate(s):
        if c not in stack:
            while stack and stack[-1] > c and last[stack[-1]] > i:
                stack.pop()
            stack.append(c)
    return "".join(stack)


@lc("partition-labels", "Interval boundaries",
    ("ababcbacadefegdehijhklij", [9, 7, 8]), ("aa", [2]), ("ab", [1, 1]))
def partition_lengths(s):
    last = {c: i for i, c in enumerate(s)}
    lengths = []
    start = end = 0
    for i, c in enumerate(s):
        end = max(end, last[c])
        if i == end:
            lengths.append(end - start + 1)
            start = end + 1
    return lengths


@lc("longest-repeating-character-replacement", "Sliding window",
    ("AABABBA", 1, 4), ("A", 0, 1), ("ABAB", 2, 4))
def replacement(s, k):
    counts = {}
    left = peak = 0
    for i, c in enumerate(s):
        counts[c] = counts.get(c, 0) + 1
        peak = max(peak, counts[c])
        if i - left + 1 > peak + k:
            counts[s[left]] -= 1
            left += 1
    return len(s) - left


@lc("find-all-anagrams-in-a-string", "Fixed window",
    ("cbaebabacd", "abc", [0, 6]), ("aa", "aaa", []), ("aaa", "aa", [0, 1]))
def positions(s, pattern):
    from collections import Counter
    need, have = Counter(pattern), Counter()
    result = []
    for i, c in enumerate(s):
        have[c] += 1
        if i >= len(pattern):
            have[s[i - len(pattern)]] -= 1
        if have == need:
            result.append(i + 1 - len(pattern))
    return result


@lc("permutation-in-string", "Frequency deficit",
    ("ab", "eidbaooo", True), ("ab", "eidboaoo", False), ("aa", "a", False))
def contains_permutation(pattern, s):
    from collections import Counter
    need = Counter(pattern)
    missing = len(pattern)
    for i, c in enumerate(s):
        missing -= need[c] > 0
        need[c] -= 1
        if i >= len(pattern):
            old = s[i - len(pattern)]
            need[old] += 1
            missing += need[old] > 0
        if not missing:
            return True
    return False


@lc("number-of-substrings-containing-all-three-characters", "Last seen positions",
    ("abcabc", 10), ("aaacb", 3), ("aaa", 0))
def substrings(s):
    last = dict.fromkeys("abc", -1)
    total = 0
    for i, c in enumerate(s):
        last[c] = i
        total += 1 + min(last.values())
    return total


@lc("minimum-add-to-make-parentheses-valid", "Balance",
    ("()))((", 4), ("()", 0), (")", 1))
def additions(s):
    opens = need = 0
    for c in s:
        if c == "(":
            opens += 1
        elif opens:
            opens -= 1
        else:
            need += 1
    return opens + need


@lc("valid-parenthesis-string", "Interval of feasible balances",
    ("(*))", True), ("*(", False), ("*", True))
def valid(s):
    low = high = 0
    for c in s:
        low = max(0, low + (1 if c == "(" else -1))
        high += -1 if c == ")" else 1
        if high < 0:
            return False
    return low == 0


@lc("minimum-remove-to-make-valid-parentheses", "Index stack",
    ("lee(t(c)o)de)", "lee(t(c)o)de"), ("))((", ""), ("a)b(c)d", "ab(c)d"))
def remove_invalid(s):
    chars = list(s)
    stack = []
    for i, c in enumerate(s):
        if c == "(":
            stack.append(i)
        elif c == ")":
            if stack:
                stack.pop()
            else:
                chars[i] = ""
    for i in stack:
        chars[i] = ""
    return "".join(chars)


@lc("score-of-parentheses", "Depth of primitive pairs",
    ("(()(()))", 6), ("()", 1), ("()()", 2))
def score(s):
    depth = total = 0
    for i, c in enumerate(s):
        depth += 1 if c == "(" else -1
        if c == ")" and s[i - 1] == "(":
            total += 1 << depth
    return total


@lc("custom-sort-string", "Counting sort",
    ("cba", "abcd", "cbad"), ("xyz", "aa", "aa"), ("abc", "bbaa", "aabb"))
def custom_sort(order, s):
    from collections import Counter
    count = Counter(s)
    first = "".join(c * count.pop(c, 0) for c in order)
    return first + "".join(count.elements())


@lc("sort-characters-by-frequency", "Frequency table",
    ("tree", "eetr"), ("a", "a"), ("bbcc", "bbcc"))
def frequency_sort(s):
    from collections import Counter
    return "".join(c * n for c, n in Counter(s).most_common())


@lc("determine-if-two-strings-are-close", "Frequency multiset",
    ("cabbba", "abbccc", True), ("a", "aa", False), ("a", "b", False))
def close(a, b):
    from collections import Counter
    x, y = Counter(a), Counter(b)
    return x.keys() == y.keys() and sorted(x.values()) == sorted(y.values())


@lc("minimum-deletions-to-make-character-frequencies-unique", "Greedy counts",
    ("aaabbbcc", 2), ("abc", 2), ("aaab", 0))
def min_deletions(s):
    from collections import Counter
    limit = len(s)
    kept = 0
    for count in sorted(Counter(s).values(), reverse=True):
        current = min(limit, count)
        kept += current
        limit = max(0, current - 1)
    return len(s) - kept


@lc("compare-version-numbers", "Zero padding",
    ("1.01", "1.001", 0), ("1", "1.0.1", -1), ("10", "2", 1))
def compare(a, b):
    from itertools import zip_longest
    for x, y in zip_longest(map(int, a.split(".")), map(int, b.split(".")), fillvalue=0):
        if x != y:
            return 1 if x > y else -1
    return 0


@lc("multiply-strings", "Long multiplication",
    ("123", "456", "56088"), ("0", "78", "0"), ("99", "99", "9801"))
def multiply(a, b):
    digits = [0] * (len(a) + len(b))
    for i, x in enumerate(reversed(a)):
        for j, y in enumerate(reversed(b)):
            digits[i + j] += int(x) * int(y)
    for i in range(len(digits) - 1):
        carry, digits[i] = divmod(digits[i], 10)
        digits[i + 1] += carry
    return "".join(map(str, reversed(digits))).lstrip("0") or "0"


@lc("string-to-integer-atoi", "Clamped decimal parsing",
    ("  -42x", -42), ("+abc", 0), ("91283472332", 2147483647))
def atoi(s):
    s = s.lstrip(" ")
    sign = -1 if s.startswith("-") else 1
    value = 0
    for c in s[int(s.startswith(("+", "-"))):]:
        if not "0" <= c <= "9":
            break
        value = min(2**31, value * 10 + int(c))
    return min(sign * value, 2**31 - 1)


@lc("count-and-say", "Run length encoding",
    (4, "1211"), (1, "1"), (6, "312211"))
def count_and_say(n):
    from itertools import groupby
    s = "1"
    for _ in range(n - 1):
        s = "".join(str(len(list(group))) + c for c, group in groupby(s))
    return s


@lc("removing-stars-from-a-string", "Stack",
    ("leet**cod*e", "lecoe"), ("ab**", ""), ("z", "z"))
def remove_stars(s):
    stack = []
    for c in s:
        if c == "*":
            stack.pop()
        else:
            stack.append(c)
    return "".join(stack)


@lc("remove-all-adjacent-duplicates-in-string-ii", "Run stack",
    ("deeedbbcccbdaa", 3, "aa"), ("aa", 2, ""), ("abb", 3, "abb"))
def reduce_runs(s, k):
    stack = []
    for c in s:
        if stack and stack[-1][0] == c:
            stack[-1][1] += 1
        else:
            stack.append([c, 1])
        if stack[-1][1] == k:
            stack.pop()
    return "".join(c * n for c, n in stack)


@lc("find-the-longest-substring-containing-vowels-in-even-counts", "Prefix parity",
    ("eleetminicoworoep", 13), ("a", 0), ("bcb", 3))
def even_vowels(s):
    first = {0: -1}
    mask = best = 0
    for i, c in enumerate(s):
        if c in "aeiou":
            mask ^= 1 << "aeiou".index(c)
        best = max(best, i - first.setdefault(mask, i))
    return best


@lc("minimum-length-of-string-after-deleting-similar-ends", "Two pointers",
    ("cabaabac", 0), ("ca", 2), ("a", 1))
def remaining(s):
    left, right = 0, len(s) - 1
    while left < right and s[left] == s[right]:
        c = s[left]
        while left <= right and s[left] == c:
            left += 1
        while left <= right and s[right] == c:
            right -= 1
    return right - left + 1
