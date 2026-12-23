"""Fetch the number of Gaia DR3 sources in each HEALPix pixel of level 5, and the parallaxes of three near stars,
from the ESA Gaia archive, for A1 Chapter 6.

Source: the Gaia archive of ESA (https://gea.esac.esa.int/archive/), its TAP service
https://gea.esac.esa.int/tap-server/tap, table gaiadr3.gaia_source [Gaia Collaboration, Vallenari et al. 2023].
Fetched on 2026-12-22.

The counts. The source_id of Gaia DR3 holds the HEALPix index of the source at level 12 in the nested scheme, in
equatorial (ICRS) coordinates: the index at level 12 is source_id / 2^35 (the documentation of gaia_source). One
level down divides the index by 4, so the index at level 5 is source_id / 2^(35 + 2*7) = source_id / 2^49
= source_id / 562949953421312. Level 5 has 12 * 4^5 = 12288 pixels of equal area, 3.36 square degrees each.

The archive stops a query of an anonymous user after 60 s, and one query over the whole table does not finish in that
time. So the script asks for the counts in 192 pieces, one for each pixel of level 2: the sources of the level-2
pixel q have source_id from q * 2^55 to (q + 1) * 2^55, and the query

    SELECT source_id/562949953421312 AS hpx5, COUNT(*) AS n FROM gaiadr3.gaia_source
    WHERE source_id >= q * 2^55 AND source_id < (q + 1) * 2^55 GROUP BY hpx5

counts them on the server, in 64 pixels of level 5. A piece that fails is split into its four pixels of level 3. The
counting is done by the archive: no source is downloaded. The script checks that all 12288 pixels come back once and
that the counts add up to the 1 811 709 771 sources of Gaia DR3.

The stars. Proxima Centauri (Gaia DR3 5853498713190525696) and the two stars of 61 Cygni (A: 1872046609345556480,
B: 1872046574983497216): position, parallax and its standard uncertainty, G magnitude.

The answers are cached outside the repository; the extract keeps the numbers as the archive prints them.

Run: python fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/gaia-dr3-sky-counts.
"""
import csv
import io
import os
import time
import urllib.error
import urllib.parse
import urllib.request

TAP = "https://gea.esac.esa.int/tap-server/tap/async"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "gaia-dr3-sky-counts")
OUT = os.path.join(HERE, "extract", "sky-counts-hpx5.csv")
STARS_OUT = os.path.join(HERE, "extract", "stars.csv")
NPIX5 = 12288
TOTAL = 1811709771          # the number of sources in gaiadr3.gaia_source (Gaia Collaboration, Vallenari et al. 2023)
STARS = (("Proxima Centauri", 5853498713190525696), ("61 Cygni A", 1872046609345556480),
         ("61 Cygni B", 1872046574983497216))
UA = {"User-Agent": "Mozilla/5.0 (data check)"}


def run(query: str, path: str) -> str:
    """Run one ADQL query as an asynchronous job and keep its CSV answer at path."""
    if os.path.exists(path):
        return open(path, encoding="utf-8").read()
    data = urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "PHASE": "RUN",
                                   "QUERY": query}).encode()
    for attempt in range(8):
        try:
            req = urllib.request.Request(TAP, data=data, headers=UA)
            with urllib.request.urlopen(req, timeout=120) as r:
                job = r.geturl()
            break
        except urllib.error.HTTPError as e:
            if e.code in (303,):
                job = e.headers["Location"]
                break
            time.sleep(20 * (attempt + 1))
    else:
        raise RuntimeError("the archive did not take the job")
    while True:
        time.sleep(3)
        with urllib.request.urlopen(urllib.request.Request(job + "/phase", headers=UA), timeout=60) as r:
            phase = r.read().decode().strip()
        if phase == "COMPLETED":
            break
        if phase in ("ERROR", "ABORTED"):
            raise RuntimeError(phase)
    with urllib.request.urlopen(urllib.request.Request(job + "/results/result", headers=UA), timeout=300) as r:
        text = r.read().decode()
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return text


def piece(level: int, q: int) -> dict[int, int]:
    """The counts of the level-5 pixels inside the pixel q of the given level."""
    shift = 35 + 2 * (12 - level)
    lo, hi = q << shift, (q + 1) << shift
    query = (f"SELECT source_id/562949953421312 AS hpx5, COUNT(*) AS n FROM gaiadr3.gaia_source "
             f"WHERE source_id >= {lo} AND source_id < {hi} GROUP BY hpx5")
    text = run(query, os.path.join(RAW, f"l{level}-{q}.csv"))
    out = {}
    for r in csv.DictReader(io.StringIO(text)):
        p, n = int(r["hpx5"]), int(r["n"])
        assert p >> (2 * (5 - level)) == q, (level, q, p)
        out[p] = n
    return out


def main():
    os.makedirs(RAW, exist_ok=True)
    counts: dict[int, int] = {}
    for q in range(192):
        try:
            got = piece(2, q)
        except RuntimeError:
            got = {}
            for k in range(4):
                got |= piece(3, 4 * q + k)
        assert not set(got) & set(counts)
        counts |= got
    assert sorted(counts) == list(range(NPIX5)), len(counts)
    assert sum(counts.values()) == TOTAL, sum(counts.values())
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["hpx5", "n"])
        for p in range(NPIX5):
            w.writerow([p, counts[p]])
    ids = ", ".join(str(s) for _, s in STARS)
    text = run("SELECT source_id, ra, dec, parallax, parallax_error, phot_g_mean_mag FROM gaiadr3.gaia_source "
               f"WHERE source_id IN ({ids})", os.path.join(RAW, "stars.csv"))
    by = {int(r["source_id"]): r for r in csv.DictReader(io.StringIO(text))}
    with open(STARS_OUT, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["name", "source_id", "ra_deg", "dec_deg", "parallax_mas", "parallax_error_mas", "g_mag"])
        for name, sid in STARS:
            r = by[sid]
            w.writerow([name, sid, r["ra"], r["dec"], r["parallax"], r["parallax_error"], r["phot_g_mean_mag"]])


if __name__ == "__main__":
    main()
