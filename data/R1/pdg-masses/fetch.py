"""Fetch the masses and widths of the Review of Particle Physics 2024, check them and write the extract.

Source: S. Navas et al. (Particle Data Group), Review of Particle Physics, Phys. Rev. D 110, 030001 (2024), and the
table of masses, widths and Monte Carlo numbers that the Particle Data Group made from it for programs on
31 May 2024, https://pdg.lbl.gov/2024/mcdata/mass_width_2024.txt. The content of the 2024 Review is under
CC BY 4.0 (https://pdg.lbl.gov/2024/copyright.html).

The table has fixed columns (Fortran FORMAT (BN, 4I8, 2(1X,E18.0, 1X,E8.0, 1X,E8.0), 1X,A21)):
the Monte Carlo numbers in columns 1 to 32, the mass and its positive and negative errors in columns 34 to 51,
53 to 60 and 62 to 69, the width and its errors in columns 71 to 88, 90 to 97 and 99 to 106, and the name and the
charges in columns 108 to 128. All masses and widths are in GeV.

The extract, extract/masses.csv, keeps the rows of the particles that volume R1 uses, with the mass, its error
(the table gives equal positive and negative errors for all of them), the width and its error as the table prints
them, and the section of the Particle Listings of the Review in which the particle stands. An empty width means
that the table gives none: the particle is stable, or its width is not measured.

Run: python3 -I fetch.py  (standard library only). The table of 32 kB goes to a cache outside the repository,
$XDG_CACHE_HOME/physics3/pdg-masses.
"""
import csv
import hashlib
import os
import urllib.request

URL = "https://pdg.lbl.gov/2024/mcdata/mass_width_2024.txt"
RAW_SHA = "9d6024da6705fcab556f1136053c802fef77ad69b28eabdc1cd1d9284b6e2f6c"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "pdg-masses")

# Monte Carlo number, name in the extract, section of the Particle Listings.
ROWS = [
    (22, "photon", "Gauge and Higgs bosons"),
    (23, "Z", "Gauge and Higgs bosons"),
    (24, "W+", "Gauge and Higgs bosons"),
    (11, "electron", "Leptons"),
    (13, "muon", "Leptons"),
    (211, "pi+", "Light unflavored mesons"),
    (111, "pi0", "Light unflavored mesons"),
    (221, "eta", "Light unflavored mesons"),
    (113, "rho(770)", "Light unflavored mesons"),
    (223, "omega(782)", "Light unflavored mesons"),
    (333, "phi(1020)", "Light unflavored mesons"),
    (321, "K+", "Strange mesons"),
    (443, "J/psi(1S)", "c c-bar mesons"),
    (100443, "psi(2S)", "c c-bar mesons"),
    (553, "Upsilon(1S)", "b b-bar mesons"),
    (100553, "Upsilon(2S)", "b b-bar mesons"),
    (200553, "Upsilon(3S)", "b b-bar mesons"),
    (2212, "proton", "N baryons"),
    (2112, "neutron", "N baryons"),
]


def fetch() -> str:
    os.makedirs(RAW, exist_ok=True)
    path = os.path.join(RAW, "mass_width_2024.txt")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    data = open(path, "rb").read()
    assert hashlib.sha256(data).hexdigest() == RAW_SHA, "mass_width_2024.txt is not the table of 31 May 2024"
    return data.decode("ascii")


def parse(text: str) -> dict:
    table = {}
    for line in text.splitlines():
        if line.startswith("*") or not line.strip():
            continue
        line = line.ljust(128)
        ids = [int(line[i:i + 8]) for i in range(0, 32, 8) if line[i:i + 8].strip()]
        row = {
            "mass": line[33:51].strip(), "mass_plus": line[52:60].strip(), "mass_minus": line[61:69].strip(),
            "width": line[70:88].strip(), "width_plus": line[89:97].strip(), "width_minus": line[98:106].strip(),
            "name": line[107:128].strip(),
        }
        for i in ids:
            table[i] = row
    return table


def main():
    table = parse(fetch())
    out = []
    for mc, name, listing in ROWS:
        r = table[mc]
        assert float(r["mass_plus"]) == -float(r["mass_minus"]), name
        width, werr = r["width"], r["width_plus"]
        if float(width) == 0.0:
            width, werr = "", ""
        else:
            assert float(r["width_plus"]) == -float(r["width_minus"]), name
        out.append([name, mc, r["mass"], r["mass_plus"].lstrip("+"), width, werr.lstrip("+"), listing])
    m = {row[0]: float(row[2]) for row in out}
    # Checks against values that the Review prints in its summary tables.
    assert abs(m["proton"] - 0.93827208816) < 1e-12
    assert abs(m["electron"] - 0.00051099895) < 1e-13
    assert abs(m["Z"] - 91.1880) < 1e-6
    assert m["photon"] == 0.0
    assert m["pi+"] > m["muon"] + m["electron"] and m["J/psi(1S)"] < m["psi(2S)"] < m["Upsilon(1S)"]
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    with open(os.path.join(HERE, "extract", "masses.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["particle", "mc_id", "mass_GeV", "mass_err_GeV", "width_GeV", "width_err_GeV", "listing"])
        w.writerows(out)
    h = hashlib.sha256(open(os.path.join(HERE, "extract", "masses.csv"), "rb").read()).hexdigest()
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        f.write(f"{h}  extract/masses.csv\n")
    print(f"{len(out)} rows written")


if __name__ == "__main__":
    main()
