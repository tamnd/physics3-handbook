"""Fetch the visible lines of neutral mercury from the NIST Atomic Spectra Database and write the extract.

Source: A. Kramida, Yu. Ralchenko, J. Reader and the NIST ASD Team, NIST Atomic Spectra Database,
National Institute of Standards and Technology, Gaithersburg, MD, https://physics.nist.gov/asd. Fetched on
2026-12-22: the lines of Hg I from 380 nm to 700 nm, wavelengths in air, as CSV.

The extract keeps the lines with an observed wavelength and a relative intensity of 300 or more: the lines that a
phone spectrometer can see in the light of a fluorescent lamp. Each row has the observed wavelength in air (nm), its
uncertainty (nm), the Ritz wavelength in air (nm), the relative intensity of the database (a rough guide to the
strength in an arc, not a calibrated value) and the lower and upper levels as configuration, term and J.

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/nist-hg-lines.
"""
import csv
import hashlib
import os
import urllib.parse
import urllib.request

QUERY = {"spectra": "Hg I", "low_w": "380", "upp_w": "700", "unit": "1", "de": "0", "format": "2", "line_out": "0",
         "remove_js": "on", "en_unit": "0", "output": "0", "page_size": "15", "show_obs_wl": "1",
         "show_calc_wl": "1", "unc_out": "1", "order_out": "0", "show_av": "2", "tsb_value": "0", "A_out": "0",
         "intens_out": "on", "allowed_out": "1", "forbid_out": "1", "conf_out": "on", "term_out": "on",
         "enrg_out": "on", "J_out": "on", "submit": "Retrieve Data"}
URL = "https://physics.nist.gov/cgi-bin/ASD/lines1.pl?" + urllib.parse.urlencode(QUERY)
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "nist-hg-lines")
OUT = os.path.join(HERE, "extract", "hg-lines.csv")
IMIN = 300
# The five lines that the book uses, as the database gives them (nm, in air)
BOOK = {"404.6565", "435.8335", "546.0750", "576.9610", "579.0670"}


def fetch() -> list[dict]:
    path = os.path.join(RAW, "hg-i-380-700.csv")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    head = rows[0]
    assert head[0] == "obs_wl_air(nm)", head
    clean = [[x.strip().lstrip("=").strip('"') for x in r] for r in rows[1:] if r]
    return [dict(zip(head, r)) for r in clean]


def main():
    os.makedirs(RAW, exist_ok=True)
    out = []
    for r in fetch():
        inten = "".join(ch for ch in r["intens"] if ch.isdigit())
        if r["obs_wl_air(nm)"] and inten and int(inten) >= IMIN:
            out.append((r["obs_wl_air(nm)"], r["unc_obs_wl"], r["ritz_wl_air(nm)"], r["intens"],
                        r["conf_i"], r["term_i"], r["J_i"], r["conf_k"], r["term_k"], r["J_k"]))
    assert BOOK <= {o[0] for o in out}, out
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        f.write("# Hg I lines, 380 to 700 nm, intensity 300 or more, from the NIST Atomic Spectra Database,"
                " by data/Q1/nist-hg-lines/fetch.py; wavelengths in air in nm\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["obs_wl_air_nm", "unc_nm", "ritz_wl_air_nm", "intensity", "conf_lower", "term_lower", "J_lower",
                    "conf_upper", "term_upper", "J_upper"])
        w.writerows(out)
    check(OUT, "extract/hg-lines.csv")
    print(f"{len(out)} lines, from {out[0][0]} nm to {out[-1][0]} nm")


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
