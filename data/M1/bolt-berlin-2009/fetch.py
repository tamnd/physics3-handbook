"""Fetch the split times of Usain Bolt in the 100 m final of Berlin 2009 and write the extract.

Source: O. Helene and M. T. Yamashita, "The force, power, and energy of the 100 meter sprint", American Journal of
Physics 78 (2010) 307-309, doi:10.1119/1.3274162. The script reads Table I of the arXiv version 0911.1952v2
(18 February 2010, the version accepted by the journal); version v1 (10 November 2009) has the same numbers.
The authors took the times from the biomechanics report of the IAAF and give a standard deviation of 0.02 s.
Fetched on 2026-12-18.

The script downloads the LaTeX source of v2, finds Table I, and keeps the column "Berlin 2009" (the measured times,
not the fitted ones) and the reaction time. The source goes to a cache outside the repository
($XDG_CACHE_HOME/physics3/bolt-berlin-2009).

Run: python fetch.py  (standard library only). It prints the table and writes extract/splits.csv and
extract/meta.json, then SHA256SUMS.
"""
import hashlib
import io
import json
import os
import re
import tarfile
import urllib.request

VERSION = "0911.1952v2"
URL = f"https://arxiv.org/e-print/{VERSION}"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "bolt-berlin-2009")
OUT = os.path.join(HERE, "extract")
SIGMA_T = 0.02


def get(url, name):
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        req = urllib.request.Request(url, headers={"User-Agent": "physics3-data-fetch"})
        with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    return path


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def table_one(tex):
    """The rows (distance, Berlin 2009 time) of Table I and the reaction time of Berlin 2009."""
    start = tex.index(r"\begin{table}")
    body = tex[start:tex.index(r"\end{table}", start)]
    assert r"\label{tab1}" in body
    rows = []
    for line in body.splitlines():
        cells = [c.strip() for c in line.replace(r"\\", "").split("&")]
        if len(cells) == 5 and re.fullmatch(r"\d+", cells[0]):
            rows.append((int(cells[0]), float(cells[3])))
        if cells and cells[0].startswith("Reaction time"):
            reaction = float(cells[3])
    return rows, reaction


if __name__ == "__main__":
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    tgz = get(URL, f"{VERSION}.tar.gz")
    with tarfile.open(tgz) as t:
        tex = t.extractfile("100m.tex").read().decode("latin-1")
    open(os.path.join(RAW, "100m.tex"), "w", encoding="latin-1").write(tex)
    rows, reaction = table_one(tex)
    assert [d for d, _ in rows] == list(range(10, 101, 10)) and rows[-1][1] == 9.58 and reaction == 0.146
    with open(os.path.join(OUT, "splits.csv"), "w") as f:
        f.write("x_m,t_s\n0,0.00\n")
        for d, t in rows:
            f.write(f"{d},{t:.2f}\n")
            print(f"{d:4d} m  {t:5.2f} s")
    meta = {"athlete": "Usain Bolt", "event": "100 m final, IAAF World Championships, Berlin, 16 August 2009",
            "time_origin": "the start gun", "reaction_time_s": reaction, "sigma_t_s": SIGMA_T,
            "source": f"Helene and Yamashita 2010, Table I, arXiv:{VERSION}", "doi": "10.1119/1.3274162",
            "original": "biomechanics report of the IAAF (Graubner and Nixdorf)"}
    json.dump(meta, open(os.path.join(OUT, "meta.json"), "w"), indent=1)
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        f.write(f"{sha(tgz)}  raw/{VERSION}.tar.gz\n")
        for nm in ("splits.csv", "meta.json"):
            f.write(f"{sha(os.path.join(OUT, nm))}  extract/{nm}\n")
