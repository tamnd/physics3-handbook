"""Fetch the fine-structure levels of hydrogen and the ionization energies of H, He and Li from the NIST ASD.

Source: A. Kramida, Yu. Ralchenko, J. Reader and the NIST ASD Team, NIST Atomic Spectra Database, National Institute
of Standards and Technology, Gaithersburg, MD, https://physics.nist.gov/asd. Fetched on 2026-12-23: the energy levels
of H I (cm-1, above the ground level 1s), and the ionization energies (eV) of the six spectra H I, He I, He II, Li I,
Li II and Li III, as CSV.

The extract keeps the levels of H I with n = 1 to 6 that the database resolves by l and j: the principal number n,
the orbital letter, j, the level in cm-1 and its uncertainty, and a flag "calc" for a level that the database prints
in brackets (a level from theory, not from a measured line). It also keeps the ionization limit of H I. The second
file keeps the ionization energy of each spectrum and its uncertainty.

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/nist-levels.
"""
import csv
import hashlib
import os
import urllib.parse
import urllib.request

LEVELS = {"de": "0", "spectrum": "H I", "submit": "Retrieve Data", "units": "0", "format": "2", "output": "0",
          "page_size": "15", "multiplet_ordered": "0", "conf_out": "on", "term_out": "on", "level_out": "on",
          "unc_out": "1", "j_out": "on", "temp": ""}
IONS = {"spectra": "H-Li", "units": "1", "format": "2", "order": "0", "at_num_out": "on", "sp_name_out": "on",
        "ion_charge_out": "on", "el_name_out": "on", "seq_out": "on", "shells_out": "on", "level_out": "on",
        "ion_conf_out": "on", "e_out": "0", "unc_out": "on", "biblio": "on", "submit": "Retrieve Data"}
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "nist-levels")
OUT = os.path.join(HERE, "extract")


def fetch(name: str, script: str, query: dict) -> list[list[str]]:
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        url = f"https://physics.nist.gov/cgi-bin/ASD/{script}?" + urllib.parse.urlencode(query)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    return [rows[0]] + [[x.strip().lstrip("=").strip('"') for x in r] for r in rows[1:] if r]


def levels() -> list[tuple]:
    rows = fetch("h-i-levels.csv", "energy1.pl", LEVELS)
    assert rows[0][:7] == ["Configuration", "Term", "J", "Prefix", "Level (cm-1)", "Suffix",
                           "Uncertainty (cm-1)"], rows[0]
    out = []
    for conf, term, j, pre, level, _, unc, *_ in rows[1:]:
        if term == "Limit":
            out.append(("limit", "", "", level, unc, ""))
        elif conf[:-1].isdigit() and conf[-1] in "spdfgh" and int(conf[:-1]) <= 6:
            out.append((int(conf[:-1]), conf[-1], j, level, unc, "calc" if pre == "[" else ""))
    return out


def ions() -> list[tuple]:
    rows = fetch("h-li-ionization.csv", "ie.pl", IONS)
    head = rows[0]
    i, k = head.index("Sp. Name"), head.index("Ionization Energy (eV)")
    u = head.index("Uncertainty (eV)")
    return [(int(r[0]), r[i], r[k], r[u]) for r in rows[1:]]


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    lev, ion = levels(), ions()
    by = {(r[0], r[1], r[2]): r[3] for r in lev}
    assert by[(2, "s", "1/2")] == "82258.9543992821" and by[(3, "d", "5/2")] == "97492.355566", by
    assert by[("limit", "", "")] == "109678.77174307"
    assert len([r for r in lev if r[0] == 6]) == 11, lev
    ie = {r[1]: r[2] for r in ion}
    assert ie["H I"] == "13.598434599702" and ie["He I"] == "24.587389011" and ie["Li III"] == "122.45435913", ie
    assert len(ion) == 6
    files = {"h-levels.csv": ("# H I levels with n = 1 to 6 resolved by l and j, and the ionization limit, from the NIST"
                              " Atomic Spectra Database, by data/Q1/nist-levels/fetch.py; cm-1 above 1s; calc marks"
                              " a level from theory\n",
                              ["n", "l", "j", "level_cm-1", "unc_cm-1", "flag"], lev),
             "ionization-energies.csv": ("# Ionization energies of H I, He I, He II, Li I, Li II and Li III from the"
                                         " NIST Atomic Spectra Database, by data/Q1/nist-levels/fetch.py; eV\n",
                                         ["Z", "spectrum", "ionization_energy_eV", "unc_eV"], ion)}
    for name, (comment, header, rows) in files.items():
        path = os.path.join(OUT, name)
        with open(path, "w", newline="") as f:
            f.write(comment)
            w = csv.writer(f, lineterminator="\n")
            w.writerow(header)
            w.writerows(rows)
        check(path, "extract/" + name)
    print(f"{len(lev) - 1} levels of H I, {len(ion)} ionization energies")


def check(path, name):
    digest = hashlib.sha256(open(path, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    old = {}
    if os.path.exists(sums):
        old = {n: h for h, n in (ln.split() for ln in open(sums) if ln.strip())}
    if name in old:
        print(f"{name} is as before" if old[name] == digest else
              f"{name} changed: SHA-256 {digest}, before {old[name]}; check the database")
    else:
        with open(sums, "a") as f:
            f.write(f"{digest}  {name}\n")


if __name__ == "__main__":
    main()
