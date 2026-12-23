"""Fetch measured masses and radii of white dwarfs, with their errors, for the radius-against-mass plot of A1
Chapter 9: the three white dwarfs in nearby visual binaries with dynamical masses (Sirius B, 40 Eridani B,
Procyon B) and the white dwarfs in the eclipsing binaries compiled by Parsons et al. (2017).

Sources, fetched on 2026-12-22 (the LaTeX sources of the papers on arXiv, version 1, each checked by SHA-256):
1. H. E. Bond et al., ApJ 840, 70 (2017), arXiv:1703.10625 (Sirius B): the mass from its table "Dynamical Masses for
   Sirius System" (Table 6), the effective temperature and radius from its section "Astrophysics of the White Dwarf
   Sirius B" (Section 8).
2. H. E. Bond, P. Bergeron and A. Bedard, ApJ 848, 16 (2017), arXiv:1709.00478 (40 Eridani B): its Table 1
   "Astrophysical Parameters for White Dwarfs in Nearby Visual Binaries", checked against its Sections 3 and 4.
3. H. E. Bond et al., ApJ 813, 106 (2015), arXiv:1510.00485 (Procyon B): the mass from its table "Dynamical Masses
   for Procyon System" (Table 10), the effective temperature and radius from its Section 8.1 "Testing White-Dwarf
   Physics".
4. S. G. Parsons et al., MNRAS 470, 4473 (2017), arXiv:1706.05016: its Table 2 (label tab:wdparas in the source),
   "White dwarf mass-radius measurements obtained from eclipsing binaries", 26 white dwarfs. The table is not in
   VizieR (no catalogue J/MNRAS/470/4473 on 2026-12-22), so it is read from the LaTeX source; the references of its
   last column are named from the bibliography file wd_mr.bbl of the same source.

The values are kept as the strings printed in the papers (no rounding; the thousands comma of "25,369" is dropped).
All errors in these sources are symmetric (one number after the plus-minus sign), so each row has one error per quantity.

The script reads the .tex files from the gzipped tar archives in memory; it does not unpack them.

Run: python fetch.py  (standard library only; the cache is $XDG_CACHE_HOME/physics3/white-dwarf-masses)
"""
import csv
import hashlib
import io
import os
import re
import socket
import tarfile
import time
import urllib.error
import urllib.request

SOURCES = {  # key: (arXiv id, sha256 of the source archive, the .tex file in it)
    "bond2017": ("1703.10625v1", "05ad7e91ce08a692dac2bbefa5873d0b55d08fb408ff78d735f00910bde0d569",
                 "sirius_hst_astroph.tex"),
    "bond2017b": ("1709.00478v1", "da8df9855be14f675697b56a051319e45df23792724fd4887c9f14e21ad85f39",
                  "40eri.rev.astroph.tex"),
    "bond2015": ("1510.00485v1", "7e87e84a1ff5982a2857443b91deeb10da4235cef86ac8f60e41f16bd1e7da44",
                 "astroph_version.tex"),
    "parsons2017": ("1706.05016v1", "f9860570eb700adf204ecb840e6c94be189d8f3aba97a685b5cf2bb14d6e1e6b",
                    "wd_mr.tex"),
}
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "white-dwarf-masses")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
PM = r"\$\s*([0-9][0-9,.]*)\s*\\pm\s*([0-9][0-9.]*)"  # $value\pm error (inside math)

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


def members(key: str, *names: str) -> list[str]:
    """The named files of the arXiv source archive of a paper, as text."""
    arxiv, sha, _ = SOURCES[key]
    data = get(f"https://arxiv.org/src/{arxiv}", f"arXiv-{arxiv}.tar.gz", sha)
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as t:
        return [t.extractfile(n).read().decode("latin-1") for n in names]


def tex(key: str) -> str:
    return members(key, SOURCES[key][2])[0]


def flat(s: str) -> str:
    """Join the lines and squeeze the spaces, so that a phrase broken over lines can be matched."""
    return re.sub(r"\s+", " ", s)


def section(text: str, title: str) -> str:
    i = text.index(title)
    j = text.find("\\section{", i + len(title))
    return text[i:j if j > 0 else len(text)]


def deluxetable(text: str, caption: str) -> str:
    i = text.index(caption)
    return text[i:text.index("\\end{deluxetable}", i)]


def num(s: str) -> str:
    return s.replace(",", "")


def one(pattern: str, text: str, what: str) -> tuple:
    found = re.findall(pattern, text)
    assert len(found) >= 1, f"not found: {what}"
    assert len(set(found)) == 1, f"{what}: different values {found}"
    return found[0] if isinstance(found[0], tuple) else (found[0],)


def visual_binaries() -> list[dict]:
    rows = []
    # Sirius B.
    t = tex("bond2017")
    tab = flat(deluxetable(t, "Dynamical Masses for Sirius System"))
    m, dm = one(r"Mass of Sirius B, \$M_B\$ & [^&]*& [^&]*& " + PM + r" \\, M_\\odot\$", tab, "Sirius B mass")
    sec = flat(section(t, "Astrophysics of the White Dwarf Sirius B"))
    te, dte = one(r"\$\\Teff=([0-9][0-9,]*) \\pm ([0-9]+)\$~K and \$\\log g=", sec, "Sirius B Teff")
    r, dr = one(r"radius of Sirius~B is " + PM + r"\\,R_\\odot\$", sec, "Sirius B radius")
    rows.append(dict(name="Sirius B", mass=m, mass_err=dm, radius_rsun=r, radius_err=dr, teff=num(te),
                     teff_err=dte, source_key="bond2017",
                     method="visual binary; dynamical mass from the orbit (HST and ground-based astrometry) and "
                            "the parallax; radius from the absolute flux of HST STIS spectra and the parallax"))
    # 40 Eridani B, from Table 1 of Bond et al. (2017b), checked against its text.
    t = tex("bond2017b")
    tab = flat(deluxetable(t, "Astrophysical Parameters for White Dwarfs in Nearby Visual"))
    table1 = {}
    for star in ("Procyon B", "Sirius B", "40 Eri B"):
        cells = re.search(re.escape(star) + r" & ([^&]+) & " + PM + r"\$ & ([0-9, ]+) & ?" + PM + r"\$ & ([0-9, ]+) & "
                          + PM + r"\$ & ([0-9]+) \\\\", tab)
        assert cells, f"Table 1 of bond2017b: no row {star}"
        table1[star] = cells.groups()
    sp, te, dte, _, r, dr, _, m, dm, _ = table1["40 Eri B"]
    sec = flat(section(t, "A New Dynamical Mass"))
    assert one(r"parallax is " + PM + r"\\,M_\\sun\$", sec, "40 Eri B mass in the text") == (m, dm)
    sec = flat(section(t, "Astrophysical Parameters of 40 Eri B"))
    assert one(r"We obtain \$R = ([0-9.]+)\\pm([0-9.]+)\\,R_\\sun\$", sec, "40 Eri B radius") == (r, dr)
    assert one(r"final result of \$\\Teff=([0-9,]+)\\pm([0-9]+)\$~K", sec, "40 Eri B Teff") == (te, dte)
    rows.append(dict(name="40 Eridani B", mass=m, mass_err=dm, radius_rsun=r, radius_err=dr, teff=num(te),
                     teff_err=dte, source_key="bond2017b",
                     method="visual binary; dynamical mass from the orbit of Mason et al. (2017) and the "
                            "Hipparcos parallax; radius from photometric fluxes with the spectroscopic Teff and "
                            "the parallax"))
    # Procyon B.
    t = tex("bond2015")
    tab = flat(deluxetable(t, "Dynamical Masses for Procyon System"))
    m, dm = one(r"\$M_B\$ & " + PM + r" \\, M_\\odot\$", tab, "Procyon B mass")
    sec = flat(section(t, "Astrophysics of Procyon B"))
    te, dte = one(r"significantly lower \$\\Teff\$ of \$([0-9]+) \\pm ([0-9]+)\$~K", sec, "Procyon B Teff")
    r, dr = one(r"obtaining \$R_B = ([0-9.]+) \\pm ([0-9.]+)\\,R_\\odot\$", sec, "Procyon B radius")
    rows.append(dict(name="Procyon B", mass=m, mass_err=dm, radius_rsun=r, radius_err=dr, teff=num(te),
                     teff_err=dte, source_key="bond2015",
                     method="visual binary; dynamical mass from the orbit (HST astrometry) and the parallax; "
                            "radius of Provencal et al. (2002) from HST STIS spectra, scaled to the new parallax"))
    # Table 1 of bond2017b repeats Sirius B and Procyon B: check that it agrees with the papers read above.
    for star, row in (("Sirius B", rows[0]), ("Procyon B", rows[2])):
        _, te, dte, _, r, dr, _, m, dm, _ = table1[star]
        assert (num(te), dte, r, dr, m, dm) == (row["teff"], row["teff_err"], row["radius_rsun"], row["radius_err"],
                                                 row["mass"], row["mass_err"]), (star, table1[star], row)
    primary = {"bond2017": "Bond et al. 2017 (ApJ 840, 70)",
               "bond2017b": "Mason et al. 2017 (orbit, mass); Bond et al. 2017 (ApJ 848, 16) (Teff, radius)",
               "bond2015": "Bond et al. 2015 (mass, radius scaled); Provencal et al. 2002 (Teff, radius)"}
    for row in rows:
        row["p_orb_h"] = ""
        row["primary_ref"] = primary[row["source_key"]]
    return rows


def parsons() -> list[dict]:
    text, bbl = members("parsons2017", "wd_mr.tex", "wd_mr.bbl")
    # Table numbers follow the order of the tables in the source: tab:specmeas is Table 1, tab:wdparas Table 2.
    labels = re.findall(r"\\label\{(tab:[a-z]+)\}", text)
    assert labels[:2] == ["tab:specmeas", "tab:wdparas"], labels
    i = text.index("\\label{tab:wdparas}")
    start = text.rindex("\\begin{table*}", 0, i)
    block = text[start:text.index("\\end{table*}", i)]
    cap = flat(block[:block.index("\\label")])
    assert "White dwarf mass-radius measurements obtained from eclipsing binaries" in cap
    # The references of the last column: "(1) This paper, (2) \citet{bours14}, ..."
    refs = dict(re.findall(r"\((\d+)\) \\citet\{([a-z0-9]+)\}", cap))
    assert "(1) This paper" in cap and len(refs) == 8, refs
    names = {}
    journals = {"mnras": "MNRAS", "apj": "ApJ"}
    for k in refs.values():
        start = bbl.rindex("\\bibitem", 0, bbl.index("]{" + k + "}"))
        seg = flat(bbl[start:bbl.find("\\bibitem", start + 1)])
        b = re.match(r"\\bibitem\[\\protect\\citeauthoryear\{.*?\}\{(.*?)\}\{(\d{4})[a-z]?\}\]\{" + k + r"\}", seg)
        j = re.search(r"\\mn@doi \[\\(\w+)\] \{([^}]*)\}", seg)
        vp = re.search(r"\\href \{[^}]*\} \{([0-9]+, [0-9]+)\}", seg)
        assert b and j and vp, (k, seg)
        names[k] = (f"{b[1].replace('{', '').replace('}', '').replace('~', ' ')} {b[2]}, {journals[j[1]]} {vp[1]}, "
                    f"doi:{j[2]}")
    head_at = block.index("Object")
    header = flat(block[head_at:block.index("\\hline", head_at)])
    assert header.startswith("Object & $g$ mag & P$_\\mathrm{orb}$ (h) & $T_\\mathrm{eff}$ (K) & Mass (\\MSUN) & "
                             "Radius (\\RSUN) &"), header
    body = block[block.index("\\hline", head_at) + len("\\hline"):block.rindex("\\hline")]
    rows = []
    for line in body.strip().splitlines():
        cells = [c.strip() for c in line.strip().rstrip("\\").split("&")]
        assert len(cells) == 9, line
        name = cells[0].replace("\\,", " ").replace("$+$", "+").replace("$-$", "-")
        assert re.fullmatch(r"[A-Za-z0-9 +-]+", name), name
        te, dte = re.fullmatch(r"\$([0-9]+)\\pm([0-9]+)\$", cells[3]).groups()
        m, dm = re.fullmatch(r"\$([0-9.]+)\\pm([0-9.]+)\$", cells[4]).groups()
        r, dr = re.fullmatch(r"\$([0-9.]+)\\pm([0-9.]+)\$", cells[5]).groups()
        ref = cells[8]
        rows.append(dict(name=name, mass=m, mass_err=dm, radius_rsun=r, radius_err=dr, teff=te, teff_err=dte,
                         source_key="parsons2017",
                         method="eclipsing binary; mass and radius from the eclipse light curve and the radial "
                                "velocities of both stars" if ref == "1" else
                                "eclipsing binary; measured in the paper of primary_ref, compiled in Table 2 of "
                                "Parsons et al. (2017)",
                         p_orb_h=cells[2],
                         primary_ref="Parsons et al. 2017 (this paper)" if ref == "1" else names[refs[ref]]))
    assert len(rows) == 26, len(rows)
    return rows


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)
    rows = visual_binaries() + parsons()
    cols = ["name", "mass", "mass_err", "radius_rsun", "radius_err", "teff", "teff_err", "source_key", "method",
            "p_orb_h", "primary_ref"]
    with open(os.path.join(EXTRACT, "white-dwarfs.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print(f"{r['name']:20s} M = {r['mass']} +- {r['mass_err']}  R = {r['radius_rsun']} +- {r['radius_err']}  "
              f"Teff = {r['teff']} +- {r['teff_err']}  [{r['source_key']}; {r['primary_ref']}]")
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
