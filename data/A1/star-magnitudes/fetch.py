"""Fetch the V magnitudes of the stars of Orion and of a few other stars from the Yale Bright Star Catalogue, for the
figures and the examples of the magnitudes in A1 Chapter 4.

Source: The Bright Star Catalogue, 5th revised edition, by D. Hoffleit and W. H. Warren Jr. (1991), catalogue V/50
of the CDS, in the copy of the HEASARC of NASA (table bsc5p), the same file as data/A1/bright-stars. Fetched on
2026-12-22.

The extract keeps every star of V magnitude 4.5 or brighter in the field of Orion, right ascension 70 to 95 degrees
and declination -12 to +23 degrees (J2000), and the stars of EXTRA: Sirius, Vega, Polaris and the two stars of
Alpha Centauri. The two parts of Alnitak (Zeta Orionis, HR 1948 and HR 1949) are separate rows, as in the catalogue.
The proper names are those of the IAU Working Group on Star Names. Betelgeuse is a variable star: the catalogue gives
V = 0.50, and its brightness changes by about a magnitude over months and years.

Each row has the number in the catalogue (HR), the Bayer name, the proper name, the right ascension and declination
of J2000 in degrees, the V magnitude, the colour B-V (empty where the catalogue gives none) and the separation of a
double star in arcseconds (empty for the others).

Run: python fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/star-magnitudes.
"""
import csv
import gzip
import hashlib
import os
import urllib.request

URL = "https://heasarc.gsfc.nasa.gov/FTP/heasarc/dbase/tdat_files/heasarc_bsc5p.tdat.gz"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "star-magnitudes")
OUT = os.path.join(HERE, "extract", "star-magnitudes.csv")

VMAX = 4.5
RA, DEC = (70.0, 95.0), (-12.0, 23.0)
EXTRA = {"2491", "7001", "424", "5459", "5460"}
NAMES = {
    "2061": "Betelgeuse", "1713": "Rigel", "1790": "Bellatrix", "2004": "Saiph", "1948": "Alnitak",
    "1949": "Alnitak B", "1903": "Alnilam", "1852": "Mintaka", "1879": "Meissa", "1899": "Hatysa",
    "1457": "Aldebaran", "1910": "Tianguan", "2491": "Sirius", "7001": "Vega", "424": "Polaris",
    "5459": "Rigil Kentaurus", "5460": "Toliman", "1666": "Cursa", "1543": "Tabit", "2216": "Propus",
}


def fetch() -> list[dict]:
    path = os.path.join(RAW, "heasarc_bsc5p.tdat.gz")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    text = gzip.open(path, "rt", encoding="utf-8").read()
    head, body = text.split("<DATA>")
    fields = [ln.split("=", 1)[1].split() for ln in head.splitlines() if ln.startswith("line[1]")][0]
    rows = [dict(zip(fields, ln.split("|"))) for ln in body.split("<END>")[0].strip().splitlines()]
    assert len(rows) == 9110, len(rows)
    return rows


def bayer(alt: str) -> str:
    """The name of the catalogue without padding: 58Alp Ori -> Alp Ori, 1Pi 3Ori -> Pi3 Ori, and the
    Flamsteed number where the star has no Greek letter: 29 Ori -> 29 Ori."""
    num = alt[:len(alt) - len(alt.lstrip("0123456789"))]
    rest = alt[len(num):]
    greek, sup, con = rest[:3].strip(), rest[3:4].strip(), rest[4:].strip()
    return f"{greek}{sup} {con}" if greek else f"{num} {con}"


def main():
    os.makedirs(RAW, exist_ok=True)
    keep = []
    for r in fetch():
        if not r["vmag"]:
            continue
        v, ra, dec = float(r["vmag"]), float(r["ra"]), float(r["dec"])
        if (v <= VMAX and RA[0] <= ra <= RA[1] and DEC[0] <= dec <= DEC[1]) or r["hr"] in EXTRA:
            keep.append(r)
    keep.sort(key=lambda r: float(r["vmag"]))
    rows = [(r["hr"], bayer(r["alt_name"]), NAMES.get(r["hr"], ""), f"{float(r['ra']):.4f}", f"{float(r['dec']):.4f}",
             f"{float(r['vmag']):.2f}", f"{float(r['bv_color']):.2f}" if r["bv_color"].strip() else "",
             r["m_sep"].strip()) for r in keep]
    assert len(rows) == 43, len(rows)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        f.write("# Bright Star Catalogue, 5th revised edition (Hoffleit and Warren 1991; HEASARC bsc5p),"
                " by data/A1/star-magnitudes/fetch.py; J2000, degrees, V magnitudes, separation in arcsec\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["hr", "bayer", "name", "ra_deg", "dec_deg", "vmag", "bv", "sep_arcsec"])
        w.writerows(rows)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else
              f"the extract changed: SHA-256 {digest}, before {old}; check the catalogue")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/star-magnitudes.csv\n")
    print(f"{len(rows)} stars, from {rows[0][2]} (V = {rows[0][5]}) to V = {rows[-1][5]}")


if __name__ == "__main__":
    main()
