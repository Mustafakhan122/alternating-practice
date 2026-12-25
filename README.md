# Alternating Practice

Explore **366 Python solutions** from three programming sites. Run them locally or set up GitHub Actions to publish one checked solution each day. Every file includes a problem link, an algorithm topic and runnable examples.

This is a community [OpenCode skill](https://opencode.ai/docs/skills/). The solutions are AI-generated and bundled in this repository. They use Python functions with ordinary arguments and return values. The daily job runs the included checks and assembles the selected file. It needs no model API key, browser login or running desktop. It makes no submissions to online judges.

| Source | Problems | Examples of techniques |
| --- | ---: | --- |
| LeetCode | 192 Medium, 54 Hard | Sliding windows, weighted intervals, tree rerooting |
| AtCoder | 60 | Scheduling, knapsack, digit DP, matrix powers |
| Codeforces | 60 | Greedy matching, graph search, Fenwick trees |

## Try it locally

Use Python 3.10 or newer and Git. The code uses the standard library. On Windows, replace `python3` with `py -3`.

```sh
git clone https://github.com/Mustafakhan122/alternating-practice.git
cd alternating-practice
python3 -B practice.py test
python3 -B practice.py show leetcode-product-of-array-except-self
```

The first command after `cd` checks 1,008 cases. `show` prints a standalone Python program. Run `python3 -B practice.py list` to browse the keys, or `python3 -B test_practice.py` to exercise the publication logic and each standalone program offline.

To install in OpenCode, clone this repository into `~/.config/opencode/skills/alternating-practice` or your project's `.opencode/skills/alternating-practice` directory. Back up an existing installation first. Try **“Use @alternating-practice to show a Hard graph problem and test its solution.”**

## The first week

| Day | Problem | Technique |
| ---: | --- | --- |
| 1 | [LeetCode · Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | Prefix and suffix products |
| 2 | [AtCoder · Buy an Integer](https://atcoder.jp/contests/abc146/tasks/abc146_c) | Binary search |
| 3 | [LeetCode · Course Schedule](https://leetcode.com/problems/course-schedule/) | Topological sort |
| 4 | [Codeforces · Books](https://codeforces.com/problemset/problem/279/B) | Sliding window |
| 5 | [LeetCode · Coin Change](https://leetcode.com/problems/coin-change/) | Unbounded knapsack |
| 6 | [LeetCode · Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | Two running maxima |
| 7 | [LeetCode · Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Sliding window |

The schedule starts with 8 LeetCode Hards in the first 122 picks, then 20 and 26 in the next two blocks. AtCoder and Codeforces entries use their contest IDs. Existing solutions can change the order.

## Optional daily publishing

The workflow runs in a **private** repository called `git-streak`. It writes to the default branch of a separate repository called `competitive_pr`. You must own both as standalone personal repositories. Initialize both with a README, allow Actions on the host, and ensure the target permits direct commits. Use only repositories with trusted workflows and writers.

1. Sign in to [GitHub CLI](https://cli.github.com/) with `gh auth login`. Use an account that can push workflow files. Replace `OWNER` below with your GitHub username.
2. Create a [fine-grained token](https://github.com/settings/personal-access-tokens/new) limited to these two repositories, with **Contents: Read and write** and the default metadata access. Store it only in `git-streak` under **Settings → Secrets and variables → Actions → New repository secret**, named `PRACTICE_TOKEN`. Set an expiry reminder. The daily job uses the token's account for commits.
3. From your local copy of this project, prepare a separate, clean checkout:

   ```sh
   gh repo clone OWNER/git-streak ../git-streak
   python3 -B prepare.py ../git-streak
   ```

   For a **public** `competitive_pr`, add `--allow-public` only if you want the generated solutions to be public. The helper checks the origin, account, repository IDs and visibility. It stages no Git changes and pushes nothing. It can upgrade an existing managed `github-streak v2` workflow in place. Inspect all changes, especially if other automation is installed.

4. Review and deploy the runner from the private checkout:

   ```sh
   cd ../git-streak
   git add -- .github/practice .github/workflows/streak.yml
   git diff --cached --check
   git diff --cached
   git commit -m "Configure daily Python practice"
   git push
   ```

5. Open **Actions → Daily Python practice → Run workflow**. Keep **preview** checked for a read-only test. Verify the result in the run log. Uncheck it for a real run, or wait for the schedule. Disable any old local publisher once the preview passes.

### What happens each day

- **09:47 and 17:17 India time** (04:17 and 11:47 UTC): check `solutions/automatic/YYYY-MM-DD/`. A second check retries a missed publication. The day comes from the actual run time in India. Unrelated commits do not block practice.
- Select the first unseen problem using source filenames, including numbered LeetHub folders. Custom filenames and deleted history can cause repeats. Only the bundled Python code runs. Each write creates a new file after its examples pass.
- After every problem has appeared, the oldest one returns as a clearly marked **Review**. To expand the catalog, add decorated functions and example tuples to the appropriate file in `catalog/`, rerun both test commands and redeploy. The final item in each test tuple is the expected answer. Newly added problems take priority over reviews.
- A failing check, access error or incomplete history stops the write. A successful preview or skip creates no contribution. The included tests cover selected cases only. Scheduled runs can be delayed or dropped; [GitHub's contribution criteria](https://docs.github.com/en/account-and-profile/reference/profile-contributions-reference) also apply.

### Maintenance

Use **Actions → Daily Python practice → … → Disable workflow** to pause. Re-enable it there to resume. If a run fails, check the run log, the token expiry, repository access and branch rules. Renew the secret in the private host. To roll back, pause, revert the deployment commit in the private repository and review the restored schedule before enabling it. To stop permanently, disable the workflow, cancel any active run, remove the secret and revoke the dedicated token.
