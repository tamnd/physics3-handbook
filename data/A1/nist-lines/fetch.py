"""Fetch the visible lines of He I, Na I, Mg I, Ca II and Fe I from the NIST Atomic Spectra Database.

Source: A. Kramida, Yu. Ralchenko, J. Reader and the NIST ASD Team, NIST Atomic Spectra Database,
National Institute of Standards and Technology, Gaithersburg, MD, https://physics.nist.gov/asd. Fetched on
2026-12-22: the lines of each spectrum from 380 nm to 700 nm, wavelengths in air, as CSV.

The extract `lines.csv` keeps the lines named in BOOK and, for He I and Na I, also the lines with an observed
wavelength and a relative intensity at or above the floor of that spectrum (FLOOR). For Mg I, Ca II and Fe I it
keeps only the lines in BOOK, since Fe I has thousands of lines. Each row has the spectrum, the observed
wavelength in air (nm), its uncertainty (nm), the Ritz wavelength in air (nm), the relative intensity of the
database (a rough guide to the strength in the source of the measurement, not a calibrated value, and not
comparable between spectra) and the lower and upper levels as configuration, term and J. Where the database
splits one observed line into components (the fine structure of He I), the extract keeps one row, with the
levels of the component of the largest transition probability.

The extract `fraunhofer.csv` gives the letters of dark lines of the solar spectrum that go back to Fraunhofer
(1817), with the later names E2, b1, b2 and b4 for single lines of his groups E and b, and D3 for the helium line
of 1868. It keeps the letters that belong to one line of one atom or ion, with the line of the database that
each one is. The letters A and B (bands of oxygen in the air) and G (a blend of lines of iron, calcium and the CH
molecule) are left out. D3 is a bright line of helium in the spectrum of the chromosphere and of prominences,
seen in the eclipse of 1868; it is not a dark line of the disk. The hydrogen letters C, F and h are in
data/Q1/nist-h-lines.

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/nist-lines.
"""
import csv
import hashlib
import os
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "nist-lines")
SPECTRA = ["He I", "Na I", "Mg I", "Ca II", "Fe I"]
# Intensity floor of each spectrum (the intensities are on a different scale in each spectrum)
FLOOR = {"He I": 50, "Na I": 1000}
# Lines kept by name (nm, in air, as the database gives the observed wavelength)
BOOK = {
    "Na I": {"588.995095", "589.592424"},
    "He I": {"587.5621", "667.8151", "501.56783", "447.14802"},
    "Mg I": {"516.73216", "517.26843", "518.36042"},
    "Ca II": {"393.366", "396.847"},
    "Fe I": {"527.03560", "438.35447", "440.47501", "495.75965", "532.80383", "430.79020"},
}
# Fraunhofer letter, spectrum, observed wavelength in air (nm) as in the extract
FRAUNHOFER = [
    ("D1", "Na I", "589.592424"),
    ("D2", "Na I", "588.995095"),
    ("D3", "He I", "587.5621"),
    ("E2", "Fe I", "527.03560"),
    ("b1", "Mg I", "518.36042"),
    ("b2", "Mg I", "517.26843"),
    ("b4", "Mg I", "516.73216"),
    ("H", "Ca II", "396.847"),
    ("K", "Ca II", "393.366"),
]


def query(spectrum: str) -> str:
    q = {"spectra": spectrum, "low_w": "380", "upp_w": "700", "unit": "1", "de": "0", "format": "2",
         "line_out": "0", "remove_js": "on", "en_unit": "0", "output": "0", "page_size": "15", "show_obs_wl": "1",
         "show_calc_wl": "1", "unc_out": "1", "order_out": "0", "show_av": "2", "tsb_value": "0", "A_out": "0",
         "intens_out": "on", "allowed_out": "1", "forbid_out": "1", "conf_out": "on", "term_out": "on",
         "enrg_out": "on", "J_out": "on", "submit": "Retrieve Data"}
    return "https://physics.nist.gov/cgi-bin/ASD/lines1.pl?" + urllib.parse.urlencode(q)


def fetch(spectrum: str) -> list[dict]:
    path = os.path.join(RAW, spectrum.replace(" ", "-").lower() + "-380-700.csv")
    if not os.path.exists(path):
        req = urllib.request.Request(query(spectrum), headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    head = rows[0]
    assert head[0] == "obs_wl_air(nm)", (spectrum, head[:3])
    clean = [[x.strip().lstrip("=").strip('"') for x in r] for r in rows[1:] if r]
    return [dict(zip(head, r)) for r in clean]


def keep(spectrum: str, r: dict) -> bool:
    wl = r["obs_wl_air(nm)"]
    if not wl:
        return False
    if wl in BOOK.get(spectrum, set()):
        return True
    inten = "".join(ch for ch in r.get("intens", "") if ch.isdigit())
    return spectrum in FLOOR and bool(inten) and int(inten) >= FLOOR[spectrum]


def aki(r: dict) -> float:
    try:
        return float(r.get("Aki(s^-1)", "") or 0)
    except ValueError:
        return 0.0


def main():
    os.makedirs(RAW, exist_ok=True)
    out = []
    for sp in SPECTRA:
        got = {}
        for r in fetch(sp):
            if not keep(sp, r):
                continue
            wl = r["obs_wl_air(nm)"]
            if wl not in got or aki(r) > aki(got[wl]):
                got[wl] = r
        got = list(got.values())
        found = set(r["obs_wl_air(nm)"] for r in got)
        assert BOOK[sp] <= found, (sp, BOOK[sp] - found)
        for r in got:
            out.append((sp, r["obs_wl_air(nm)"], r.get("unc_obs_wl", ""), r["ritz_wl_air(nm)"], r["intens"],
                        r["conf_i"], r["term_i"], r["J_i"], r["conf_k"], r["term_k"], r["J_k"]))
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    path = os.path.join(HERE, "extract", "lines.csv")
    with open(path, "w", newline="") as f:
        f.write("# Lines of He I, Na I, Mg I, Ca II and Fe I from 380 to 700 nm, from the NIST Atomic Spectra"
                " Database, by data/A1/nist-lines/fetch.py; wavelengths in air in nm; the intensities are relative"
                " within one spectrum only\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["spectrum", "obs_wl_air_nm", "unc_nm", "ritz_wl_air_nm", "intensity", "conf_lower",
                    "term_lower", "J_lower", "conf_upper", "term_upper", "J_upper"])
        w.writerows(out)
    check(path, "extract/lines.csv")
    index = {(o[0], o[1]): o for o in out}
    path = os.path.join(HERE, "extract", "fraunhofer.csv")
    with open(path, "w", newline="") as f:
        f.write("# The Fraunhofer letters of single lines of one atom or ion, with the NIST ASD line of each,"
                " by data/A1/nist-lines/fetch.py; wavelengths in air in nm; D3 is a bright chromospheric line,"
                " not a dark line of the disk; the hydrogen letters C, F and h are in data/Q1/nist-h-lines\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["letter", "spectrum", "obs_wl_air_nm", "unc_nm"])
        for letter, sp, wl in FRAUNHOFER:
            o = index[(sp, wl)]
            w.writerow([letter, sp, o[1], o[2]])
    check(path, "extract/fraunhofer.csv")
    for sp in SPECTRA:
        print(sp, sum(1 for o in out if o[0] == sp), "lines")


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
