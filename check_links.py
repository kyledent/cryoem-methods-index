"""Check every link in index.json and write LINK_REPORT.md.

Each link is checked against the most reliable source for it, so publisher bot
blocking does not cause false alarms:
  - DOIs: the doi.org handle API (does the DOI exist?), not the publisher page
  - arXiv: the arXiv export API
  - GitHub repos / users / orgs: the GitHub API via `gh` (also flags renamed and archived repos)
  - GitLab projects / groups: the GitLab API
  - anything else: an HTTP GET

Exit code 1 if any link is broken, so a scheduled run shows as failed.
Run: python check_links.py
"""
import json
import os
import re
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

HERE = Path(__file__).parent
UA = {"User-Agent": "cryoem-methods-index-linkcheck"}


def http_get(url, timeout=30):
    """Return (status, body) for a URL; status 0 on network error."""
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.status, r.read(200_000)
        except urllib.error.HTTPError as e:
            if e.code == 429 or e.code >= 500:
                time.sleep(5 * (attempt + 1))
                continue
            return e.code, b""
        except Exception:
            time.sleep(3 * (attempt + 1))
    return 0, b""


def gh_api(path):
    out = subprocess.run(["gh", "api", path], capture_output=True, text=True, encoding="utf-8")
    if out.returncode != 0:
        return None
    return json.loads(out.stdout)


def check_doi(doi):
    status, body = http_get("https://doi.org/api/handles/" + urllib.parse.quote(doi, safe="/"))
    if status == 200 and json.loads(body or b"{}").get("responseCode") == 1:
        return "ok", ""
    if status == 404:
        return "broken", "DOI not registered"
    return "unknown", f"doi.org handle API returned {status}"


def check_arxiv(aid):
    status, body = http_get(f"https://export.arxiv.org/api/query?id_list={aid}")
    if status != 200:
        return "unknown", f"arXiv API returned {status}"
    entries = re.findall(rb"<entry>.*?</entry>", body, re.S)
    if entries and b"<title>Error</title>" not in entries[0]:
        return "ok", ""
    return "broken", "arXiv id not found"


def check_github_repo(full_name):
    d = gh_api(f"repos/{full_name}")
    if not d:
        return "broken", "repository not found"
    notes = []
    if d["full_name"].lower() != full_name.lower():
        notes.append(f"moved to {d['full_name']}")
    if d.get("archived"):
        notes.append("archived")
    return ("warn", "; ".join(notes)) if notes else ("ok", "")


def check_github_user(login):
    return ("ok", "") if gh_api(f"users/{login}") else ("broken", "account not found")


def check_gitlab(host, kind, path):
    if os.environ.get("LINKCHECK_SKIP_GITLAB"):  # e.g. when this IP is rate-limited by GitLab
        return "unknown", "skipped (LINKCHECK_SKIP_GITLAB set)"
    status, body = http_get(f"https://{host}/api/v4/{kind}/" + urllib.parse.quote(path, safe=""))
    if status == 200:
        d = json.loads(body)
        if d.get("archived"):
            return "warn", "archived"
        return "ok", ""
    if status == 404:
        return "broken", "not found"
    return "unknown", f"GitLab API returned {status}"


def check_url(url):
    m = re.match(r"https?://(dx\.)?doi\.org/(.+)$", url)
    if m:
        return check_doi(urllib.parse.unquote(m.group(2)))
    m = re.match(r"https?://arxiv\.org/abs/(.+)$", url)
    if m:
        return check_arxiv(m.group(1))
    status, _ = http_get(url)
    if 200 <= status < 400:
        return "ok", ""
    if status in (404, 410):
        return "broken", f"HTTP {status}"
    return "unknown", f"HTTP {status}" if status else "network error"


def collect(index):
    """Yield (where, link, checker) for every link in the index."""
    for p in index["projects"]:
        host = p.get("host")
        if host == "external":
            yield p["repo"], p["url"], lambda u=p["url"]: check_url(u)
        elif host:
            yield p["repo"], f"https://{host}/{p['repo']}", lambda h=host, r=p["repo"]: check_gitlab(h, "projects", r)
        else:
            yield p["repo"], f"https://github.com/{p['repo']}", lambda r=p["repo"]: check_github_repo(r)
        for x in p.get("papers", []):
            yield f"{p['repo']} paper", x["url"], lambda u=x["url"]: check_url(u)
    for person in index["people"]:
        login = person["login"]
        yield f"@{login}", f"https://github.com/{login}", lambda l=login: check_github_user(l)
        for x in person.get("papers", []):
            yield f"@{login} paper", x["url"], lambda u=x["url"]: check_url(u)
    for o in index["orgs"]:
        host = o.get("host")
        if host:
            yield o["login"], f"https://{host}/{o['login']}", lambda h=host, g=o["login"]: check_gitlab(h, "groups", g)
        else:
            yield o["login"], f"https://github.com/{o['login']}", lambda l=o["login"]: check_github_user(l)


def main():
    index = json.loads((HERE / "index.json").read_text(encoding="utf-8"))
    seen, results = {}, []
    for where, link, check in collect(index):
        if link not in seen:  # the same paper can appear under a project and a person
            seen[link] = check()
            time.sleep(0.3)
        status, detail = seen[link]
        results.append((status, where, link, detail))

    counts = {s: sum(1 for r in results if r[0] == s) for s in ("ok", "warn", "unknown", "broken")}
    lines = [
        "# Link check report",
        "",
        f"_Checked {date.today().isoformat()}: {len(seen)} unique links._",
        "",
        f"- OK: {counts['ok']}",
        f"- Warnings (moved / archived): {counts['warn']}",
        f"- Could not verify (temporary errors, rate limits): {counts['unknown']}",
        f"- **Broken: {counts['broken']}**",
        "",
    ]
    for status, title in (("broken", "Broken"), ("warn", "Warnings"), ("unknown", "Could not verify")):
        rows = sorted(r for r in results if r[0] == status)
        if rows:
            lines += [f"## {title}", "", "| Entry | Link | Detail |", "|---|---|---|"]
            lines += [f"| {w} | {l} | {d} |" for _, w, l, d in rows]
            lines.append("")
    report = "\n".join(lines)
    (HERE / "LINK_REPORT.md").write_text(report, encoding="utf-8")
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as f:
            f.write(report + "\n")
    print(f"ok={counts['ok']} warn={counts['warn']} unknown={counts['unknown']} broken={counts['broken']}")
    return 1 if counts["broken"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
