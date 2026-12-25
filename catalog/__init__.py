"""The last item of each test tuple is the expected return value."""
from collections import deque
from dataclasses import dataclass
from itertools import zip_longest
from typing import Callable


@dataclass(frozen=True)
class Problem:
    key: str
    title: str
    url: str
    difficulty: str
    topic: str
    cases: tuple
    solve: Callable


_registered = {}


def register(key, title, url, difficulty, topic, cases):
    def add(fn):
        if key in _registered:
            raise ValueError(f"Duplicate problem: {key}")
        _registered[key] = Problem(key, title, url, difficulty, topic, cases, fn)
        return fn
    return add


def lc(slug, topic, *cases, difficulty="Medium"):
    return register("leetcode-" + slug, slug.replace("-", " ").title(),
                    f"https://leetcode.com/problems/{slug}/", difficulty, topic, cases)


def hard(slug, topic, *cases):
    return lc(slug, topic, *cases, difficulty="Hard")


def at(task, title, topic, *cases):
    contest, letter = task.split("_")
    return register("atcoder-" + task, title,
                    f"https://atcoder.jp/contests/{contest}/tasks/{task}",
                    f"{contest.upper()} {letter.upper()}", topic, cases)


def cf(code, title, topic, *cases):
    return register("codeforces-" + code.lower(), title,
                    f"https://codeforces.com/problemset/problem/{code[:-1]}/{code[-1]}",
                    code, topic, cases)


def curriculum():
    # Registration order within each file is the teaching order.
    from . import arrays, strings, dynamic, traversal, search, numbers
    from . import advanced, challenges, atcoder, codeforces

    def interleave(*modules):
        tracks = [[p for p in _registered.values() if p.solve.__module__ == m.__name__]
                  for m in modules]
        return deque(p for row in zip_longest(*tracks) for p in row if p)

    medium = interleave(arrays, traversal, dynamic, strings, search, numbers)
    difficult = interleave(advanced, challenges)
    at_tasks = interleave(atcoder)
    cf_tasks = interleave(codeforces)
    block = 0
    while medium or difficult or at_tasks or cf_tasks:
        # Introduce Hards once every three blocks, then every block, then twice
        # in every third block. An extra Medium every ten blocks evens out the mix.
        first = difficult if block >= 42 and block % 3 == 0 else medium
        last = difficult if block >= 18 or block % 3 == 0 else medium
        for track in (medium, at_tasks, first, cf_tasks, medium, last):
            if track:
                yield track.popleft()
        block += 1
        if block % 10 == 0 and medium:
            yield medium.popleft()


problems = {p.key: p for p in curriculum()}
if problems.keys() != _registered.keys():
    raise ValueError("Curriculum is missing registered problems.")
