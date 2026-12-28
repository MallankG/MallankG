"""Write a short "lately on GitHub" note into README.md from public activity.

Only public events are read. Pushes that touch nothing but Markdown files,
this profile repo, and anything that reads as job-search talk are skipped.
If GitHub can't be reached or nothing qualifies, README.md is left as it is.
"""
import datetime as dt
import json
import os
import re
import sys
import urllib.request
from collections import Counter, defaultdict

USER = "MallankG"
README = "README.md"
START, END = "<!--ACTIVITY:START-->", "<!--ACTIVITY:END-->"
SKIP_REPOS = {f"{USER}/{r}".lower() for r in (USER, "macos", "Trip_Planner")}
QUIET = re.compile(r"\b(job|jobs|intern|internship|resume|cv|recruit\w*|application|outreach|interview\w*|offer)\b", re.I)
TOKEN = os.environ.get("GITHUB_TOKEN", "")


def api(path):
    req = urllib.request.Request(
        f"https://api.github.com/{path}",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-activity",
                 **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {})})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


_public = {}
_prs = {}


def is_public(repo):
    if repo.lower() in SKIP_REPOS:
        return False
    if repo not in _public:
        try:
            _public[repo] = not api(f"repos/{repo}").get("private", True)
        except Exception:
            _public[repo] = False
    return _public[repo]


def link(repo):
    owner, name = repo.split("/", 1)
    label = name if owner.lower() == USER.lower() else repo
    return f"[{label}](https://github.com/{repo})"


def short(text, n=70):
    text = (text or "").strip().splitlines()[0] if text else ""
    return text if len(text) <= n else text[: n - 1].rstrip() + "…"


def build(events, days):
    since = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days)
    commits = Counter()
    active_days = defaultdict(set)
    latest_msg = {}
    by_weekday = Counter()
    merged, opened, created = [], [], []
    for e in events:
        when = dt.datetime.fromisoformat(e["created_at"].replace("Z", "+00:00"))
        repo = e["repo"]["name"]
        if when < since or not is_public(repo):
            continue
        p = e.get("payload", {})
        if e["type"] == "PushEvent":
            before, head = p.get("before"), p.get("head")
            msgs, n = [], p.get("distinct_size") or p.get("size") or 1
            if before and head and set(before) != {"0"}:
                try:
                    cmp = api(f"repos/{repo}/compare/{before}...{head}")
                    files = [f["filename"] for f in cmp.get("files", [])]
                    if files and all(f.lower().endswith(".md") for f in files):
                        continue
                    own = [c for c in cmp.get("commits", [])
                           if len(c.get("parents", [])) < 2
                           and (c.get("author") or {}).get("login", "").lower() == USER.lower()]
                    msgs = [c["commit"]["message"] for c in own]
                    n = len(own)
                except Exception:
                    pass
            msgs = [m for m in msgs if not QUIET.search(m)]
            if not n:
                continue
            commits[repo] += n
            active_days[repo].add(when.date())
            by_weekday[when.strftime("%A")] += n
            if msgs and repo not in latest_msg:
                latest_msg[repo] = msgs[-1]
        elif e["type"] == "PullRequestEvent":
            pr = p.get("pull_request") or {}
            num = p.get("number") or pr.get("number")
            if ("title" not in pr or "merged" not in pr) and num and len(_prs) < 40:
                try:
                    pr = _prs.setdefault((repo, num), api(f"repos/{repo}/pulls/{num}"))
                except Exception:
                    continue
            title = pr.get("title", "")
            if not title or QUIET.search(title):
                continue
            if p.get("action") == "closed" and pr.get("merged"):
                merged.append((repo, title))
            elif p.get("action") == "opened" and repo.split("/")[0].lower() != USER.lower():
                opened.append((repo, title))
        elif e["type"] == "CreateEvent" and p.get("ref_type") == "repository":
            created.append(repo)

    lines = []
    top = commits.most_common(3)
    if top:
        repo, n = top[0]
        d = len(active_days[repo])
        line = f"Most commits went into {link(repo)}: {n} commit{'s' * (n != 1)} on {d} day{'s' * (d != 1)}."
        if repo in latest_msg:
            line += f" Latest: “{short(latest_msg[repo])}”"
        lines.append(line)
        if len(top) > 1:
            rest = " and ".join(f"{link(r)} ({c})" for r, c in top[1:])
            lines.append(f"Also pushed to {rest}.")
    seen = set()
    for repo, title in merged:
        if repo not in seen and len([l for l in lines if l.startswith("Merged")]) < 2:
            seen.add(repo)
            lines.append(f"Merged “{short(title)}” in {link(repo)}.")
    for repo, title in opened[:2]:
        lines.append(f"Opened a pull request in {link(repo)}: “{short(title)}”")
    for repo in dict.fromkeys(created):
        if commits[repo] or len(lines) < 6:
            lines.append(f"Started a new project: {link(repo)}.")
    if by_weekday and sum(commits.values()) >= 5:
        day, n = by_weekday.most_common(1)[0]
        lines.append(f"Busiest day: {day}, with {n} commits.")
    return lines[:6]


def main():
    try:
        events = []
        for page in (1, 2, 3):
            batch = api(f"users/{USER}/events/public?per_page=100&page={page}")
            events += batch
            if len(batch) < 100:
                break
    except Exception as exc:
        print(f"Could not read activity, keeping the old note: {exc}")
        return 0
    lines, label = build(events, 7), "this week"
    if not lines:
        lines, label = build(events, 30), "this month"
    if not lines:
        print("Nothing public to show, keeping the old note.")
        return 0
    block = "\n".join([START, f"**Lately on GitHub, {label}** (refreshed every morning)", ""]
                      + [f"- {l}" for l in lines] + [END])
    text = open(README, encoding="utf-8").read()
    if START not in text or END not in text:
        print("Markers missing in README.md")
        return 1
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda m: block, text, flags=re.S)
    if new != text:
        open(README, "w", encoding="utf-8").write(new)
        print("README updated:\n" + block)
    else:
        print("No change.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
