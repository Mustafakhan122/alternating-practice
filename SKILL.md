---
name: alternating-practice
description: Explore 366 Python solutions from LeetCode, AtCoder and Codeforces, test the catalog, and manage the daily GitHub Actions practice schedule.
---

# Alternating Practice

Run commands relative to this skill's directory, or pass the full path to the script. Python 3.10+ is required. On Windows replace `python3` with `py -3`.

## Local use

- Browse: `python3 -B practice.py list`
- Show one checked program: `python3 -B practice.py show leetcode-product-of-array-except-self`
- Test the catalog: `python3 -B practice.py test`
- Verify the selection, safety checks and standalone programs: `python3 -B test_practice.py`

Report the problem link, topic, origin and checks. These are AI-generated practice functions. The checks cover bundled examples and boundaries. Never claim judge acceptance, submit to a website or interact with a contest.

## Daily workflow

Read README.md for prerequisites and installation. A local installation works offline. The optional daily schedule runs in a separate private `git-streak` repository and writes one new file to `competitive_pr`. Keep it as the only daily publisher. Leave unrelated files, credentials, account settings and visibility alone.

1. For GitHub commands, identify the signed-in owner using `gh api user --jq .login`. Substitute that login for `OWNER`. Verify `OWNER/git-streak` is private, belongs to the expected user and has the managed `streak.yml` before making changes. If account or destination is uncertain, stop.
2. For status, use `gh workflow view streak.yml -R OWNER/git-streak` and `gh run list -R OWNER/git-streak -w streak.yml -L 5`. A successful job can be a skip or preview. Check the dated file before reporting a publication.
3. For a requested preview, use `gh workflow run streak.yml -R OWNER/git-streak -f preview=true`. For an explicitly requested publication, use `preview=false`. Inspect the dispatched run's conclusion. A retry checks today's India date against the repository first.
4. For an explicitly requested pause or resume, use `gh workflow disable streak.yml -R OWNER/git-streak` or `gh workflow enable streak.yml -R OWNER/git-streak`. Verify the resulting state. Removing the skill leaves the remote schedule running.
5. On an access error, check the account, token expiry, repository permissions and branch policies. Enter and renew all secrets through GitHub's own interface. Never request credentials in chat or show them in logs.
