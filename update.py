"""Regenerate README.md from index.json using live GitHub data.

Requires the GitHub CLI (`gh`), logged in. Run: python update.py
"""
import json
import subprocess
from datetime import date
from pathlib import Path

HERE = Path(__file__).parent


def gh(path):
    out = subprocess.run(["gh", "api", path], capture_output=True, text=True)
    if out.returncode != 0:
        print(f"warning: could not fetch {path}")
        return None
    return json.loads(out.stdout)


def cell(text):
    return (text or "").replace("|", "\\|").replace("\n", " ").strip()


def main():
    index = json.loads((HERE / "index.json").read_text(encoding="utf-8"))
    lines = [
        "# Cryo-EM methods development index",
        "",
        "People, organizations and projects on GitHub working on cryo-EM and cryo-ET methods.",
        "Edit `index.json`, then run `python update.py` to refresh stars and activity.",
        "",
        "Curated by [@kyledent](https://github.com/kyledent). Descriptions are the curator's summaries;",
        "corrections and additions are welcome via issue or pull request.",
        "",
        f"_Last updated: {date.today().isoformat()}_",
        "",
        "## Projects",
        "",
    ]

    projects = []
    for p in index["projects"]:
        r = gh(f"repos/{p['repo']}")
        if r:
            projects.append((p["area"], r))
    for area in sorted({a for a, _ in projects}):
        lines += [f"### {area}", "", "| Project | ★ | Last push | Description |", "|---|---|---|---|"]
        for _, r in sorted((x for x in projects if x[0] == area), key=lambda x: -x[1]["stargazers_count"]):
            lines.append(
                f"| [{r['full_name']}]({r['html_url']}) | {r['stargazers_count']} "
                f"| {r['pushed_at'][:10]} | {cell(r['description'])} |"
            )
        lines.append("")

    lines += ["## People", ""]
    people = []
    for p in index["people"]:
        u = gh(f"users/{p['login']}")
        if u:
            people.append((p, u))
    for area in sorted({p["area"] for p, _ in people}):
        lines += [f"### {area}", "", "| Person | Affiliation | Known for |", "|---|---|---|"]
        for p, u in sorted((x for x in people if x[0]["area"] == area), key=lambda x: x[0]["login"].lower()):
            name = u.get("name") or ""
            label = f"{name} (@{u['login']})" if name else f"@{u['login']}"
            lines.append(f"| [{cell(label)}]({u['html_url']}) | {cell(u.get('company'))} | {cell(p['note'])} |")
        lines.append("")

    lines += ["## Organizations", "", "| Organization | Repos | Focus |", "|---|---|---|"]
    for o in sorted(index["orgs"], key=lambda o: o["login"].lower()):
        u = gh(f"users/{o['login']}")
        if u:
            lines.append(f"| [{u['login']}]({u['html_url']}) | {u.get('public_repos', '')} | {cell(o['note'])} |")
    lines.append("")

    (HERE / "README.md").write_text("\n".join(lines), encoding="utf-8")
    print("README.md written")


if __name__ == "__main__":
    main()
