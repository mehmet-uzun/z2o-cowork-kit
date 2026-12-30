#!/usr/bin/env python3
"""Teslim kontrolu: portable pre-delivery QA for Claude Cowork deliverables.

Usage:
    python3 teslim_kontrol.py FILE [FILE ...] [--musteri] [--yasak TERMS.txt] [--kanonik NAMES.json] [--tirnak] [--json]

Supported: .docx .pptx .xlsx .pdf .md .txt .html .csv
Standard library only. PDF text uses `pdftotext` (poppler) or pdfplumber/pypdf when installed.

Exit code: 1 if any "hata", else 0.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import subprocess
import sys
import zipfile
from collections import defaultdict
from pathlib import Path
from xml.etree import ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
S = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"

PLACEHOLDER = [
    (r"\bTBD\b|\bTBA\b|\bTODO\b|\bFIXME\b|\bXXX+\b", "yer tutucu kısaltması"),
    (r"\{\{[^}]{1,60}\}\}", "şablon değişkeni"),
    (r"lorem ipsum", "lorem ipsum"),
    (r"\?{3,}", "soru işareti dizisi"),
    (r"\[(?:[^\]\n]{0,40}\b(?:isim|ad[ıi]?|tarih|müşteri|firma|şirket|tutar|rakam|buraya|eklenecek|doldur\w*|name|date|company|client|insert|placeholder|amount|tbd)\b[^\]\n]{0,40})\]", "köşeli parantez içi yer tutucu"),
    (r"<(?:[A-ZÇĞİÖŞÜ][A-ZÇĞİÖŞÜ _]{2,40})>", "açılı parantez yer tutucu"),
    (r"\b(?:doldurulacak|eklenecek|güncellenecek|netleştirilecek)\b", "tamamlanmamış ifade"),
]
INTERNAL_NOTE = [
    (r"(?:^|\s)(?:NOT|Not|İç not|Iç not|Note to self|Internal note|Editor'?s note)\s*:", "iç not"),
    (r"(?:^|\n)[ \t]*not\s*:", "iç not"),
    (r"\bas an AI\b|\bas a language model\b|\byapay zek[aâ] (?:olarak|modeli olarak)\b|\bdil modeli olarak\b", "yapay zeka öz göndermesi"),
    (r"\b(?:citation needed|kaynak gerekli|kaynak eklenecek|check this|kontrol edilecek)\b", "kaynak veya kontrol notu"),
]
INTERNAL_NOTE_CUSTOMER = [
    (r"\bClaude\b|\bChatGPT\b|\bGemini\b", "yapay zeka ya da araç adı"),
    (r"\bdraft\b|\btaslak\b", "taslak ifadesi"),
]
UNVERIFIED = r"\bdoğrulanma(?:dı|dığı|mış|lı)\w*|\bUNCONFIRMED\b|\bunverified\b|\(verify\)|\bteyit edil(?:ecek|medi|memiş)\w*"

# Generic customer-facing leak checks; workspace-specific terms come from --yasak and --kanonik
CUSTOMER = [
    (r"/Users/|/home/[a-z0-9_-]+/|~/Downloads|\.z2o-cowork|memory-graph|\.claude/", "iç dosya yolu", "hata"),
    (r"\bprompt\b|\bskill\b|\bCowork\b|\bplugin\b", "araç veya iş akışı terimi", "uyarı"),
]
COMMON_UNITS = {
    "ve", "ile", "ya", "the", "and", "of", "to", "a", "in", "for", "yıl", "yıllık", "ay", "aylık", "gün", "hafta",
    "saat", "dakika", "sayfa", "madde", "adım", "kez", "year", "years", "month", "months", "day", "days",
    "week", "weeks", "page", "pages", "step", "steps", "x", "kat",
}
FORMULA_ERRORS = ["#REF!", "#DIV/0!", "#N/A", "#NAME?", "#VALUE!", "#NUM!", "#NULL!"]


class Doc:
    def __init__(self, path: Path):
        self.path = path
        self.segments: list[tuple[str, str]] = []
        self.meta: dict[str, str] = {}
        self.extra: list[tuple[str, str, str, str]] = []


def _xml(z: zipfile.ZipFile, name: str):
    try:
        return ET.fromstring(z.read(name))
    except KeyError:
        return None


def read_docx(doc: Doc) -> None:
    with zipfile.ZipFile(doc.path) as z:
        names = z.namelist()
        body = _xml(z, "word/document.xml")
        if body is None:
            doc.extra.append(("DOSYA", "hata", "-", "word/document.xml bulunamadı"))
            return
        para_no, empty_run, prev_break = 0, 0, False
        for p in body.iter(W + "p"):
            para_no += 1
            text = "".join(t.text or "" for t in p.iter(W + "t"))
            has_break = any(br.get(W + "type") == "page" for br in p.iter(W + "br"))
            ppr = p.find(W + "pPr")
            if ppr is not None and ppr.find(W + "pageBreakBefore") is not None:
                has_break = True
            if has_break:
                if prev_break and empty_run >= 0 and not text.strip():
                    doc.extra.append(("SAYFA", "uyarı", f"paragraf {para_no}", "art arda sayfa sonu (boş sayfa olabilir)"))
                prev_break = True
                empty_run = 0
            elif text.strip():
                prev_break = False
                empty_run = 0
            else:
                empty_run += 1
                if empty_run == 6:
                    doc.extra.append(("SAYFA", "uyarı", f"paragraf {para_no}", "6+ boş paragraf üst üste"))
            if text.strip():
                doc.segments.append((f"paragraf {para_no}", text))
        if prev_break:
            doc.extra.append(("SAYFA", "uyarı", "belge sonu", "belge sayfa sonuyla bitiyor"))
        for _ in body.iter(W + "ins"):
            doc.extra.append(("IC_NOT", "hata", "belge", "izlenen değişiklik (ekleme) kabul edilmemiş"))
            break
        for _ in body.iter(W + "del"):
            doc.extra.append(("IC_NOT", "hata", "belge", "izlenen değişiklik (silme) kabul edilmemiş"))
            break
        for name in names:
            if re.match(r"word/(header|footer|footnotes|endnotes)\d*\.xml", name):
                root = _xml(z, name)
                txt = "".join(t.text or "" for t in root.iter(W + "t")) if root is not None else ""
                if txt.strip():
                    doc.segments.append((name.split("/")[-1].replace(".xml", ""), txt))
        comments = _xml(z, "word/comments.xml")
        if comments is not None:
            n = sum(1 for _ in comments.iter(W + "comment"))
            if n:
                doc.extra.append(("IC_NOT", "hata", "belge", f"{n} yorum balonu var"))
        core = _xml(z, "docProps/core.xml")
        if core is not None:
            for el in core:
                tag = el.tag.split("}")[-1]
                if el.text:
                    doc.meta[tag] = el.text


def read_pptx(doc: Doc) -> None:
    with zipfile.ZipFile(doc.path) as z:
        slides = sorted(
            [n for n in z.namelist() if re.match(r"ppt/slides/slide\d+\.xml$", n)],
            key=lambda n: int(re.findall(r"\d+", n)[-1]),
        )
        for n in slides:
            root = _xml(z, n)
            if root is None:
                continue
            no = re.findall(r"\d+", n)[-1]
            for para in root.iter(A + "p"):
                t = "".join(r.text or "" for r in para.iter(A + "t"))
                if t.strip():
                    doc.segments.append((f"slayt {no}", t))
        notes = [n for n in z.namelist() if re.match(r"ppt/notesSlides/notesSlide\d+\.xml$", n)]
        for n in notes:
            root = _xml(z, n)
            if root is None:
                continue
            t = " ".join(r.text or "" for r in root.iter(A + "t")).strip()
            t = re.sub(r"^\d+$", "", t)
            if len(t) > 3:
                no = re.findall(r"\d+", n)[-1]
                doc.extra.append(("IC_NOT", "uyarı", f"not {no}", "konuşmacı notu var: müşteriye gidecekse kontrol et"))
                doc.segments.append((f"konuşmacı notu {no}", t))
        core = _xml(z, "docProps/core.xml")
        if core is not None:
            for el in core:
                if el.text:
                    doc.meta[el.tag.split("}")[-1]] = el.text


def read_xlsx(doc: Doc) -> None:
    with zipfile.ZipFile(doc.path) as z:
        shared: list[str] = []
        ss = _xml(z, "xl/sharedStrings.xml")
        if ss is not None:
            for si in ss.iter(S + "si"):
                shared.append("".join(t.text or "" for t in si.iter(S + "t")))
        wb = _xml(z, "xl/workbook.xml")
        sheet_names = [s.get("name") or "" for s in wb.iter(S + "sheet")] if wb is not None else []
        sheets = sorted(
            [n for n in z.namelist() if re.match(r"xl/worksheets/sheet\d+\.xml$", n)],
            key=lambda n: int(re.findall(r"\d+", n)[-1]),
        )
        for i, n in enumerate(sheets):
            root = _xml(z, n)
            if root is None:
                continue
            sname = sheet_names[i] if i < len(sheet_names) and sheet_names[i] else n
            for c in root.iter(S + "c"):
                ref, typ = c.get("r"), c.get("t")
                v = c.find(S + "v")
                val = None
                if typ == "s" and v is not None and v.text is not None:
                    try:
                        val = shared[int(v.text)]
                    except (ValueError, IndexError):
                        val = None
                elif typ == "inlineStr":
                    val = "".join(t.text or "" for t in c.iter(S + "t"))
                elif typ == "e" and v is not None:
                    doc.extra.append(("FORMUL", "hata", f"{sname}!{ref}", f"hata değeri {v.text}"))
                elif typ == "str" and v is not None:
                    val = v.text
                if val:
                    if val.strip() in FORMULA_ERRORS:
                        doc.extra.append(("FORMUL", "hata", f"{sname}!{ref}", f"hata değeri {val.strip()}"))
                    doc.segments.append((f"{sname}!{ref}", val))


def read_pdf(doc: Doc) -> None:
    text_pages = None
    if shutil.which("pdftotext"):
        out = subprocess.run(["pdftotext", "-layout", str(doc.path), "-"], capture_output=True, text=True)
        if out.returncode == 0:
            text_pages = out.stdout.split("\f")
    if text_pages is None:
        try:
            import pdfplumber  # type: ignore

            with pdfplumber.open(str(doc.path)) as pdf:
                text_pages = [(p.extract_text() or "") for p in pdf.pages]
        except Exception:
            try:
                from pypdf import PdfReader  # type: ignore

                text_pages = [(p.extract_text() or "") for p in PdfReader(str(doc.path)).pages]
            except Exception:
                doc.extra.append(("DOSYA", "hata", "-", "PDF metni okunamadı (pdftotext, pdfplumber ya da pypdf yok)"))
                return
    if text_pages and not text_pages[-1].strip():
        text_pages = text_pages[:-1]
    for i, page in enumerate(text_pages, 1):
        if len(page.strip()) < 20:
            doc.extra.append(("SAYFA", "uyarı", f"sayfa {i}", "sayfa neredeyse boş"))
        for line in page.splitlines():
            if line.strip():
                doc.segments.append((f"sayfa {i}", line))


def read_text(doc: Doc) -> None:
    raw = doc.path.read_text(encoding="utf-8", errors="replace")
    if doc.path.suffix.lower() in (".html", ".htm"):
        raw = re.sub(r"(?is)<(script|style).*?</\1>", " ", raw)
        raw = html.unescape(re.sub(r"<[^>]+>", " ", raw))
    for i, line in enumerate(raw.splitlines(), 1):
        if line.strip():
            doc.segments.append((f"satır {i}", line))


READERS = {".docx": read_docx, ".pptx": read_pptx, ".xlsx": read_xlsx, ".pdf": read_pdf}


def snippet(text: str, m: re.Match[str], width: int = 50) -> str:
    s, e = max(0, m.start() - width), min(len(text), m.end() + width)
    return ("..." if s else "") + text[s:e].replace("\n", " ") + ("..." if e < len(text) else "")


def load_canonical_rules(doc_path: Path, explicit_path: Path | None) -> list[tuple[str, str, str]]:
    """Load workspace canonical name rules from --kanonik or .z2o-cowork/canonical-names.json."""
    candidates = []
    if explicit_path:
        candidates.append(explicit_path)
    else:
        for parent in [Path.cwd(), doc_path.resolve().parent, *doc_path.resolve().parents]:
            cand = parent / ".z2o-cowork" / "canonical-names.json"
            if cand.exists():
                candidates.append(cand)
                break
    rules: list[tuple[str, str, str]] = []
    for c in candidates:
        if not c.exists():
            continue
        try:
            data = json.loads(c.read_text(encoding="utf-8"))
        except Exception:
            continue
        items = data.get("rules", data) if isinstance(data, dict) else data
        if isinstance(items, list):
            for row in items:
                if isinstance(row, dict) and row.get("pattern") and row.get("canonical"):
                    rules.append((str(row["pattern"]), str(row["canonical"]), str(row.get("note", ""))))
        break
    return rules


def load_yasak_rules(doc_path: Path, explicit_path: Path | None) -> list[re.Pattern[str]]:
    candidates = []
    if explicit_path:
        candidates.append(explicit_path)
    else:
        for parent in [Path.cwd(), doc_path.resolve().parent, *doc_path.resolve().parents]:
            cand = parent / ".z2o-cowork" / "yasak-terimler.txt"
            if cand.exists():
                candidates.append(cand)
                break
    out: list[re.Pattern[str]] = []
    for c in candidates:
        if not c.exists():
            continue
        for line in c.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            out.append(re.compile(line[3:], re.I) if line.startswith("re:") else re.compile(re.escape(line), re.I))
        break
    return out


def check(doc: Doc, args: argparse.Namespace) -> list[tuple[str, str, str, str]]:
    f = list(doc.extra)
    is_md = doc.path.suffix.lower() == ".md"
    yasak = load_yasak_rules(doc.path, args.yasak)
    canonical_names = load_canonical_rules(doc.path, args.kanonik)

    numbers: dict[str, set[str]] = defaultdict(set)
    for loc, text in doc.segments:
        for m in re.finditer("\u2014", text):
            f.append(("UZUN_TIRE", "hata", loc, snippet(text, m)))
        for m in re.finditer(r"\s\u2013\s", text):
            f.append(("UZUN_TIRE", "uyarı", loc, "boşluklu kısa tire cümle içinde: " + snippet(text, m)))
        for m in re.finditer("\u2026", text):
            f.append(("UC_NOKTA", "uyarı", loc, snippet(text, m)))
        if args.tirnak:
            for m in re.finditer("[\u201c\u201d\u2018\u2019]", text):
                f.append(("TIRNAK", "uyarı", loc, snippet(text, m)))
        scan = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text) if is_md else text
        for pat, label in PLACEHOLDER:
            for m in re.finditer(pat, scan, re.I):
                f.append(("YER_TUTUCU", "hata", loc, f"{label}: {snippet(scan, m)}"))
        for pat, label in INTERNAL_NOTE + (INTERNAL_NOTE_CUSTOMER if args.musteri else []):
            for m in list(re.finditer(pat, text))[:1]:
                sev = "uyarı" if label in ("taslak ifadesi", "yapay zeka ya da araç adı") else "hata"
                f.append(("IC_NOT", sev, loc, f"{label}: {snippet(text, m)}"))
        for m in re.finditer(UNVERIFIED, text, re.I):
            f.append(("DOGRULANMADI", "hata" if args.musteri else "uyarı", loc, snippet(text, m)))
        for pat, canon, note in canonical_names:
            for m in re.finditer(pat, text):
                sev = "hata" if args.musteri else "uyarı"
                f.append(("AD", sev, loc, f"'{m.group(0)}' yerine '{canon}'" + (f" ({note})" if note else "")))
        for rx in yasak:
            for m in rx.finditer(text):
                f.append(("YASAK", "hata", loc, snippet(text, m)))
        if args.musteri:
            for pat, label, sev in CUSTOMER:
                for m in list(re.finditer(pat, text, re.I))[:1]:
                    f.append(("MUSTERI", sev, loc, f"{label}: {snippet(text, m)}"))
        for m in re.finditer(r"(?<![\w.,])(\d{1,3}(?:[.,]\d{3})+|\d+(?:[.,]\d+)?)\s*(%|[A-Za-zÇĞİÖŞÜçğıöşü$€₺]{2,20})", text):
            num, label = m.group(1), m.group(2).lower()
            if label in COMMON_UNITS or len(num) > 12:
                continue
            numbers[label].add(num)

    for label, vals in sorted(numbers.items()):
        if 1 < len(vals) <= 6 and label not in ("%",):
            f.append(("SAYI", "uyarı", "belge", f"'{label}' için farklı sayılar: {', '.join(sorted(vals))} (gözden geçir)"))

    if args.musteri and doc.meta:
        creator = (doc.meta.get("creator") or "") + " " + (doc.meta.get("lastModifiedBy") or "")
        if re.search(r"python|docx|openpyxl|Un-named|Claude|anthropic", creator, re.I):
            f.append(("MUSTERI", "uyarı", "meta", f"belge üst bilgisi: yazar '{creator.strip()}'"))
        if not doc.meta.get("title"):
            f.append(("MUSTERI", "uyarı", "meta", "belge başlığı (title) boş"))
    return f


def report(results: dict[str, list[tuple[str, str, str, str]]], as_json: bool) -> int:
    worst = 0
    if as_json:
        out = {str(p): [dict(zip(("kod", "seviye", "konum", "mesaj"), x)) for x in fs] for p, fs in results.items()}
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 1 if any(x[1] == "hata" for fs in results.values() for x in fs) else 0
    for path, fs in results.items():
        errors = sum(1 for x in fs if x[1] == "hata")
        warns = sum(1 for x in fs if x[1] == "uyarı")
        worst = max(worst, 1 if errors else 0)
        print(f"## {Path(path).name}\n")
        print(f"Sonuç: {'GEÇMEDİ' if errors else 'GEÇTİ'} ({errors} hata, {warns} uyarı)\n")
        if not fs:
            print("Bulgu yok.\n")
            continue
        counts: dict[str, list[int]] = defaultdict(lambda: [0, 0])
        for code, sev, _, _ in fs:
            counts[code][0 if sev == "hata" else 1] += 1
        print("| Kontrol | Hata | Uyarı |\n|---|---|---|")
        for code, (e, w) in sorted(counts.items()):
            print(f"| {code} | {e} | {w} |")
        print("\n| Kod | Seviye | Konum | Bulgu |\n|---|---|---|---|")
        shown: dict[str, int] = defaultdict(int)
        for code, sev, loc, msg in sorted(fs, key=lambda x: (x[1] != "hata", x[0])):
            shown[code] += 1
            if shown[code] > 25:
                continue
            print(f"| {code} | {sev} | {loc} | {msg.replace('|', '/')} |")
        hidden = {k: v - 25 for k, v in shown.items() if v > 25}
        if hidden:
            print("\nGösterilmeyen: " + ", ".join(f"{k} +{v}" for k, v in hidden.items()))
        print()
    return worst


def main() -> None:
    ap = argparse.ArgumentParser(description="Portable pre-delivery QA (teslim_kontrol)")
    ap.add_argument("files", nargs="+", type=Path)
    ap.add_argument("--musteri", action="store_true", help="external customer/investor deliverable checks")
    ap.add_argument("--yasak", type=Path, help="banned terms file (one per line, 're:' for regex)")
    ap.add_argument("--kanonik", type=Path, help="canonical names JSON file (defaults to .z2o-cowork/canonical-names.json)")
    ap.add_argument("--tirnak", action="store_true", help="flag curly quotes")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    results: dict[str, list[tuple[str, str, str, str]]] = {}
    for p in args.files:
        doc = Doc(p)
        if not p.exists():
            results[str(p)] = [("DOSYA", "hata", "-", "dosya bulunamadı")]
            continue
        reader = READERS.get(p.suffix.lower(), read_text)
        try:
            reader(doc)
        except zipfile.BadZipFile:
            results[str(p)] = [("DOSYA", "hata", "-", "dosya bozuk ya da Office biçiminde değil")]
            continue
        results[str(p)] = check(doc, args)
    try:
        code = report(results, args.json)
    except BrokenPipeError:
        code = 0
    sys.exit(code)


if __name__ == "__main__":
    main()
