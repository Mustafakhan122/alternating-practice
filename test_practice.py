import base64
from contextlib import redirect_stdout
import datetime as dt
import io
import itertools
from pathlib import Path
import random
import tempfile
import unittest
from unittest.mock import patch

from catalog import problems
from daily import run
from practice import pick, render
from prepare import FILES, ROOT, prepare


class PreparationTests(unittest.TestCase):
    def test_packaging_and_protection(self):
        base = "https://github.com/student/git-streak"
        repo = dict(owner={"type": "User"}, fork=False, archived=False, disabled=False,
                    private=True, permissions={"admin": True, "push": True})
        host = dict(repo, full_name="student/git-streak", id=10, html_url=base,
                    ssh_url="git@github.com:student/git-streak.git")
        target = dict(repo, full_name="student/competitive_pr", id=20)
        data = {"user": {"login": "student"}, "repos/student/git-streak": host,
                "repos/student/competitive_pr": target}
        def git(command, **kwargs):
            return base + ".git" if command[1] == "remote" else ""
        with tempfile.TemporaryDirectory() as tmp, patch("prepare.github", data.__getitem__), \
                patch("prepare.subprocess.check_output", git), redirect_stdout(io.StringIO()):
            clone = Path(tmp)
            (clone / ".git").mkdir()
            workflow = clone / ".github/workflows/streak.yml"
            workflow.parent.mkdir(parents=True)
            workflow.write_text("unrelated")
            with self.assertRaises(ValueError):
                prepare(clone)
            self.assertEqual(workflow.read_text(), "unrelated")
            workflow.write_text("# Managed by github-streak v2\n")
            prepare(clone)
            prepare(clone)
            runner = clone / ".github/practice"
            self.assertEqual(workflow.read_bytes(), (ROOT / "streak.yml").read_bytes())
            copied = {p.relative_to(runner).as_posix() for p in runner.rglob("*") if p.is_file()}
            self.assertEqual(copied, {"config.json", *FILES})
            for name in FILES:
                self.assertEqual((ROOT / name).read_bytes(), (runner / name).read_bytes())


class PracticeTests(unittest.TestCase):
    def test_full_year(self):
        self.assertGreaterEqual(len(problems), 365)
        paths = []
        seen = set()
        hard_counts = [0, 0, 0]
        for i in range(len(problems)):
            day = dt.date(2027, 1, 1) + dt.timedelta(days=i)
            problem, review = pick(paths)
            self.assertFalse(review)
            self.assertNotIn(problem.key, seen)
            seen.add(problem.key)
            hard_counts[3*i // len(problems)] += problem.difficulty == "Hard"
            paths.append(f"solutions/automatic/{day}/{problem.key}.py")
        self.assertTrue(0 < hard_counts[0] < hard_counts[1] < hard_counts[2])
        first, second = list(problems.values())[:2]
        self.assertEqual(pick(paths), (first, True))
        self.assertIn("# Review:", render(first, review=True))
        paths.append(f"solutions/automatic/{day + dt.timedelta(days=1)}/{first.key}.py")
        self.assertEqual(pick(paths), (second, True))

    def test_standalone_programs(self):
        self.assertEqual(len({p.url for p in problems.values()}), len(problems))
        for p in problems.values():
            with self.subTest(problem=p.key):
                self.assertRegex(p.key, r"^(leetcode|codeforces|atcoder)-[a-z0-9_-]+$")
                self.assertRegex(p.url, r"^https://(leetcode\.com/problems/|atcoder\.jp/contests/|codeforces\.com/problemset/problem/)")
                code = render(p)
                self.assertIn(p.url, code)
                self.assertIn("AI-generated", code)
                output = io.StringIO()
                # Only run the locally bundled code, never files from a user repository.
                with redirect_stdout(output):
                    exec(compile(code, p.key, "exec"), {"__name__": "__main__"})
                self.assertEqual(output.getvalue(), f"Passed {len(p.cases)} cases\n")

    def test_existing_work_and_new_problem(self):
        first, second, third = list(problems.values())[:3]
        slug = first.key.removeprefix("leetcode-")
        self.assertEqual(pick([f"0238-{slug}/solution.py"])[0], second)
        self.assertEqual(pick([f"solutions/{slug}.java"])[0], second)
        self.assertEqual(pick([f"0238-{slug}/README.md"])[0], first)
        paths = [f"solutions/automatic/2027-01-01/{k}.py" for k in problems if k != third.key]
        self.assertEqual(pick(paths), (third, False))

    def test_small_random_inputs(self):
        rng = random.Random(182)
        for _ in range(150):
            a = [rng.randrange(7) for _ in range(rng.randint(1, 9))]
            water = sum(min(max(a[:i+1]), max(a[i:])) - x for i, x in enumerate(a))
            self.assertEqual(problems["leetcode-trapping-rain-water"].solve(a), water)
            area = max((j-i)*min(a[i:j]) for i in range(len(a)) for j in range(i+1, len(a)+1))
            self.assertEqual(problems["leetcode-largest-rectangle-in-histogram"].solve(a), area)
            sums = [sum(a[i:j]) for i in range(len(a)) for j in range(i+1, len(a)+1)]
            self.assertEqual(problems["atcoder-abc130_d"].solve(a, 6), sum(x >= 6 for x in sums))
            ways = sum(sum(a[:i]) == sum(a[i:j]) == sum(a[j:])
                       for i, j in itertools.combinations(range(1, len(a)), 2))
            self.assertEqual(problems["codeforces-466c"].solve(a), ways)


class PublishingTests(unittest.TestCase):
    def setUp(self):
        self.cfg = dict(owner="student", home_id=10, target_id=20, allow_public=False)
        self.day = dt.date(2027, 1, 1)
        self.files = {}
        self.owner = "student"
        self.target_changes = {}
        self.truncated = False
        self.lost_response = False
        self.home_public = False

    def api(self, path, data=None):
        if path == "user":
            return {"login": self.owner}
        if path in {"repos/student/git-streak", "repos/student/competitive_pr"}:
            host = path.endswith("git-streak")
            repo = dict(id=10 if host else 20, full_name=path[6:], owner={"type": "User"},
                        private=not (host and self.home_public), default_branch="main",
                        fork=False, disabled=False, archived=False)
            return repo if host else {**repo, **self.target_changes}
        if path.endswith("/commits?per_page=1"):
            return [{"sha": "head", "commit": {"tree": {"sha": "root"}}}]
        if path.endswith("/git/trees/root?recursive=1"):
            return {"truncated": self.truncated,
                    "tree": [{"type": "blob", "path": p} for p in self.files]}
        prefix = "repos/student/competitive_pr/contents/"
        self.assertTrue(path.startswith(prefix))
        self.assertNotIn("sha", data)
        self.assertEqual(data["branch"], "main")
        name = path[len(prefix):]
        self.assertNotIn(name, self.files)
        self.files[name] = base64.b64decode(data["content"]).decode()
        if self.lost_response:
            raise TimeoutError
        return {"content": {"html_url": "https://github.com/example"}}

    def job(self, preview=False):
        return run(self.cfg, preview=preview, api=self.api, clock=lambda: self.day)

    def test_preview_then_repeat(self):
        self.assertIn("Preview", self.job(preview=True))
        self.assertFalse(self.files)
        self.files["unrelated.py"] = ""
        self.assertIn("passed", self.job())
        self.assertIn("Skipped", self.job())
        self.assertEqual(len(self.files), 2)
        self.day += dt.timedelta(days=1)
        self.assertIn("passed", self.job())
        self.assertEqual(len(self.files), 3)

    def test_lost_response(self):
        self.lost_response = True
        with self.assertRaises(TimeoutError):
            self.job()
        self.assertIn("Skipped", self.job())
        self.assertEqual(len(self.files), 1)

    def test_legacy_job_already_published(self):
        self.files[f"solutions/automatic/{self.day}/old.py"] = ""
        self.assertIn("Skipped", self.job())
        self.assertEqual(len(self.files), 1)

    def test_no_commit_after_failure(self):
        with patch("daily.render", side_effect=ValueError("wrong output")):
            with self.assertRaises(ValueError):
                self.job()
        with self.assertRaises(RuntimeError):
            dates = iter([self.day, self.day + dt.timedelta(days=1)])
            run(self.cfg, preview=False, api=self.api, clock=dates.__next__)
        self.assertFalse(self.files)
        self.assertIn("passed", self.job())

    def test_permissions(self):
        for change in ({"id": 11}, {"private": False}, {"fork": True}, {"archived": True}):
            self.target_changes = change
            with self.assertRaises(RuntimeError):
                self.job()
        self.target_changes = {}
        self.owner = "someone-else"
        with self.assertRaises(RuntimeError):
            self.job()
        self.owner = "student"
        self.home_public = True
        with self.assertRaises(RuntimeError):
            self.job()
        self.home_public = False
        self.truncated = True
        with self.assertRaises(RuntimeError):
            self.job()
        self.assertFalse(self.files)
        self.truncated = False
        self.target_changes = {"private": False}
        self.cfg["allow_public"] = True
        self.assertIn("passed", self.job())


if __name__ == "__main__":
    unittest.main()
