"""Fetch the lines of the Lyman, Balmer and Paschen series of hydrogen from the NIST Atomic Spectra Database.

Source: A. Kramida, Yu. Ralchenko, J. Reader and the NIST ASD Team, NIST Atomic Spectra Database, National Institute
of Standards and Technology, Gaithersburg, MD, https://physics.nist.gov/asd. Fetched on 2026-12-22: the lines of
H I from 90 nm to 125 nm (wavelengths in vacuum) and from 360 nm to 1900 nm (wavelengths in air), as CSV.

The database lists each line of hydrogen twice: as the separate fine-structure components, and as the whole line
from level n to level n', with its observed wavelength and a relative intensity. The extract keeps the whole lines
that have an observed wavelength: the series (Lyman ends on n = 1, Balmer on n = 2, Paschen on n = 3), the lower and
the upper n, the observed wavelength and its uncertainty (nm), the Ritz wavelength (nm), the medium of the
wavelength (vacuum below 200 nm, air above) and the relative intensity of the database.

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/nist-h-lines.
"""
import csv
import hashlib
import os
import urllib.parse
import urllib.request

BASE = {"spectra": "H I", "unit": "1", "de": "0", "format": "2", "line_out": "0", "remove_js": "on", "en_unit": "0",
        "output": "0", "page_size": "15", "show_obs_wl": "1", "show_calc_wl": "1", "unc_out": "1", "order_out": "0",
        "show_av": "2", "tsb_value": "0", "A_out": "0", "intens_out": "on", "allowed_out": "1", "forbid_out": "1",
        "conf_out": "on", "term_out": "on", "enrg_out": "on", "J_out": "on", "submit": "Retrieve Data"}
RANGES = [("vacuum", "90", "125"), ("air", "360", "1900")]
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "nist-h-lines")
OUT = os.path.join(HERE, "extract", "h-lines.csv")
SERIES = {"1s": "Lyman", "2": "Balmer", "3": "Paschen"}


def fetch(lo: str, hi: str) -> list[list[str]]:
    path = os.path.join(RAW, f"h-i-{lo}-{hi}.csv")
    if not os.path.exists(path):
        url = "https://physics.nist.gov/cgi-bin/ASD/lines1.pl?" + urllib.parse.urlencode(BASE | {"low_w": lo,
                                                                                              "upp_w": hi})
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    medium = "vac" if float(lo) < 200 else "air"
    assert rows[0][:5] == [f"obs_wl_{medium}(nm)", "unc_obs_wl", f"ritz_wl_{medium}(nm)", "unc_ritz_wl",
                           "intens"], rows[0]
    return [[x.strip().lstrip("=").strip('"') for x in r] for r in rows[1:] if r]


def main():
    os.makedirs(RAW, exist_ok=True)
    out = []
    for medium, lo, hi in RANGES:
        for r in fetch(lo, hi):
            obs, unc, ritz, inten, lower, upper = r[0], r[1], r[2], r[4], r[9], r[12]
            if obs and inten and lower in SERIES and upper.isdigit():
                n1 = 1 if lower == "1s" else int(lower)
                out.append((SERIES[lower], n1, int(upper), obs, unc, ritz, medium, inten))
    out.sort(key=lambda o: (o[1], o[2]))
    balmer = {o[2]: o[3] for o in out if o[0] == "Balmer"}
    assert balmer[3] == "656.279" and balmer[4] == "486.135" and balmer[5] == "434.0472", balmer
    assert {o[0] for o in out} == set(SERIES.values())
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        f.write("# H I lines of the Lyman, Balmer and Paschen series, whole lines with an observed wavelength, from the"
                " NIST Atomic Spectra Database, by data/Q1/nist-h-lines/fetch.py; nm, vacuum below 200 nm, air above\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["series", "n_lower", "n_upper", "obs_wl_nm", "unc_nm", "ritz_wl_nm", "medium", "intensity"])
        w.writerows(out)
    check(OUT, "extract/h-lines.csv")
    for s in SERIES.values():
        n = [o for o in out if o[0] == s]
        print(f"{s}: {len(n)} lines, n = {n[0][2]} to {n[-1][2]}")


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
