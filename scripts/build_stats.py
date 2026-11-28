#!/usr/bin/env python3
"""Render profile statistics as SVG files from the GitHub GraphQL API.

Standard library only, so the README does not depend on third-party card services.
Language data is read from public, non-fork repositories only.
"""
import datetime as dt
import json
import os
import sys
import urllib.request
from html import escape
from pathlib import Path

USER = os.environ.get("PROFILE_USER", "shivamkamal3379")
OUT = Path(__file__).resolve().parent.parent / "assets" / "generated"
# Notebook byte counts include saved cell output, which would swamp real source code.
SKIP_LANGUAGES = {"Jupyter Notebook"}

THEMES = {
    "dark": dict(card="#12161d", line="#2a313c", ink="#f0f3f6", mut="#a7b1bd", acc="#e0a36a"),
    "light": dict(card="#faf8f5", line="#e3ddd4", ink="#171a1f", mut="#505965", acc="#9a5b24"),
}
SHADES = [1.0, 0.78, 0.60, 0.45, 0.32, 0.22]

QUERY = """
query($login: String!, $cursor: String) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } }
    }
    repositories(first: 100, after: $cursor, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      totalCount
      pageInfo { hasNextPage endCursor }
      nodes { name languages(first: 20, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name } } } }
    }
  }
}
"""


def fetch():
    token = os.environ["GITHUB_TOKEN"]
    cursor, repos = None, []
    while True:
        body = json.dumps({"query": QUERY, "variables": {"login": USER, "cursor": cursor}}).encode()
        req = urllib.request.Request(
            "https://api.github.com/graphql", data=body,
            headers={"Authorization": f"Bearer {token}", "User-Agent": "profile-stats"},
        )
        with urllib.request.urlopen(req, timeout=30) as res:
            payload = json.load(res)
        if payload.get("errors"):
            sys.exit(f"GraphQL error: {payload['errors']}")
        user = payload["data"]["user"]
        page = user["repositories"]
        repos += page["nodes"]
        if not page["pageInfo"]["hasNextPage"]:
            return user["contributionsCollection"]["contributionCalendar"], repos, page["totalCount"]
        cursor = page["pageInfo"]["endCursor"]


def streaks(days):
    """Return (current, longest). A day still in progress does not break the current streak."""
    longest = run = 0
    for _, count in days:
        run = run + 1 if count else 0
        longest = max(longest, run)
    tail = days[:-1] if days and not days[-1][1] else days
    current = 0
    for _, count in reversed(tail):
        if not count:
            break
        current += 1
    return current, longest


def frame(theme, height, label, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{height}" viewBox="0 0 1200 {height}" '
        f'role="img" aria-label="{escape(label)}">'
        "<style>text{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif}</style>"
        f'<rect x="1" y="1" width="1198" height="{height - 2}" rx="18" fill="{theme["card"]}" '
        f'stroke="{theme["line"]}" stroke-width="2"/>{body}</svg>'
    )


def text(x, y, value, size, fill, weight=400, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}">{escape(str(value))}</text>')


def stats_card(t, total, current, longest, repo_count):
    items = [(f"{total:,}", "contributions, last 12 months"), (current, "current streak (days)"),
             (longest, "longest streak, last 12 months"), (repo_count, "public repositories (no forks)")]
    body = "".join(
        text(150 + i * 300, 98, v, 56, t["acc"], 700, "middle") + text(150 + i * 300, 144, k, 20, t["mut"], 400, "middle")
        for i, (v, k) in enumerate(items))
    return frame(t, 180, "GitHub contribution statistics", body)


def activity_card(t, weeks):
    totals = [sum(c for _, c in w) for w in weeks]
    peak = max(totals + [1])
    step = 1104 / max(len(totals), 1)
    body = text(48, 52, "Weekly contributions", 26, t["ink"], 600) + text(1152, 52, f"peak week: {max(totals + [0])}", 20, t["mut"], 400, "end")
    for i, value in enumerate(totals):
        h = max(3, 170 * value / peak)
        body += f'<rect x="{48 + i * step:.1f}" y="{260 - h:.1f}" width="{step * .68:.1f}" height="{h:.1f}" rx="3" fill="{t["acc"] if value else t["line"]}"/>'
    body += text(48, 296, weeks[0][0][0], 18, t["mut"]) + text(1152, 296, weeks[-1][-1][0], 18, t["mut"], 400, "end")
    return frame(t, 320, "Weekly contribution graph for the last 12 months", body)


def language_card(t, sizes):
    total = sum(sizes.values()) or 1
    top = sorted(sizes.items(), key=lambda kv: -kv[1])[:5]
    rest = total - sum(v for _, v in top)
    if rest > 0 and top:
        top.append(("Other", rest))
    body = text(48, 52, "Most-used languages", 26, t["ink"], 600) + text(1152, 52, "public source code, notebooks excluded", 20, t["mut"], 400, "end")
    x = 48.0
    for i, (_, v) in enumerate(top):
        w = 1104 * v / total
        body += f'<rect x="{x:.1f}" y="78" width="{max(w - 3, 1):.1f}" height="22" fill="{t["acc"]}" fill-opacity="{SHADES[i]}"/>'
        x += w
    for i, (name, v) in enumerate(top):
        lx, ly = 48 + (i % 3) * 368, 144 + (i // 3) * 40
        body += (f'<circle cx="{lx + 8}" cy="{ly - 7}" r="8" fill="{t["acc"]}" fill-opacity="{SHADES[i]}"/>'
                 + text(lx + 28, ly, f"{name}  {100 * v / total:.1f}%", 22, t["ink"]))
    return frame(t, 212, "Most-used programming languages in public repositories", body)


def render(calendar, repos, repo_count, out=OUT):
    weeks = [[(d["date"], d["contributionCount"]) for d in w["contributionDays"]] for w in calendar["weeks"]]
    days = [d for w in weeks for d in w]
    sizes = {}
    for repo in repos:
        if repo["name"] == USER:
            continue
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            if name not in SKIP_LANGUAGES:
                sizes[name] = sizes.get(name, 0) + edge["size"]
    current, longest = streaks(days)
    out.mkdir(parents=True, exist_ok=True)
    for key, theme in THEMES.items():
        (out / f"stats-{key}.svg").write_text(stats_card(theme, calendar["totalContributions"], current, longest, repo_count))
        (out / f"activity-{key}.svg").write_text(activity_card(theme, weeks))
        (out / f"languages-{key}.svg").write_text(language_card(theme, sizes))


if __name__ == "__main__":
    render(*fetch())
    print(f"Updated {OUT} on {dt.date.today()}")
