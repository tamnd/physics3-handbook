"""Fetch the Yale Bright Star Catalogue and write the bright stars of the program skychart of A1.

Source: The Bright Star Catalogue, 5th revised edition, by D. Hoffleit and W. H. Warren Jr. (1991), catalogue V/50
of the CDS, in the copy of the HEASARC of NASA (table bsc5p). Fetched on 2026-12-21.

The extract keeps the stars of V magnitude 2.1 or brighter, and two fainter stars that the labs of Chapter 1 use:
Delta Crucis, the fourth star of the Southern Cross, and Sigma Octantis, the star nearest the south celestial pole.
Two pairs of stars that the eye sees as one, Alpha Centauri (HR 5459 and 5460) and Acrux (HR 4730 and 4731), become one
row each, at the position of the brighter star, with the magnitude of the two together. HR 5958 is the recurrent
nova T Coronae Borealis: the catalogue gives its magnitude in outburst, so the extract leaves it out. The names are the
proper names of the IAU Working Group on Star Names where the star has one in common use.

Each row has the number in the catalogue (HR), the Bayer name, the proper name, the right ascension and declination
of J2000 in degrees, the proper motion in arcseconds per year (in right ascension times cos(dec), and in
declination), the V magnitude and the colour B-V.

Run: python fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/bright-stars.
"""
import csv
import gzip
import hashlib
import math
import os
import urllib.request

URL = "https://heasarc.gsfc.nasa.gov/FTP/heasarc/dbase/tdat_files/heasarc_bsc5p.tdat.gz"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "bright-stars")
OUT = os.path.join(HERE, "extract", "bright-stars.csv")

VMAX = 2.1
EXTRA = {"4656", "7228"}
DROP = {"5958"}
PAIRS = {"5459": "5460", "4730": "4731"}
NAMES = {
    "2491": "Sirius", "2326": "Canopus", "5340": "Arcturus", "5459": "Alpha Centauri", "7001": "Vega",
    "1708": "Capella", "1713": "Rigel", "2943": "Procyon", "472": "Achernar", "2061": "Betelgeuse", "5267": "Hadar",
    "7557": "Altair", "1457": "Aldebaran", "6134": "Antares", "5056": "Spica", "2990": "Pollux", "8728": "Fomalhaut",
    "4853": "Mimosa", "7924": "Deneb", "4730": "Acrux", "3982": "Regulus", "2618": "Adhara", "4763": "Gacrux",
    "6527": "Shaula", "1790": "Bellatrix", "1791": "Elnath", "3685": "Miaplacidus", "1903": "Alnilam",
    "8425": "Alnair", "4905": "Alioth", "1017": "Mirfak", "4301": "Dubhe", "2693": "Wezen", "6879": "Kaus Australis",
    "3307": "Avior", "5191": "Alkaid", "6553": "Sargas", "2088": "Menkalinan", "6217": "Atria", "2421": "Alhena",
    "7790": "Peacock", "2294": "Mirzam", "3748": "Alphard", "2891": "Castor", "617": "Hamal", "7121": "Nunki",
    "424": "Polaris", "188": "Diphda", "1948": "Alnitak", "5288": "Menkent", "2004": "Saiph", "15": "Alpheratz",
    "337": "Mirach", "6556": "Rasalhague", "5563": "Kochab", "7228": "Polaris Australis",
}


def fetch() -> list[dict]:
    path = os.path.join(RAW, "heasarc_bsc5p.tdat.gz")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "physics3-handbook data"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    text = gzip.open(path, "rt", encoding="utf-8").read()
    head, body = text.split("<DATA>")
    fields = [ln.split("=", 1)[1].split() for ln in head.splitlines() if ln.startswith("line[1]")][0]
    rows = [dict(zip(fields, ln.split("|"))) for ln in body.split("<END>")[0].strip().splitlines()]
    assert len(rows) == 9110, len(rows)
    return rows


def bayer(alt: str) -> str:
    """'9Alp CMa' -> 'Alp CMa': the Bayer name without the Flamsteed number."""
    return alt.lstrip("0123456789").strip()


def main():
    os.makedirs(RAW, exist_ok=True)
    stars = {r["hr"]: r for r in fetch()}
    keep = sorted((h for h, r in stars.items() if h not in DROP and h not in PAIRS.values()
                   and ((r["vmag"] and float(r["vmag"]) <= VMAX) or h in EXTRA)),
                  key=lambda h: float(stars[h]["vmag"]))
    rows = []
    for h in keep:
        r = stars[h]
        v = float(r["vmag"])
        if h in PAIRS:
            v2 = float(stars[PAIRS[h]]["vmag"])
            v = -2.5 * math.log10(10 ** (-0.4 * v) + 10 ** (-0.4 * v2))
        rows.append((h, bayer(r["alt_name"]), NAMES.get(h, ""), f"{float(r['ra']):.4f}", f"{float(r['dec']):.4f}",
                     f"{float(r['pmra']):.3f}", f"{float(r['pmdec']):.3f}", f"{v:.2f}", f"{float(r['bv_color']):.2f}"))
    assert len(rows) == 60, len(rows)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        f.write("# Bright Star Catalogue, 5th revised edition (Hoffleit and Warren 1991; HEASARC bsc5p),"
                " by data/A1/bright-stars/fetch.py; J2000, proper motion in arcsec/yr\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["hr", "bayer", "name", "ra_deg", "dec_deg", "pmra_cosdec", "pmdec", "vmag", "bv"])
        w.writerows(rows)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else
              f"the extract changed: SHA-256 {digest}, before {old}; check the catalogue")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/bright-stars.csv\n")
    print(f"{len(rows)} stars, from {rows[0][2]} (V = {rows[0][7]}) to {rows[-1][2]} (V = {rows[-1][7]})")


if __name__ == "__main__":
    main()
