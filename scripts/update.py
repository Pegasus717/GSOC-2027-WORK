"""Read the state of every PR in data/prs.json from GitHub and rebuild the pages.

Needs Python 3 and the GitHub CLI (https://cli.github.com), signed in.
Run from the main folder:  python scripts/update.py
"""
import json
import subprocess
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PEOPLE = {"raghu": ("Raghu", "Pegasus717"), "santosh": ("Santosh", "wildwolf07")}
STATUSES = ["Merged", "Approved", "Changes requested", "In discussion", "Waiting for review", "Closed"]
FIELDS = "title,state,createdAt,mergedAt,closedAt,baseRefName,additions,deletions,reviews,comments"
BOTS = ("bot", "copilot", "coderabbit", "codecov", "codacy", "claassistant", "easycla", "prow", "dashboard", "github-actions")


def gh(*args):
    result = subprocess.run(["gh", *args], capture_output=True, encoding="utf-8")
    if result.returncode:
        raise SystemExit(f"gh {' '.join(args)} failed:\n{result.stderr}")
    return result.stdout


def status_of(live, author):
    if live["state"] == "MERGED":
        return "Merged"
    if live["state"] == "CLOSED":
        return "Closed"

    def person(entry):
        login = (entry.get("author") or {}).get("login", "")
        return "" if login == author or any(b in login.lower() for b in BOTS) else login

    latest = {}
    for review in live["reviews"]:
        if person(review) and review["state"] in ("APPROVED", "CHANGES_REQUESTED", "DISMISSED"):
            latest[person(review)] = review["state"]
    if "CHANGES_REQUESTED" in latest.values():
        return "Changes requested"
    if "APPROVED" in latest.values():
        return "Approved"
    if any(person(entry) for entry in live["reviews"] + live["comments"]):
        return "In discussion"
    return "Waiting for review"


def fetch(pr):
    number, repo = str(pr["number"]), pr["repo"]
    live = json.loads(gh("pr", "view", number, "-R", repo, "--json", FIELDS))
    diff = gh("api", f"repos/{repo}/pulls/{number}", "-H", "Accept: application/vnd.github.diff")
    ended = live["mergedAt"] or live["closedAt"] or ""
    return {
        "title": live["title"],
        "status": status_of(live, PEOPLE[pr["person"]][1]),
        "opened": live["createdAt"][:10],
        "ended": ended[:10],
        "base": live["baseRefName"],
        "lines": f"+{live['additions']} -{live['deletions']}",
    }, diff


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip("\n") + "\n", encoding="utf-8", newline="\n")


def url(pr):
    return f"https://github.com/{pr['repo']}/pull/{pr['number']}"


def counts_table(groups):
    used = [s for s in STATUSES if any(p["status"] == s for prs in groups.values() for p in prs)]
    rows = ["| Person | " + " | ".join(used) + " | Total |", "|---|" + "---|" * (len(used) + 1)]
    for name, prs in groups.items():
        numbers = [str(sum(p["status"] == s for p in prs)) for s in used]
        rows.append(f"| {name} | " + " | ".join(numbers) + f" | {len(prs)} |")
    return "\n".join(rows)


def pr_table(prs):
    rows = ["| Organization | Repository | PR | Problem | Status | Opened | Merged or closed |", "|---|---|---|---|---|---|---|"]
    for p in sorted(prs, key=lambda p: (p["org"].lower(), p["repo"].lower(), p["number"])):
        rows.append(f"| {p['org']} | [{p['repo']}]({p['repo']}/) | [#{p['number']}]({url(p)}) | {p['summary'].replace('|', chr(92) + '|')} | {p['status']} | {p['opened']} | {p['ended']} |")
    return "\n".join(rows)


def repo_page(prs):
    first = prs[0]
    text = f"# {first['repo']}\n\nOrganization: {first['org']} · Contributor: {PEOPLE[first['person']][0]} ([{PEOPLE[first['person']][1]}](https://github.com/{PEOPLE[first['person']][1]})) · Repository: [{first['repo']}](https://github.com/{first['repo']})\n"
    for p in prs:
        dates = f"opened {p['opened']}" + (f", {p['status'].lower()} {p['ended']}" if p["ended"] else "")
        text += f"\n## [#{p['number']}]({url(p)}): {p['title']}\n\n- **Status:** {p['status']} ({dates})\n- **Problem:** {p['summary']}\n- **Change:** {p['change']}\n"
        if p["issue"]:
            repo, number = p["issue"].split("#")
            text += f"- **Issue:** [{p['issue']}](https://github.com/{repo}/issues/{number})\n"
        if p["tests"]:
            text += f"- **Tests:** {p['tests']}\n"
        if p["next"] and not p["ended"]:
            text += f"- **Next step:** {p['next']}\n"
        text += f"- **Branch and size:** into `{p['base']}`, {p['lines']} lines\n- **Code:** [pr-{p['number']}.diff](pr-{p['number']}.diff)\n"
    return text


def replace_part(path, name, text):
    page = path.read_text(encoding="utf-8")
    start, end = f"<!-- {name} start -->", f"<!-- {name} end -->"
    before, rest = page.split(start)
    write(path, before + start + "\n" + text + "\n" + end + rest.split(end)[1])


def main():
    notes = json.loads((ROOT / "data/prs.json").read_text(encoding="utf-8"))
    state_file = ROOT / "data/status.json"
    old = json.loads(state_file.read_text(encoding="utf-8")) if state_file.exists() else {}
    with ThreadPoolExecutor(8) as pool:
        results = list(pool.map(fetch, notes))
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    prs, state, changes = [], {}, []
    for note, (live, diff) in zip(notes, results):
        pr = {**note, **live}
        key = f"{pr['repo']}#{pr['number']}"
        prs.append(pr)
        state[key] = live
        before = old.get(key, {}).get("status")
        if old and before != pr["status"]:
            changes.append(f"- {today}: {PEOPLE[pr['person']][0]}, [{key}]({url(pr)}): {before or 'new'} → {pr['status']}")
        write(ROOT / pr["person"] / pr["repo"] / f"pr-{pr['number']}.diff", diff)
    write(state_file, json.dumps(state, indent=2, ensure_ascii=False))

    groups = {}
    for person, (name, _) in PEOPLE.items():
        mine = [p for p in prs if p["person"] == person]
        groups[name] = mine
        for repo in {p["repo"] for p in mine}:
            write(ROOT / person / repo / "README.md", repo_page([p for p in mine if p["repo"] == repo]))
        replace_part(ROOT / person / "README.md", "status", f"Last checked: {today}\n\n{counts_table({name: mine})}\n\n{pr_table(mine)}")
        todo = [f"- [ ] [{p['repo']}#{p['number']}]({url(p)}): {p['next']}" for p in mine if p["next"] and not p["ended"]]
        replace_part(ROOT / person / "README.md", "todo", "\n".join(todo) or "Nothing open.")
    replace_part(ROOT / "README.md", "status", f"Last checked: {today}\n\n{counts_table(groups)}")
    if changes:
        history = ROOT / "HISTORY.md"
        write(history, history.read_text(encoding="utf-8").rstrip("\n") + "\n" + "\n".join(changes))
    print(f"{len(prs)} PRs checked, {len(changes)} status changes")


if __name__ == "__main__":
    main()
