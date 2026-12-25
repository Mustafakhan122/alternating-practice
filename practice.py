"""Select from repository history. All commands here work offline."""
import argparse
import copy
import inspect
import re
from pathlib import PurePosixPath

from catalog import problems


def pick(paths):
    last = {}
    for path in paths:
        file = PurePosixPath(path.lower())
        if file.suffix not in {".py", ".cpp", ".java", ".rs", ".js", ".ts", ".go", ".c", ".cs"}:
            continue
        # LeetHub uses 0001-two-sum/0001-two-sum.py. Older jobs used bare slugs.
        for name in (file.stem, file.parent.name):
            slug = re.sub(r"^\d+-", "", name)
            candidates = (name, "leetcode-" + name, "leetcode-" + slug)
            key = next((k for k in candidates if k in problems), None)
            if key:
                date = file.parent.name if path.startswith("solutions/automatic/") else ""
                last[key] = max(date, last.get(key, ""))
                break
    for key, problem in problems.items():
        if key not in last:
            return problem, False
    return problems[min(problems, key=last.get)], True


def render(problem, review=False):
    if len(problem.cases) < 2:
        raise ValueError("Each solution needs an example and a boundary case.")
    # Extract only the standalone function, without its registration decorator.
    src = inspect.getsource(problem.solve)
    src = src[src.index("\ndef ") + 1:].rstrip()
    stage = "Review" if review else "Practice"
    lines = [f"# {stage}: {problem.title} | {problem.difficulty} | {problem.topic}",
             f"# {problem.url}", "# AI-generated Python. Checked on the cases below; no judge submission.",
             "", src, "", "", "if __name__ == '__main__':", "    cases = ["]
    for case in problem.cases:
        args, expected = case[:-1], case[-1]
        actual = problem.solve(*copy.deepcopy(args))
        if type(actual) is not type(expected) or actual != expected:
            raise ValueError(f"{problem.key}: {args!r} returned {actual!r}, expected {expected!r}")
        lines.append(f"        ({args!r}, {expected!r}),")
    lines.extend(["    ]", "    for args, expected in cases:",
                  f"        result = {problem.solve.__name__}(*args)",
                  "        if type(result) is not type(expected) or result != expected:",
                  "            raise AssertionError((args, result, expected))",
                  "    print('Passed', len(cases), 'cases')", ""])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["list", "test", "show"])
    parser.add_argument("key", nargs="?")
    args = parser.parse_args()
    if args.command == "show":
        if args.key not in problems:
            parser.error("Use list to find a problem key.")
        print(render(problems[args.key]))
    elif args.command == "list":
        for item in problems.values():
            print(item.key, item.difficulty, item.title, item.topic, sep=" | ")
    else:
        total = 0
        for item in problems.values():
            render(item)
            total += len(item.cases)
        print(f"Passed {total} cases across {len(problems)} problems.")


if __name__ == "__main__":
    main()
