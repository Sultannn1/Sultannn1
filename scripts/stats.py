"""Buat assets/stats.svg dari data GitHub publik: commit 12 bulan terakhir, jumlah repo publik, dan bahasa terbanyak.

Dijalankan GitHub Actions setiap hari (lihat .github/workflows/stats.yml). Lokal: GITHUB_TOKEN=... python scripts/stats.py
"""

import json
import os
import urllib.request
from html import escape
from pathlib import Path

USER = os.environ.get("GITHUB_USER", "Sultannn1")
WARNA = {"Python": "#3572A5", "TypeScript": "#3178c6", "JavaScript": "#f1e05a", "Shell": "#89e051", "HTML": "#e34c26",
         "CSS": "#663399", "TSQL": "#e38c00", "Jupyter Notebook": "#DA5B0B", "Dockerfile": "#384d54", "Bicep": "#519aba"}  # fmt: skip

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection { totalCommitContributions restrictedContributionsCount }
    repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false) {
      totalCount
      nodes { languages(first: 10, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name } } } }
    }
  }
}"""


def ambil() -> dict:
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        hasil = json.load(r)
    if "errors" in hasil:
        raise SystemExit(hasil["errors"])
    return hasil["data"]["user"]


def svg(u: dict) -> str:
    c = u["contributionsCollection"]
    commit = c["totalCommitContributions"] + c["restrictedContributionsCount"]
    repo = u["repositories"]["totalCount"]
    ukuran: dict[str, int] = {}
    for r in u["repositories"]["nodes"]:
        for e in r["languages"]["edges"]:
            ukuran[e["node"]["name"]] = ukuran.get(e["node"]["name"], 0) + e["size"]
    total = sum(ukuran.values()) or 1
    teratas = sorted(ukuran.items(), key=lambda x: -x[1])[:6]

    x, batang, legenda = 30, [], []
    for i, (nama, n) in enumerate(teratas):
        lebar = 440 * n / total
        warna = WARNA.get(nama, "#8b949e")
        batang.append(f'<rect x="{x:.1f}" y="150" width="{max(lebar, 2):.1f}" height="10" fill="{warna}"/>')
        x += lebar
        lx, ly = 30 + (i % 2) * 230, 190 + (i // 2) * 24
        legenda.append(
            f'<circle cx="{lx + 5}" cy="{ly - 4}" r="5" fill="{warna}"/>'
            f'<text x="{lx + 16}" y="{ly}" class="t">{escape(nama)} <tspan class="m">{100 * n / total:.1f}%</tspan></text>'
        )
    tinggi = 200 + ((len(teratas) + 1) // 2) * 24
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="500" height="{tinggi}" viewBox="0 0 500 {tinggi}">
<style>.h{{font:600 18px 'Segoe UI',Helvetica,Arial,sans-serif;fill:#2a9d8f}} .t{{font:14px 'Segoe UI',Helvetica,Arial,sans-serif;fill:#c9d1d9}}
.m{{fill:#8b949e}} .n{{font:600 14px 'Segoe UI',Helvetica,Arial,sans-serif;fill:#c9d1d9}}</style>
<rect width="500" height="{tinggi}" rx="8" fill="#0d1117" stroke="#30363d"/>
<text x="30" y="40" class="h">Sultan's GitHub</text>
<circle cx="36" cy="68" r="4" fill="#2a9d8f"/><text x="48" y="73" class="t">Commits (last 12 months)</text><text x="470" y="73" class="n" text-anchor="end">{commit}</text>
<circle cx="36" cy="96" r="4" fill="#2a9d8f"/><text x="48" y="101" class="t">Public repos</text><text x="470" y="101" class="n" text-anchor="end">{repo}</text>
<text x="30" y="138" class="h" style="font-size:15px">Most used languages</text>
<clipPath id="c"><rect x="30" y="150" width="440" height="10" rx="5"/></clipPath>
<g clip-path="url(#c)"><rect x="30" y="150" width="440" height="10" fill="#30363d"/>{"".join(batang)}</g>
{"".join(legenda)}
</svg>
"""


if __name__ == "__main__":
    Path("assets/stats.svg").write_text(svg(ambil()), encoding="utf-8")
    print("assets/stats.svg diperbarui")
