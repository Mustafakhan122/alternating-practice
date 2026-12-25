"""Stage the runner in a clean, trusted local clone of the user's private git-streak."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess

from daily import github, verify


ROOT = Path(__file__).resolve().parent
FILES = ("daily.py", "practice.py", "catalog/__init__.py", "catalog/arrays.py",
         "catalog/strings.py", "catalog/dynamic.py", "catalog/traversal.py",
         "catalog/search.py", "catalog/numbers.py", "catalog/atcoder.py",
         "catalog/codeforces.py", "catalog/advanced.py", "catalog/challenges.py")


def prepare(clone, allow_public=False):
    clone = clone.resolve(strict=True)
    if not (clone / ".git").is_dir() or clone == ROOT:
        raise ValueError("Pass the root of a separate git-streak checkout.")
    owner = github("user")["login"]
    host = github(f"repos/{owner}/git-streak")
    target = github(f"repos/{owner}/competitive_pr")
    verify(host, owner, "git-streak", host["id"])
    verify(target, owner, "competitive_pr", target["id"], allow_public)
    if not host["permissions"]["admin"] or not target["permissions"]["push"]:
        raise ValueError("Expected host admin access and target push access.")

    def git(*args):
        return subprocess.check_output(["git", *args], cwd=clone, text=True).strip()

    remote = git("remote", "get-url", "origin").lower()
    if remote.removesuffix(".git") not in {host["html_url"].lower(), host["ssh_url"].lower().removesuffix(".git")}:
        raise ValueError("Checkout origin does not match the private host.")
    if git("status", "--porcelain"):
        raise ValueError("Start from a clean checkout.")
    runner = clone / ".github" / "practice"
    workflow = clone / ".github" / "workflows" / "streak.yml"
    for path in [workflow, runner / "config.json", *(runner / name for name in FILES)]:
        if path.resolve() != path or path.is_symlink():
            raise ValueError("Refusing a linked destination.")
    marker = "# Managed by alternating-practice\n"
    old = workflow.read_text(encoding="utf-8") if workflow.exists() else ""
    if runner.exists() and not old.startswith(marker):
        raise ValueError("An unrelated .github/practice directory exists.")
    if workflow.exists() and not old.startswith((marker, "# Managed by github-streak v2\n")):
        raise ValueError("An unrelated streak.yml exists.")
    config = dict(owner=owner, home_id=host["id"], target_id=target["id"],
                  allow_public=not target["private"])
    workflow.parent.mkdir(parents=True, exist_ok=True)
    (runner / "catalog").mkdir(parents=True, exist_ok=True)
    for name in FILES:
        shutil.copyfile(ROOT / name, runner / name)
    (runner / "config.json").write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
    shutil.copyfile(ROOT / "streak.yml", workflow)
    visibility = "private" if target["private"] else "PUBLIC"
    print(f"Prepared {host['full_name']} for {target['full_name']} ({visibility}).")
    print("Local files only. Review the checkout before committing.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("clone", type=Path)
    parser.add_argument("--allow-public", action="store_true", help="Allow a public competitive_pr target")
    args = parser.parse_args()
    prepare(args.clone, args.allow_public)
