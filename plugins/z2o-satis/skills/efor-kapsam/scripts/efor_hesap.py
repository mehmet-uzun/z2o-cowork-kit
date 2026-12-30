#!/usr/bin/env python3
"""Three-point effort estimate from a CSV of work packages.

Usage: python3 efor_hesap.py paketler.csv [--json]
CSV header: paket,rol,iyi,olasi,kotu   (man-months; comma decimals need ; as separator)
Standard library only. Reads one file, writes nothing.
"""
import argparse
import csv
import json
import math
import sys

Z80 = 0.8416  # one-sided 80th percentile of the normal distribution
COLS = ("paket", "rol", "iyi", "olasi", "kotu")


def num(value, where):
    try:
        x = float(str(value).strip().replace(",", "."))
    except ValueError:
        raise ValueError(f"{where}: '{value}' sayı değil")
    if not math.isfinite(x) or x < 0:
        raise ValueError(f"{where}: {value} geçersiz")
    return x


def read_rows(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        text = f.read()
    lines = text.splitlines()
    if not lines:
        raise ValueError("dosya boş")
    sep = ";" if ";" in lines[0] else ","
    reader = csv.DictReader(lines, delimiter=sep)
    missing = [c for c in COLS if c not in (reader.fieldnames or [])]
    if missing:
        raise ValueError("eksik sütun: " + ", ".join(missing))
    rows = []
    for i, r in enumerate(reader, 2):
        if None in r or any(r[c] is None for c in COLS):
            raise ValueError(f"satır {i}: sütun sayısı başlıkla aynı değil (ondalık virgül varsa ayırıcı ; olmalı)")
        a, m, b = (num(r[c], f"satır {i} {c}") for c in ("iyi", "olasi", "kotu"))
        if not a <= m <= b:
            raise ValueError(f"satır {i}: iyi <= olasi <= kotu olmalı ({a}, {m}, {b})")
        rows.append({"paket": r["paket"].strip(), "rol": r["rol"].strip(), "iyi": a, "olasi": m, "kotu": b,
                     "ortalama": (a + 4 * m + b) / 6, "sapma": (b - a) / 6})
    if not rows:
        raise ValueError("iş paketi yok")
    return rows


def summarize(rows):
    mean = sum(r["ortalama"] for r in rows)
    ind = math.sqrt(sum(r["sapma"] ** 2 for r in rows))
    dep = sum(r["sapma"] for r in rows)
    roles = {}
    for r in rows:
        roles[r["rol"]] = roles.get(r["rol"], 0.0) + r["ortalama"]
    warn = []
    for r in rows:
        if r["iyi"] == r["kotu"]:
            warn.append(f"{r['paket']}: tek nokta, aralık yok")
        if r["olasi"] > 3:
            warn.append(f"{r['paket']}: 3 adam-ayın üstünde, bölmeyi düşün")
    return {"olasi_toplam": sum(r["olasi"] for r in rows), "ortalama_toplam": mean,
            "p80_bagimsiz": mean + Z80 * ind, "p80_birlikte": mean + Z80 * dep, "roller": roles, "uyarilar": warn}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    try:
        rows = read_rows(a.csv)
    except (OSError, UnicodeDecodeError, ValueError) as e:
        print(f"HATA {e}", file=sys.stderr)
        return 1
    s = summarize(rows)
    if a.json:
        print(json.dumps({"paketler": rows, **s}, ensure_ascii=False, indent=1))
        return 0
    f = lambda x: f"{x:.2f}".replace(".", ",")
    print("| Paket | Rol | iyi | olası | kötü | Ortalama | Sapma |\n|---|---|---|---|---|---|---|")
    for r in rows:
        print("| " + " | ".join([r["paket"], r["rol"]] + [f(r[k]) for k in ("iyi", "olasi", "kotu", "ortalama", "sapma")]) + " |")
    print(f"\nOlası toplam: {f(s['olasi_toplam'])}\nOrtalama toplam: {f(s['ortalama_toplam'])}")
    print(f"P80, paketler bağımsız: {f(s['p80_bagimsiz'])}\nP80, paketler birlikte kayar: {f(s['p80_birlikte'])}")
    print("Role göre ortalama: " + ", ".join(f"{k} {f(v)}" for k, v in s["roller"].items()))
    for w in s["uyarilar"]:
        print("UYARI " + w)
    return 0


if __name__ == "__main__":
    sys.exit(main())
