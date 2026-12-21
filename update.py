"""Regenerate README.md from index.json using live GitHub and GitLab data.

Requires the GitHub CLI (`gh`), logged in. GitLab data comes from the public
GitLab API (no token needed). Run: python update.py

Entries with a "host" field (e.g. "gitlab.com", "gitlab.tudelft.nl") are read
from that GitLab instance; entries without one are on GitHub.
"""
import json
import subprocess
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

HERE = Path(__file__).parent


def gh(path):
    out = subprocess.run(["gh", "api", path], capture_output=True, text=True)
    if out.returncode != 0:
        print(f"warning: could not fetch {path}")
        return None
    return json.loads(out.stdout)


def gitlab(host, path):
    url = f"https://{host}/api/v4/{path}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "cryoem-methods-index"})
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except Exception:
        print(f"warning: could not fetch {url}")
        return None


def fetch_project(p):
    """Return a host-neutral record for a project entry, or None."""
    host = p.get("host")
    if host:
        d = gitlab(host, "projects/" + urllib.parse.quote(p["repo"], safe=""))
        if not d:
            return None
        return {
            "label": f"{d['path_with_namespace']} (GitLab)",
            "url": d["web_url"],
            "stars": d.get("star_count", 0),
            "pushed": (d.get("last_activity_at") or "")[:10],
            "desc": d.get("description"),
        }
    d = gh(f"repos/{p['repo']}")
    if not d:
        return None
    return {
        "label": d["full_name"],
        "url": d["html_url"],
        "stars": d["stargazers_count"],
        "pushed": d["pushed_at"][:10],
        "desc": d["description"],
    }


def fetch_org(o):
    host = o.get("host")
    if host:
        g = gitlab(host, "groups/" + urllib.parse.quote(o["login"], safe=""))
        projects = gitlab(host, f"groups/{urllib.parse.quote(o['login'], safe='')}/projects"
                                "?per_page=100&include_subgroups=true&archived=false")
        if not g:
            return None
        return {"label": f"{g['full_path']} (GitLab)", "url": g["web_url"],
                "repos": len(projects) if projects is not None else ""}
    u = gh(f"users/{o['login']}")
    if not u:
        return None
    return {"label": u["login"], "url": u["html_url"], "repos": u.get("public_repos", "")}


def cell(text):
    return (text or "").replace("|", "\\|").replace("\n", " ").strip()


def main():
    index = json.loads((HERE / "index.json").read_text(encoding="utf-8"))
    lines = [
        "# Cryo-EM methods development index",
        "",
        "People, organizations and projects on GitHub and GitLab working on cryo-EM and cryo-ET methods.",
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
        r = fetch_project(p)
        if r:
            projects.append((p["area"], r))
    for area in sorted({a for a, _ in projects}):
        lines += [f"### {area}", "", "| Project | ★ | Last push | Description |", "|---|---|---|---|"]
        for _, r in sorted((x for x in projects if x[0] == area), key=lambda x: -x[1]["stars"]):
            lines.append(
                f"| [{r['label']}]({r['url']}) | {r['stars']} | {r['pushed']} | {cell(r['desc'])} |"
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
    for o in sorted(index["orgs"], key=lambda o: (o["login"].lower(), o.get("host", ""))):
        u = fetch_org(o)
        if u:
            lines.append(f"| [{u['label']}]({u['url']}) | {u['repos']} | {cell(o['note'])} |")
    lines.append("")

    (HERE / "README.md").write_text("\n".join(lines), encoding="utf-8")
    print("README.md written")


if __name__ == "__main__":
    main()
