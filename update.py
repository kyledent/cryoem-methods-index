"""Regenerate README.md from index.json using live GitHub and GitLab data.

Requires the GitHub CLI (`gh`), logged in. GitLab data comes from the public
GitLab API (no token needed). Run: python update.py

Entries with a "host" field (e.g. "gitlab.com", "gitlab.tudelft.nl") are read
from that GitLab instance; entries without one are on GitHub.
"""
import json
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

HERE = Path(__file__).parent
BLOCKED_HOSTS = set()


def gh(path):
    out = subprocess.run(["gh", "api", path], capture_output=True, text=True, encoding="utf-8")
    if out.returncode != 0 or not out.stdout:
        print(f"warning: could not fetch {path}")
        return None
    return json.loads(out.stdout)


def gitlab(host, path):
    url = f"https://{host}/api/v4/{path}"
    if host in BLOCKED_HOSTS:
        return None
    err = None
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "cryoem-methods-index"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            err = e
            retry_after = int(e.headers.get("Retry-After") or 0)
            if e.code == 429 and retry_after > 60:
                print(f"warning: {host} rate limit, retry after {retry_after}s; using cache for this run")
                BLOCKED_HOSTS.add(host)
                return None
            if e.code == 404:
                break
            time.sleep(3 * (attempt + 1))
        except Exception as e:
            err = e
            time.sleep(3 * (attempt + 1))
    print(f"warning: could not fetch {url} ({err})")
    return None


def fetch_project(p):
    """Return a host-neutral record for a project entry, or None."""
    host = p.get("host")
    if host == "external":  # hosted outside GitHub/GitLab: static entry, no live stats
        return {"label": f"{p['repo']} (external)", "url": p["url"], "stars": "–", "pushed": "–",
                "desc": p.get("desc", ""), "license": "UNKNOWN"}
    if host:
        d = gitlab(host, "projects/" + urllib.parse.quote(p["repo"], safe="") + "?license=true")
        if not d:
            return None
        return {
            "label": f"{d['path_with_namespace']} (GitLab)",
            "url": d["web_url"],
            "stars": d.get("star_count", 0),
            "pushed": (d.get("last_activity_at") or "")[:10],
            "desc": d.get("description"),
            "license": gitlab_license(d.get("license")),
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
        "license": (d.get("license") or {}).get("spdx_id") or "NONE",
    }


# --- License analysis -------------------------------------------------------

PERMISSIVE = {"LICENSEREF-JANELIA-1.2", "LICENSEREF-DYNAMO-MIT-STYLE", "MIT", "BSD-2-CLAUSE", "BSD-3-CLAUSE", "APACHE-2.0", "ISC", "UNLICENSE", "0BSD",
              "ZLIB", "BSL-1.0", "MIT-0", "CC0-1.0", "PSF-2.0"}
NON_COMMERCIAL = {"LICENSEREF-TEMPY-REFF-ACADEMIC", "CC-BY-NC-4.0", "CC-BY-NC-SA-4.0", "CC-BY-NC-ND-4.0"}
WEAK_COPYLEFT = {"LGPL-2.1", "LGPL-3.0", "LGPL-2.1-ONLY", "LGPL-3.0-ONLY", "LGPL-2.1-OR-LATER",
                 "LGPL-3.0-OR-LATER", "MPL-2.0", "EPL-1.0", "EPL-2.0", "CDDL-1.0"}
COPYLEFT = {"GPL-2.0", "GPL-3.0", "GPL-2.0-ONLY", "GPL-3.0-ONLY", "GPL-2.0-OR-LATER",
            "GPL-3.0-OR-LATER", "AGPL-3.0", "AGPL-3.0-ONLY", "AGPL-3.0-OR-LATER"}


def gitlab_license(lic):
    """GitLab gives keys like 'mit', 'gpl-3.0', 'other'; normalise to SPDX-style ids."""
    if not lic:
        return "NONE"
    key = (lic.get("key") or "").upper()
    return "NOASSERTION" if key in ("", "OTHER") else key


def license_class(spdx):
    s = (spdx or "UNKNOWN").upper()
    if " OR " in s:  # dual licence: you may choose the most permissive option
        classes = [license_class(part.strip()) for part in s.split(" OR ")]
        for c in ("Permissive", "Weak copyleft", "Copyleft"):
            if c in classes:
                return c
    if s == "NONE":
        return "None"
    if s == "NOASSERTION":
        return "Non-standard"
    if s == "UNKNOWN":
        return "Unknown"
    if s in PERMISSIVE:
        return "Permissive"
    if s in WEAK_COPYLEFT:
        return "Weak copyleft"
    if s in COPYLEFT:
        return "Copyleft"
    if s in NON_COMMERCIAL:
        return "Non-commercial"
    return "Other"


def effective_license(r):
    """A hand review in index.json overrides what the API detected."""
    review = r.get("license_review")
    return review["spdx"] if review else r.get("license")


def render_license(spdx, reviewed=False):
    cls = license_class(spdx)
    mark = " ✔" if reviewed else ""
    if cls == "Non-commercial":
        return f"⚠️ {spdx} (non-commercial){mark}"
    if cls == "None":
        return f"⚠️ none{mark}"
    if cls == "Non-standard":
        return "⚠️ non-standard"
    if cls == "Unknown":
        return f"? not stated{mark}"
    return f"{spdx} ({cls.lower()}){mark}"


def license_section(projects):
    order = ["Permissive", "Weak copyleft", "Copyleft", "Non-commercial", "Other", "Non-standard", "None", "Unknown"]
    counts = {c: 0 for c in order}
    flagged, reviewed = [], []
    for _, r in projects:
        cls = license_class(effective_license(r))
        counts[cls] += 1
        if r.get("license_review"):
            reviewed.append((r["label"], r["url"], r["license_review"]))
        elif cls in ("None", "Non-standard", "Unknown"):
            flagged.append((r["label"], r["url"], cls))
    out = ["## License analysis", "",
           "Licenses are detected by the GitHub and GitLab APIs; entries marked ✔ were checked by hand. "
           "Always read the repository's own terms before reuse.", "",
           "| Class | Projects |", "|---|---|"]
    out += [f"| {c} | {counts[c]} |" for c in order if counts[c]]
    out.append("")
    if reviewed:
        out += ["### Hand-reviewed", "", "| Project | License | Finding | Reviewed |", "|---|---|---|---|"]
        out += [f"| [{label}]({url}) | {rv['spdx']} | {cell(rv['note'])} | {rv['reviewed']} |"
                for label, url, rv in sorted(reviewed)]
        out.append("")
    if flagged:
        out += ["### Awaiting review", "",
                "No license detected, a non-standard license, or unknown status. With no license, default copyright "
                "applies, so reuse needs permission from the authors:", ""]
        out += [f"- [{label}]({url}): {cls.lower()}" for label, url, cls in sorted(flagged)]
        out.append("")
    return out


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


def render_papers(papers):
    """Peer-reviewed papers first, each followed by its preprint(s)."""
    parts = []
    for x in papers:
        suffix = {"preprint": " (preprint)", "software": " (software DOI)"}.get(x["kind"], "")
        label = x["label"] + suffix
        parts.append(f"[{label}]({x['url']})")
    return "<br>".join(parts)


def render_person_papers(papers):
    out = []
    for x in papers:
        tag = {"preprint": ", preprint", "software": ", software DOI"}.get(x["kind"], "")
        out.append(f"[{x['title']}]({x['url']}) ({x['label']}{tag})")
    return "<br>".join(out)


def cell(text):
    return (text or "").replace("|", "\\|").replace("\n", " ").strip()


CACHE_FILE = HERE / "cache.json"


def load_cache():
    if CACHE_FILE.exists():
        return json.loads(CACHE_FILE.read_text(encoding="utf-8"))
    return {}


def cached(cache, key, fetch):
    """Fetch live data; on failure fall back to the last known value so rows never vanish."""
    value = fetch()
    if value:
        cache[key] = value
        return dict(value)
    if key in cache:
        print(f"note: using cached data for {key}")
        return dict(cache[key])
    return None


def person_record(login):
    u = gh(f"users/{login}")
    if not u:
        return None
    return {"login": u["login"], "name": u.get("name"), "company": u.get("company"), "html_url": u["html_url"]}


def main():
    index = json.loads((HERE / "index.json").read_text(encoding="utf-8"))
    cache = load_cache()
    lines = [
        "# Cryo-EM methods development index",
        "",
        "People, organizations and projects on GitHub and GitLab working on cryo-EM and cryo-ET methods.",
        "Edit `index.json`, then run `python update.py` to refresh stars and activity.",
        "",
        "Papers link to the peer-reviewed publication and, where one exists, its preprint (bioRxiv / arXiv). Projects without a paper link their citable software DOI (Zenodo).",
        "",
        "Curated by [@kyledent](https://github.com/kyledent). Descriptions are the curator's summaries;",
        "corrections and additions are welcome via issue or pull request.",
        "",
        f"_Last updated: {date.today().isoformat()}_ · Links are checked weekly: [link report](LINK_REPORT.md)",
        "",
        "## Projects",
        "",
    ]

    projects = []
    for p in index["projects"]:
        key = f"project:{p.get('host', 'github.com')}/{p['repo']}"
        r = cached(cache, key, lambda: fetch_project(p))
        if r:
            desc = r["desc"] or p.get("desc") or ""
            if p.get("note"):
                desc = f"{desc} — {p['note']}" if desc else p["note"]
            r["desc"] = desc
            r["papers"] = render_papers(p.get("papers", []))
            if p.get("license_review"):
                r["license_review"] = p["license_review"]
            projects.append((p["area"], r))
    for area in sorted({a for a, _ in projects}):
        lines += [f"### {area}", "", "| Project | ★ | Last push | License | Description | Papers |", "|---|---|---|---|---|---|"]
        for _, r in sorted((x for x in projects if x[0] == area), key=lambda x: -x[1]["stars"] if isinstance(x[1]["stars"], int) else 1):
            lines.append(
                f"| [{r['label']}]({r['url']}) | {r['stars']} | {r['pushed']} | {render_license(effective_license(r), bool(r.get('license_review')))} | {cell(r['desc'])} | {r['papers']} |"
            )
        lines.append("")

    lines += license_section(projects)

    lines += ["## People", ""]
    people = []
    for p in index["people"]:
        u = cached(cache, f"person:{p['login']}", lambda: person_record(p["login"]))
        if u:
            people.append((p, u))
    for area in sorted({p["area"] for p, _ in people}):
        lines += [f"### {area}", "", "| Person | Affiliation | Known for | Key papers |", "|---|---|---|---|"]
        for p, u in sorted((x for x in people if x[0]["area"] == area), key=lambda x: x[0]["login"].lower()):
            name = u.get("name") or p.get("name") or ""
            label = f"{name} (@{u['login']})" if name else f"@{u['login']}"
            lines.append(f"| [{cell(label)}]({u['html_url']}) | {cell(u.get('company'))} | {cell(p['note'])} | {render_person_papers(p.get('papers', []))} |")
        lines.append("")

    lines += ["## Organizations", "", "| Organization | Repos | Focus |", "|---|---|---|"]
    for o in sorted(index["orgs"], key=lambda o: (o["login"].lower(), o.get("host", ""))):
        u = cached(cache, f"org:{o.get('host', 'github.com')}/{o['login']}", lambda: fetch_org(o))
        if u:
            lines.append(f"| [{u['label']}]({u['url']}) | {u['repos']} | {cell(o['note'])} |")
    lines.append("")

    (HERE / "README.md").write_text("\n".join(lines), encoding="utf-8")
    CACHE_FILE.write_text(json.dumps(cache, indent=1, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    print("README.md written")


if __name__ == "__main__":
    main()
