#!/usr/bin/env python3
"""memory-graph lint (read only).

Usage
    python3 lint_memory_graph.py <memory-graph-dir> [--today YYYY-MM-DD] [--stale-days 90] [--json]

Checks (see SCHEMA.md "Bakım ölçütleri")
    KIRIK_BAGLANTI   relative Markdown link to a missing file                  hata
    DIS_BAGLANTI     link outside .z2o-cowork, folder not mounted (unverified) uyarı
    LOGSUZ_OTURUM    session file without an entry in log.md (or index.md)    hata
    GIZLI_BILGI      key, token, IBAN or card-number pattern in a page         hata
    INDEX_TARIHLI    dated "### YYYY-MM-DD" entries still inside index.md      uyarı
    INDEX_BOYUT      index.md larger than 15 KB                                uyarı
    BOYUT            entity file over 50 KB, log.md over 100 KB (SCHEMA 1.3)   uyarı
    LOG_KISALDI      a log.md entry header in the newest backup is missing now  hata
    ESKI_VARLIK      entity "Last updated" older than --stale-days             uyarı
    ESKI_AD          deprecated names outside redirect context (entities, index) uyarı
    TABLODA_YOK      entity file not linked from index.md                      uyarı
    OTURUM_BICIM     session file name or header does not follow the schema    uyarı
    TARIH_UYUMU      session file date differs from its **Tarih:** line       uyarı

Exit code 1 when any "hata" exists. The script never writes files.
"""
import argparse
import datetime as dt
import json
import re
import sys
import tarfile
from pathlib import Path

LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
DATED = re.compile(r"^### (\d{4}-\d{2}-\d{2})", re.M)
SESSION_NAME = re.compile(r"^\d{4}-\d{2}-\d{2}_[a-z0-9][a-z0-9-]*\.md$")
UPDATED = re.compile(r"(?:Last updated|Son güncelleme|Updated)\W{0,6}(\d{4}-\d{2}-\d{2})", re.I)
TARIH = re.compile(r"\*\*Tarih:\*\*\s*(\d{4}-\d{2}-\d{2})")
SECRETS = [
    (r"\bsk-[A-Za-z0-9_-]{20,}", "API anahtarı (sk-)"),
    (r"\bsk-ant-[A-Za-z0-9_-]{20,}", "Anthropic anahtarı"),
    (r"\bAKIA[0-9A-Z]{16}\b", "AWS erişim anahtarı"),
    (r"\bgh[pousr]_[A-Za-z0-9]{30,}\b", "GitHub belirteci"),
    (r"\bxox[abpr]-[A-Za-z0-9-]{10,}", "Slack belirteci"),
    (r"\bAIza[0-9A-Za-z_-]{35}\b", "Google API anahtarı"),
    (r"\bTR\d{2}(?:\s?\d{4}){5}\s?\d{2}\b", "IBAN"),
]
# Deprecated patterns can be supplied via .z2o-cowork/canonical-names.json ("deprecated": [...])
DEPRECATED = []
SOURCE_ROW = re.compile(r"^\|\s*(?:GK|KY|H)\d+\s*\|")
REDIRECT_HINT = re.compile(
    r"eski|deprecated|\bold\b|redirect|yönlendir|→|->|alias|rename|codename|kod ad|\bnow\b|artık|historical|tarihsel|"
    r"formerly|önceden|previously|\bwas\b|consolidat|≠|=|unvan|imza sirkü|sirküler|"
    r"başvuru|ayrım|\(QSR\)|overlap",  # 2026-10-19: tarihsel başvuru adı ve ayrım başlıkları yönlendirme bağlamı
    re.I,
)
ACTIVE_STATUS = re.compile(r"\bactive\b|\baktif\b|\blive\b|canlı", re.I)


MAC_CC = ".z2o-cowork"


def outside_link(root, page, target):
    """.z2o-cowork dışına çıkan göreli bağlantı: bağlı klasörde ara.
    "icerde": .z2o-cowork içinde (normal kırık bağlantı); "var": bağlı klasörde bulundu;
    "yok": bağlı klasörde var ama dosya yok; "bagsiz": hedef klasör bu oturuma bağlı değil."""
    import os
    rel = page.parent.relative_to(root.parent)
    mac = os.path.normpath(os.path.join(MAC_CC, str(rel), target))
    if mac == MAC_CC or mac.startswith(MAC_CC + "/"):
        return "icerde"
    mnt = Path.home() / "mnt"
    for m in sorted(mnt.iterdir()) if mnt.is_dir() else []:
        key = "/" + m.name + "/"
        if key in mac + "/":
            suffix = (mac + "/").split(key, 1)[1].rstrip("/")
            return "var" if (m / suffix).exists() else "yok"
    return "bagsiz"


def luhn_ok(digits: str) -> bool:
    total, alt = 0, False
    for d in reversed(digits):
        n = int(d)
        if alt:
            n *= 2
            if n > 9:
                n -= 9
        total += n
        alt = not alt
    return total % 10 == 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root", type=Path)
    ap.add_argument("--today", default=dt.date.today().isoformat())
    ap.add_argument("--stale-days", type=int, default=90)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    root = a.root
    today = dt.date.fromisoformat(a.today)
    findings = []

    def add(code, sev, where, msg):
        findings.append({"kod": code, "seviye": sev, "yer": where, "mesaj": msg})

    pages = sorted(p for p in root.rglob("*.md") if ".yedek" not in p.name and "/_" not in str(p) and "raw" not in p.relative_to(root).parts[:1])
    index = root / "index.md"
    log = root / "log.md"
    index_text = index.read_text(errors="replace") if index.exists() else ""
    log_text = log.read_text(errors="replace") if log.exists() else ""

    # links
    for p in pages:
        text = p.read_text(errors="replace")
        for m in LINK.finditer(text):
            target = m.group(1).split("#")[0].strip("<>")  # 2026-10-27: ](<...>) biçimli bağlantılar
            if not target or re.match(r"^[a-z]+:", target) or target.startswith("/"):
                continue
            if not (p.parent / target).exists():
                ext = outside_link(root, p, target)  # 2026-10-19: .z2o-cowork dışı bağlantılar
                if ext == "var":
                    continue
                if ext == "bagsiz":
                    add("DIS_BAGLANTI", "uyarı", str(p.relative_to(root)), f".z2o-cowork dışı, klasör bağlı değil, doğrulanamadı: {target}")
                    continue
                add("KIRIK_BAGLANTI", "hata", str(p.relative_to(root)), f"bağlantı bulunamadı: {target}")
        for pat, label in SECRETS:
            for m in re.finditer(pat, text):
                add("GIZLI_BILGI", "hata", str(p.relative_to(root)), f"{label}: {m.group(0)[:6]}...")
        for m in re.finditer(r"\b(?:\d{4}[ -]?){3}\d{4}\b", text):
            digits = re.sub(r"\D", "", m.group(0))
            if re.search(r"\d{4}-\d{2}-\d{2}", m.group(0)) or digits.startswith(("19", "20")) and len(set(digits[:8])) < 4:
                continue
            line_start = text.rfind("\n", 0, m.start()) + 1
            if re.search(r"asana|görev kimli|task id", text[line_start:m.start()], re.I):
                continue  # 2026-10-13: Asana görev kimlikleri kart numarası sayılmaz
            if len(digits) == 16 and luhn_ok(digits):
                add("GIZLI_BILGI", "hata", str(p.relative_to(root)), f"kart numarası kalıbı: {digits[:4]}...")
        canonical_page = p.parent.name == "entities" or p.name == "index.md"
        if canonical_page and DEPRECATED:
            for line_no, line in enumerate(text.splitlines(), 1):
                for pat in DEPRECATED:
                    if re.search(pat, line) and not REDIRECT_HINT.search(line) and not SOURCE_ROW.match(line.strip()):
                        add("ESKI_AD", "uyarı", f"{p.relative_to(root)}:{line_no}", line.strip()[:120])
                        break

    # sessions
    sessions_dir = root / "sessions"
    for s in sorted(sessions_dir.glob("*.md")) if sessions_dir.exists() else []:
        rel = f"sessions/{s.name}"
        if rel not in log_text and rel not in index_text:
            add("LOGSUZ_OTURUM", "hata", rel, "log.md ya da index.md içinde bağlantısı yok")
        if not SESSION_NAME.match(s.name):
            add("OTURUM_BICIM", "uyarı", rel, "dosya adı YYYY-MM-DD_kisa-ad.md biçiminde değil")
        head = s.read_text(errors="replace")[:600]
        if not re.search(r"^# ", head, re.M):
            add("OTURUM_BICIM", "uyarı", rel, "H1 başlık yok")
        tm = TARIH.search(head)
        if tm and s.name[:10] != tm.group(1):
            add("TARIH_UYUMU", "uyarı", rel, f"dosya tarihi {s.name[:10]}, Tarih satırı {tm.group(1)}")

    # entities
    entities_dir = root / "entities"
    for e in sorted(entities_dir.glob("*.md")) if entities_dir.exists() else []:
        rel = f"entities/{e.name}"
        text = e.read_text(errors="replace")
        if rel not in index_text:
            add("TABLODA_YOK", "uyarı", rel, "index.md bu dosyaya bağlantı vermiyor")
        dates = [dt.date.fromisoformat(d) for d in UPDATED.findall(text[:3000]) if d[:4] > "2000"]
        if dates:
            last = max(dates)
            age = (today - last).days
            if age > a.stale_days and ACTIVE_STATUS.search(text[:1500]):
                add("ESKI_VARLIK", "uyarı", rel, f"son güncelleme {last} ({age} gün)")
        e_size = e.stat().st_size
        if e_size > 50 * 1024:
            add("BOYUT", "uyarı", rel, f"{e_size / 1024:.1f} KB (hedef 50 KB altı; tarihli bloklar entities/{e.stem}-gecmis.md'ye taşınabilir)")

    # index
    if index.exists():
        n_dated = len(DATED.findall(index_text))
        if n_dated:
            add("INDEX_TARIHLI", "uyarı", "index.md", f"{n_dated} tarihli giriş index.md içinde; log.md'ye taşınmalı")
        size = index.stat().st_size
        if size > 15 * 1024:
            add("INDEX_BOYUT", "uyarı", "index.md", f"{size / 1024:.1f} KB (hedef 15 KB altı)")
    else:
        add("KIRIK_BAGLANTI", "hata", "index.md", "index.md yok")
    if log.exists() and log.stat().st_size > 100 * 1024:
        add("BOYUT", "uyarı", "log.md", f"{log.stat().st_size / 1024:.1f} KB (hedef 100 KB altı; önceki yıllar log-<yıl>.md'ye taşınabilir)")

    # LOG_KISALDI: en yeni yedekteki log.md giriş başlıkları bugün de var mı (yalnız üste ekleme serbest).
    yedekler = sorted((root.resolve().parent / "bakim" / "lint").glob("memory-graph-yedek-*.tgz"))
    if yedekler and log.exists():
        try:
            with tarfile.open(yedekler[-1]) as t:
                eski = t.extractfile("memory-graph/log.md").read().decode("utf-8")
            simdi = {l for l in log.read_text(encoding="utf-8").splitlines() if l.startswith("### ")}
            kayip = [l for l in eski.splitlines() if l.startswith("### ") and l not in simdi]
            if kayip:
                add("LOG_KISALDI", "hata", "log.md", f"{len(kayip)} giriş başlığı {yedekler[-1].name} yedeğinde var, bugün yok; ilki: {kayip[0][:80]}")
        except (KeyError, OSError, tarfile.TarError) as e:
            add("LOG_KISALDI", "uyarı", "log.md", f"yedek okunamadı: {yedekler[-1].name} ({e})")

    errors = sum(1 for f in findings if f["seviye"] == "hata")
    warns = len(findings) - errors
    if a.json:
        print(json.dumps({"tarih": a.today, "hata": errors, "uyari": warns, "bulgular": findings}, ensure_ascii=False, indent=2))
    else:
        n_s = len(list(sessions_dir.glob("*.md"))) if sessions_dir.exists() else 0
        n_e = len(list(entities_dir.glob("*.md"))) if entities_dir.exists() else 0
        print(f"# memory-graph lint · {a.today}\n")
        print(f"Kapsam: {n_e} varlık, {n_s} oturum, index.md {'var' if index.exists() else 'yok'}, log.md {'var' if log.exists() else 'yok'}.\n")
        print(f"Sonuç: {errors} hata, {warns} uyarı\n")
        if findings:
            codes = {}
            for f in findings:
                c = codes.setdefault(f["kod"], [0, 0])
                c[0 if f["seviye"] == "hata" else 1] += 1
            print("| Kontrol | Hata | Uyarı |\n|---|---|---|")
            for k, (e_, w_) in sorted(codes.items()):
                print(f"| {k} | {e_} | {w_} |")
            print("\n| Kod | Seviye | Yer | Bulgu |\n|---|---|---|---|")
            for f in sorted(findings, key=lambda x: (x["seviye"] != "hata", x["kod"], x["yer"])):
                print(f"| {f['kod']} | {f['seviye']} | {f['yer']} | {f['mesaj'].replace('|', '/')} |")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
