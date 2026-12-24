"""Fetch the first ionization energies of the neutral atoms from the NIST ASD.

Source: A. Kramida, Yu. Ralchenko, J. Reader and the NIST ASD Team, NIST Atomic Spectra Database, Ionization Energies
Data, National Institute of Standards and Technology, Gaithersburg, MD, https://physics.nist.gov/asd. Fetched on
2026-12-24: the ionization energies of the neutral atoms from H to Ds, in eV, as CSV.

The extract keeps, for each element, the atomic number Z, the symbol, the name, the ground configuration with its
closed shells, the ground level, the first ionization energy in eV and its uncertainty. A value in parentheses or
brackets in the database is a calculated or a semi-empirical one; the column kind marks it so.

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/nist-ionization.
"""
import csv
import hashlib
import os
import urllib.parse
import urllib.request

QUERY = {"spectra": "H-Ds i", "submit": "Retrieve Data", "units": "1", "format": "2", "order": "0",
         "at_num_out": "on", "sp_name_out": "on", "ion_charge_out": "on", "el_name_out": "on", "seq_out": "on",
         "shells_out": "on", "conf_out": "on", "level_out": "on", "ion_conf_out": "on", "e_out": "0",
         "unc_out": "on", "biblio": "on"}
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "nist-ionization")
OUT = os.path.join(HERE, "extract")
FILE = "ionization.csv"


def fetch() -> list[list[str]]:
    path = os.path.join(RAW, "ie-neutral.csv")
    if not os.path.exists(path):
        url = "https://physics.nist.gov/cgi-bin/ASD/ie.pl?" + urllib.parse.urlencode(QUERY)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    return [rows[0]] + [[x.strip().lstrip("=").strip('"') for x in r] for r in rows[1:] if r]


def energies() -> list[tuple]:
    rows = fetch()
    assert rows[0][:13] == ["At. num", "Sp. Name", "Ion Charge", "El. Name", "Isoel. Seq.", "Ground Shells (a)",
                            "Ground Config.", "Ground Level", "Ionized Level", "Prefix", "Ionization Energy (eV)",
                            "Suffix", "Uncertainty (b) (eV)"], rows[0]
    out = []
    for r in rows[1:]:
        if len(r) < 13:
            continue
        z, sp, charge, name, _, shells, _, level, _, pre, ie, _, unc = r[:13]
        if not z.isdigit() or charge != "0" or not ie:
            continue
        kind = {"": "measured", "(": "calculated", "[": "semi-empirical"}[pre]
        out.append((int(z), sp.split()[0], name, shells, level, ie, unc, kind))
    return sorted(out)


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    ie = energies()
    by = {r[1]: r[5] for r in ie}
    assert by["H"] == "13.598434599702" and by["He"] == "24.587389011" and by["Ne"] == "21.564541", by
    assert by["Na"] == "5.13907696" and by["Hg"] == "10.437504" and by["Cs"] == "3.89390572743", by
    assert [r[0] for r in ie][:100] == list(range(1, 101)), ie
    path = os.path.join(OUT, FILE)
    with open(path, "w", newline="") as f:
        f.write("# First ionization energies of the neutral atoms, from the NIST Atomic Spectra Database, by"
                " data/Q1/nist-ionization/fetch.py; eV\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["Z", "symbol", "name", "ground_shells", "ground_level", "ie_eV", "unc_eV", "kind"])
        w.writerows(ie)
    check(path, "extract/" + FILE)
    print(f"{len(ie)} elements, from Z = {ie[0][0]} to {ie[-1][0]}")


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
