#!/usr/bin/env python3
"""Check GitHub repos for new releases, archive status and license changes (read only).

Usage
    python3 check_upstream.py --sources sources.json
    python3 check_upstream.py --katalog agentik_yapi_kararlari.json --karar Benimse,Dene
    (both flags can be combined; add --json for machine output)

sources.json : z2o-cowork-kit/tools/sources.json (pinned kit sources)
katalog      : .z2o-cowork/knowledge/ai-repo-katalogu/agentik_yapi_kararlari.json

Uses the public GitHub API (60 requests per hour without a token). If GITHUB_TOKEN is set
in the environment it is sent as a bearer token; never pass a token on the command line.
Without a token one run cannot check the kit and the catalog together (about two requests
per repository): run --sources and --katalog as two separate invocations at least an hour
apart. When the API reports fewer than 2 requests left, the remaining repositories are
marked "HATA (API sınırı)" without further requests.

A source with a "hold" field in sources.json is pinned on purpose; its row says
"SABİT (bilinçli)" next to any new release. A license recorded as "Apache-2.0 (notes)"
matches the bare SPDX id "Apache-2.0".
"""
import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request

API = "https://api.github.com"
_limit = {"remaining": None, "reset": None}


def get(path):
    req = urllib.request.Request(API + path, headers={"Accept": "application/vnd.github+json", "User-Agent": "mu-katalog-tazeleme"})
    tok = os.environ.get("GITHUB_TOKEN")
    if tok:
        req.add_header("Authorization", f"Bearer {tok}")
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            _note_limit(r.headers)
            return json.load(r), None
    except urllib.error.HTTPError as e:
        _note_limit(e.headers)
        return None, f"HTTP {e.code}"
    except Exception as e:  # network blocked, DNS, timeout
        return None, type(e).__name__


def _note_limit(headers):
    try:
        if headers and headers.get("X-RateLimit-Remaining") is not None:
            _limit["remaining"] = int(headers.get("X-RateLimit-Remaining"))
            _limit["reset"] = int(headers.get("X-RateLimit-Reset") or 0)
    except ValueError:
        pass


def limit_reached():
    return _limit["remaining"] is not None and _limit["remaining"] < 2


def limit_row(slug):
    import datetime
    when = ""
    if _limit["reset"]:
        when = ", sıfırlanma " + datetime.datetime.fromtimestamp(_limit["reset"], datetime.timezone.utc).strftime("%H:%M UTC")
    return {"repo": slug, "durum": "HATA", "not": "API sınırı" + when}


def license_matches(pinned, current):
    base = re.split(r"[\s(]", pinned.strip(), maxsplit=1)[0]
    return base == current


def repo_slug(text):
    m = re.search(r"github\.com/([^/\s]+)/([^/\s#?]+)", text or "")
    if m:
        return f"{m.group(1)}/{m.group(2).removesuffix('.git')}"
    if re.fullmatch(r"[\w.-]+/[\w.-]+", (text or "").strip()):
        return text.strip()
    return None


def check(slug, pinned=None, pinned_license=None, hold=None):
    if limit_reached():
        return limit_row(slug)
    info, err = get(f"/repos/{slug}")
    if err:
        return {"repo": slug, "durum": "HATA", "not": err}
    rel, rerr = get(f"/repos/{slug}/releases/latest")
    latest, date = None, None
    if rel:
        latest, date = rel.get("tag_name"), (rel.get("published_at") or "")[:10]
    else:
        tags, _ = get(f"/repos/{slug}/tags?per_page=1")
        if tags:
            latest = tags[0].get("name")
    lic = (info.get("license") or {}).get("spdx_id")
    status = []
    if info.get("archived"):
        status.append("ARŞİVLENDİ")
    if pinned and latest and pinned.split()[0] != latest:
        status.append("YENİ SÜRÜM")
        if hold:
            status.append("SABİT (bilinçli)")
    if pinned_license and lic and not license_matches(pinned_license, lic):
        status.append("LİSANS DEĞİŞTİ")
    return {
        "repo": slug,
        "sabit": pinned or "-",
        "son_surum": latest or "-",
        "surum_tarihi": date or "-",
        "son_push": (info.get("pushed_at") or "")[:10],
        "lisans": lic or "-",
        "durum": ", ".join(status) or "GÜNCEL",
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sources")
    ap.add_argument("--katalog")
    ap.add_argument("--karar", default="Benimse,Dene")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    rows = []
    if a.sources:
        src = json.load(open(a.sources))
        for key, s in src.items():
            if key.startswith("_"):
                continue
            slug = repo_slug(s["repo"])
            r = check(slug, s.get("ref"), s.get("license"), s.get("hold"))
            r["kaynak"] = f"kit:{key}"
            rows.append(r)
    if a.katalog:
        wanted = {k.strip() for k in a.karar.split(",")}
        for it in json.load(open(a.katalog)):
            if it.get("karar") not in wanted:
                continue
            slug = repo_slug(it.get("baglanti")) or repo_slug(it.get("repo"))
            if not slug:
                continue
            r = check(slug)
            r["kaynak"] = f"{it.get('kod')} {it.get('ad', '')[:30]}"
            rows.append(r)
    if a.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
        return
    print("| Kaynak | Repo | Sabit | Son sürüm | Tarih | Son push | Lisans | Durum |")
    print("|---|---|---|---|---|---|---|---|")
    for r in rows:
        print(f"| {r.get('kaynak')} | {r['repo']} | {r.get('sabit', '-')} | {r.get('son_surum', '-')} | {r.get('surum_tarihi', '-')} | {r.get('son_push', '-')} | {r.get('lisans', '-')} | {r['durum']}{(' (' + r['not'] + ')') if r.get('not') else ''} |")
    if any(r["durum"] == "HATA" for r in rows):
        print("\nNot: HATA satırları ağ ya da API sınırı kaynaklı olabilir; WebFetch ile repo sayfasından kontrol edin.", file=sys.stderr)


if __name__ == "__main__":
    main()
