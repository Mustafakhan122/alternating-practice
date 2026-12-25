"""One create-only commit per calendar day. Run only on the private host."""
import base64
import datetime as dt
import json
import os
from pathlib import Path
import subprocess

from practice import pick, render


def today():
    return dt.datetime.now(dt.timezone(dt.timedelta(hours=5, minutes=30))).date()


def github(path, data=None):
    command = ["gh", "api", "--hostname", "github.com", "-H", "Time-Zone: Asia/Kolkata", path]
    if data is not None:
        command.extend(["--method", "PUT", "--input", "-"])
    result = subprocess.run(command, capture_output=True, timeout=45,
                            input=None if data is None else json.dumps(data).encode())
    if result.returncode:
        raise RuntimeError(f"GitHub request failed: {path}. Check token, access and branch rules.")
    return json.loads(result.stdout)


def verify(repo, owner, name, repo_id, public=False):
    if (repo["full_name"].lower() != f"{owner}/{name}".lower() or repo["id"] != repo_id
            or repo["owner"]["type"] != "User" or repo["fork"] or repo["archived"]
            or repo["disabled"] or (not repo["private"] and public is not True)):
        raise RuntimeError(f"Unexpected repository, visibility or state for {name}.")


def run(config, preview=True, api=github, clock=today):
    day = clock()
    owner = config["owner"]
    if api("user")["login"].lower() != owner.lower():
        raise RuntimeError("Token owner mismatch.")
    host = f"repos/{owner}/git-streak"
    target = f"repos/{owner}/competitive_pr"
    verify(api(host), owner, "git-streak", config["home_id"])
    repo = api(target)
    verify(repo, owner, "competitive_pr", config["target_id"], config["allow_public"])
    head = api(target + "/commits?per_page=1")[0]
    tree = api(target + "/git/trees/" + head["commit"]["tree"]["sha"] + "?recursive=1")
    if tree["truncated"]:
        raise RuntimeError("Incomplete history: the target tree was truncated.")
    paths = {item["path"] for item in tree["tree"] if item["type"] == "blob"}
    folder = f"solutions/automatic/{day}/"
    done = any(p.startswith(folder) and p.endswith(".py") for p in paths)
    if done and not preview:
        return f"Skipped: {day} already has an automatic solution."
    problem, review = pick(paths)
    text = render(problem, review)
    path = folder + problem.key + ".py"
    result = f"{problem.key}: {len(problem.cases)} checks passed."
    if preview:
        return f"Preview: {result} No write. Already published today: {done}."
    current = api(target)
    verify(current, owner, "competitive_pr", config["target_id"], config["allow_public"])
    if (current["default_branch"] != repo["default_branch"]
            or api(target + "/commits?per_page=1")[0]["sha"] != head["sha"] or clock() != day):
        raise RuntimeError("Date or repository changed. Retry against fresh history.")
    label = "Review" if review else "Practice"
    # No SHA: the Contents API must reject an existing file.
    response = api(target + "/contents/" + path, {
        "message": f"{label} {day}: {problem.title} (AI-generated, tested)",
        "content": base64.b64encode(text.encode()).decode("ascii"),
        "branch": repo["default_branch"],
    })
    return result + " " + response["content"]["html_url"]


def main():
    config = json.loads(Path(__file__).with_name("config.json").read_text(encoding="utf-8"))
    if (os.environ.get("GITHUB_REPOSITORY", "").lower() != config["owner"].lower() + "/git-streak"
            or not os.environ.get("GH_TOKEN")):
        raise SystemExit("Expected a configured private workflow and PRACTICE_TOKEN.")
    print(run(config, preview=os.environ.get("PREVIEW") != "false"))


if __name__ == "__main__":
    main()
