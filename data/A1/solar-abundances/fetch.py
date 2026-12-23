"""Fetch the abundances of the elements in the Sun, for the abundance plot of A1 Chapter 9: the present-day solar
photospheric abundances and the CI-chondrite (meteoritic) abundances of Asplund, Amarsi and Grevesse (2021).

Source, fetched on 2026-12-23: the LaTeX source of M. Asplund, A. M. Amarsi and N. Grevesse, "The chemical make-up
of the Sun: A 2020 vision", Astronomy and Astrophysics 653, A141 (2021), doi:10.1051/0004-6361/202140445, on arXiv as
arXiv:2105.01661v2 (https://arxiv.org/src/2105.01661v2, checked by SHA-256). The paper is open access under
CC BY 4.0 (the licence that Crossref gives for the DOI).

The table read is Table 2 (label t:abund in the source, the second table of the paper): "Present-day solar
photospheric abundances together with those in CI chondrites (Palme et al. 2014), renormalised to the solar Si
abundance". Abundances are log eps(X) = log10(N_X / N_H) + 12, so that hydrogen has 12.00. The table has two
blocks of columns side by side (Z 1 to 42, then Z 44 to 92); each row of the LaTeX source holds one element of each
block. An element is listed with a photospheric value, a CI value, or both, and a comment (for example "meteorites"
where the photosphere gives no value, "helioseismology" for He, "solar wind" for Ne, Ar and Kr).

The column `plotted` is the photospheric value where there is one, and otherwise the CI value (`plotted_from` says
which). This is the rule of Fig. 1 of the paper (its file SunZ.pdf), except that the paper shifts the CI values by
the small trend it finds with condensation temperature (its Sect. 4.3), and the extract does not. Elements with no
stable isotope and no value in the table (Tc, Pm, Po to Ac, Pa) are left out.

The script reads sun_abund2.tex from the gzipped tar archive in memory; it does not unpack it.

Run: python fetch.py  (standard library only; the cache is $XDG_CACHE_HOME/physics3/solar-abundances)
"""
import csv
import hashlib
import io
import os
import re
import socket
import tarfile
import time
import urllib.request

ARXIV = "2105.01661v2"
SHA = "e1642d718d074b7acca9a008b5e9cd80029793e29d3a70b1a344a40378f6c906"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "solar-abundances")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}

# Where IPv6 does not work, urllib waits for its time-out before it tries IPv4. So try IPv4 first.
_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: sorted(_getaddrinfo(*a, **k), key=lambda x: x[0] != socket.AF_INET)


def get(url: str, name: str, sha: str) -> bytes:
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        for attempt in range(5):
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                    data = r.read()
                break
            except OSError:
                if attempt == 4:
                    raise
            time.sleep(10 * (attempt + 1))
        with open(path, "wb") as f:
            f.write(data)
    data = open(path, "rb").read()
    got = hashlib.sha256(data).hexdigest()
    assert got == sha, f"{name}: SHA-256 {got}, expected {sha}"
    return data


def table2() -> list[dict]:
    data = get(f"https://arxiv.org/src/{ARXIV}", f"arXiv-{ARXIV}.tar.gz", SHA)
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:*") as t:
        text = t.extractfile("sun_abund2.tex").read().decode("utf-8")
    labels = re.findall(r"\\label\{(t:[a-z_A-Z]+)\}", text)
    assert labels[:2] == ["t:analysis_summary", "t:abund"], labels  # so t:abund is Table 2
    i = text.index("\\label{t:abund}")
    block = text[text.rindex("\\begin{table", 0, i):text.index("\\end{table", i)]
    cap = re.sub(r"\s+", " ", block)
    assert "Present-day solar photospheric abundances together with those in CI chondrites" in cap
    assert "renormalised to the solar Si abundance" in cap
    head = re.sub(r"\s+", " ", block[block.index("Z "):block.index("\\\\", block.index("Z "))])
    assert head.strip() == ("Z & Element & Photosphere & CI chondrites & Comments & Z & Element & Photosphere & "
                            "CI chondrites & Comments"), head
    body = block[block.index("\\hline", block.index("Comments \\\\")):block.rindex("\\hline")]
    pm = re.compile(r"^\$\s*(-?[0-9.]+)\s*\\pm\s*([0-9.]+)\s*\$$")
    rows = []
    for line in body.splitlines():
        line = line.strip()
        if not line.endswith("\\\\"):
            continue
        cells = [c.strip() for c in line[:-2].split("&")]
        assert len(cells) == 10, line
        for z, el, ph, ci, com in (cells[:5], cells[5:]):
            if not z:
                assert not (el or ph or ci or com), line
                continue
            p = pm.match(ph) if ph else None
            m = pm.match(ci) if ci else None
            assert (p or not ph) and (m or not ci), line
            assert re.fullmatch(r"[A-Z][a-z]?", el), el
            row = dict(z=int(z), element=el,
                       photosphere=p[1] if p else "", photosphere_err=p[2] if p else "",
                       ci_chondrites=m[1] if m else "", ci_chondrites_err=m[2] if m else "",
                       comment=com)
            row["plotted"], row["plotted_err"], row["plotted_from"] = (
                (p[1], p[2], "photosphere") if p else (m[1], m[2], "CI chondrites"))
            rows.append(row)
    rows.sort(key=lambda r: r["z"])
    zs = [r["z"] for r in rows]
    assert len(zs) == len(set(zs)) == 83, len(zs)
    assert set(range(1, 93)) - set(zs) == {43, 61, 84, 85, 86, 87, 88, 89, 91}, sorted(set(range(1, 93)) - set(zs))
    by = {r["element"]: r for r in rows}
    assert by["H"]["photosphere"] == "12.00" and by["Fe"]["photosphere"] == "7.46" and by["He"]["photosphere"] == \
        "10.914", (by["H"], by["Fe"], by["He"])
    return rows


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)
    rows = table2()
    cols = ["z", "element", "photosphere", "photosphere_err", "ci_chondrites", "ci_chondrites_err", "comment",
            "plotted", "plotted_err", "plotted_from"]
    with open(os.path.join(EXTRACT, "solar-abundances.csv"), "w", newline="") as f:
        f.write("# Asplund, Amarsi and Grevesse 2021, A&A 653, A141, Table 2 (CC BY 4.0); log eps, H = 12\n")
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    n = sum(r["plotted_from"] == "photosphere" for r in rows)
    print(f"{len(rows)} elements: {n} from the photosphere, {len(rows) - n} from CI chondrites only")
    out = sorted(os.listdir(EXTRACT))
    sums = os.path.join(HERE, "SHA256SUMS")
    new = "".join(f"{hashlib.sha256(open(os.path.join(EXTRACT, p), 'rb').read()).hexdigest()}  extract/{p}\n"
                  for p in out)
    if os.path.exists(sums):
        old = open(sums).read()
        print("the extract is as before" if old == new else f"a checksum changed:\nnow\n{new}before\n{old}")
    else:
        with open(sums, "w") as f:
            f.write(new)


if __name__ == "__main__":
    main()
