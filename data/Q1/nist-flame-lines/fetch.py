"""Fetch the flame lines of Li, Na, K, Ca and Sr, the red lines of neon and the levels of sodium from the NIST ASD.

Source: A. Kramida, Yu. Ralchenko, J. Reader and the NIST ASD Team, NIST Atomic Spectra Database, National Institute
of Standards and Technology, Gaithersburg, MD, https://physics.nist.gov/asd. Fetched on 2026-12-24: the lines of Li I,
K I, Ca I and Sr I from 380 nm to 800 nm, of Na I from 280 nm to 800 nm and of Ne I from 570 nm to 720 nm, wavelengths
in air, as CSV; the energy levels of Na I (cm-1 above the ground level 3s); the ionization energies (eV) from Li to Sr.

The extract keeps four files. flame-lines.csv keeps the lines that the book names: the resonance lines of the five
metals, the 3s-4p and 3s-5p pairs of sodium and the violet pair of potassium, each with its observed wavelength in
air (nm), its uncertainty (empty where the database gives none, as for Li I), the Ritz wavelength, the relative
intensity of the database (a rough guide, not a calibrated value), the lower and upper level energies (cm-1) and the
two levels as configuration, term and J. ne-lines.csv keeps the lines of Ne I from 580 nm to 700 nm with an
intensity of 10000 or more, the lines of a neon glow lamp that a phone spectrometer sees. na-levels.csv keeps the s,
p and d levels of Na I up to n = 7 and the first ionization limit (the limit for 2p6 of Na II).
ionization-energies.csv keeps the ionization energy of the five neutral atoms and its uncertainty.

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/nist-flame-lines.
"""
import csv
import hashlib
import os
import urllib.parse
import urllib.request

LINES = {"de": "0", "format": "2", "line_out": "0", "remove_js": "on", "en_unit": "0", "output": "0", "unit": "1",
         "page_size": "15", "show_obs_wl": "1", "show_calc_wl": "1", "unc_out": "1", "order_out": "0", "show_av": "2",
         "tsb_value": "0", "A_out": "0", "intens_out": "on", "allowed_out": "1", "forbid_out": "1", "conf_out": "on",
         "term_out": "on", "enrg_out": "on", "J_out": "on", "submit": "Retrieve Data"}
LEVELS = {"de": "0", "spectrum": "Na I", "submit": "Retrieve Data", "units": "0", "format": "2", "output": "0",
          "page_size": "15", "multiplet_ordered": "0", "conf_out": "on", "term_out": "on", "level_out": "on",
          "unc_out": "1", "j_out": "on", "temp": ""}
IONS = {"spectra": "Li-Sr", "units": "1", "format": "2", "order": "0", "at_num_out": "on", "sp_name_out": "on",
        "ion_charge_out": "on", "el_name_out": "on", "seq_out": "on", "shells_out": "on", "level_out": "on",
        "ion_conf_out": "on", "e_out": "0", "unc_out": "on", "biblio": "on", "submit": "Retrieve Data"}
SPECTRA = {"Li I": ("380", "800"), "Na I": ("280", "800"), "K I": ("380", "800"), "Ca I": ("380", "800"),
           "Sr I": ("380", "800"), "Ne I": ("570", "720")}
# The lines that the book names, as the database gives them (nm, in air)
BOOK = {"Li I": {"670.776", "670.791"},
        "Na I": {"588.995095", "589.592424", "330.2369", "330.2979", "285.2811", "285.3013"},
        "K I": {"766.489913", "769.896456", "404.4136", "404.7208"},
        "Ca I": {"422.673"}, "Sr I": {"460.7331"}}
NE_BOOK = {"585.24878", "640.2248", "650.65277", "659.89528"}
NE_MIN = 10000
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "nist-flame-lines")
OUT = os.path.join(HERE, "extract")
LINE_COLS = ["obs_wl_air(nm)", "unc_obs_wl", "ritz_wl_air(nm)", "intens", "Ei(cm-1)", "Ek(cm-1)", "conf_i", "term_i",
             "J_i", "conf_k", "term_k", "J_k"]
LINE_HEAD = ["obs_wl_air_nm", "unc_nm", "ritz_wl_air_nm", "intensity", "E_lower_cm-1", "E_upper_cm-1", "conf_lower",
             "term_lower", "J_lower", "conf_upper", "term_upper", "J_upper"]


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


def lines(spectrum: str) -> list[dict]:
    lo, hi = SPECTRA[spectrum]
    query = dict(LINES, spectra=spectrum, low_w=lo, upp_w=hi)
    name = spectrum.lower().replace(" ", "-") + f"-{lo}-{hi}.csv"
    rows = fetch(name, "lines1.pl", query)
    assert rows[0][0] == "obs_wl_air(nm)", rows[0]
    return [dict(zip(rows[0], r)) for r in rows[1:]]


def intensity(r: dict) -> int:
    digits = "".join(ch for ch in r["intens"] if ch.isdigit())
    return int(digits) if digits else 0


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    flame = []
    for spectrum, book in BOOK.items():
        keep = [r for r in lines(spectrum) if r["obs_wl_air(nm)"] in book]
        assert {r["obs_wl_air(nm)"] for r in keep} == book, (spectrum, keep)
        flame += [[spectrum] + [r.get(c, "") for c in LINE_COLS] for r in keep]
    ne = [[r.get(c, "") for c in LINE_COLS] for r in lines("Ne I")
          if r["obs_wl_air(nm)"] and 580 <= float(r["obs_wl_air(nm)"]) <= 700 and intensity(r) >= NE_MIN]
    assert NE_BOOK <= {r[0] for r in ne}, ne
    rows = fetch("na-i-levels.csv", "energy1.pl", LEVELS)
    assert rows[0][:7] == ["Configuration", "Term", "J", "Prefix", "Level (cm-1)", "Suffix",
                           "Uncertainty (cm-1)"], rows[0]
    lev = []
    for conf, term, j, pre, level, _, unc, *_ in rows[1:]:
        shell = conf.removeprefix("2p6.")
        if term == "Limit":
            if not any(r[0] == "limit" for r in lev):
                lev.append(("limit", "", "", level, unc))
        elif shell[:-1].isdigit() and shell[-1] in "spd" and int(shell[:-1]) <= 7 and pre != "[":
            lev.append((int(shell[:-1]), shell[-1], j, level, unc))
    by = {(r[0], r[1], r[2]): r[3] for r in lev}
    assert by[(3, "p", "3/2")] == "16973.36619" and by[(4, "s", "1/2")] == "25739.999", by
    rows = fetch("li-sr-ionization.csv", "ie.pl", IONS)
    head = rows[0]
    i, k, u = head.index("Sp. Name"), head.index("Ionization Energy (eV)"), head.index("Uncertainty (b) (eV)")
    ion = [(int(r[0]), r[i], r[k], r[u]) for r in rows[1:] if len(r) > u and r[i] in BOOK]
    assert len(ion) == 5 and dict((r[1], r[2]) for r in ion)["Na I"] == "5.13907696", ion
    files = {"flame-lines.csv": ("# Lines of Li I, Na I, K I, Ca I and Sr I that the book names, from the NIST Atomic"
                                 " Spectra Database, by data/Q1/nist-flame-lines/fetch.py; wavelengths in air in nm,"
                                 " level energies in cm-1\n", ["spectrum"] + LINE_HEAD, flame),
             "ne-lines.csv": ("# Ne I lines, 580 to 700 nm, intensity 10000 or more, from the NIST Atomic Spectra"
                              " Database, by data/Q1/nist-flame-lines/fetch.py; wavelengths in air in nm\n",
                              LINE_HEAD, ne),
             "na-levels.csv": ("# Na I levels ns, np and nd up to n = 7, and the ionization limit, from the NIST Atomic"
                               " Spectra Database, by data/Q1/nist-flame-lines/fetch.py; cm-1 above 3s\n",
                               ["n", "l", "j", "level_cm-1", "unc_cm-1"], lev),
             "ionization-energies.csv": ("# Ionization energies of Li I, Na I, K I, Ca I and Sr I from the NIST Atomic"
                                         " Spectra Database, by data/Q1/nist-flame-lines/fetch.py; eV\n",
                                         ["Z", "spectrum", "ionization_energy_eV", "unc_eV"], ion)}
    for name, (comment, header, out) in files.items():
        path = os.path.join(OUT, name)
        with open(path, "w", newline="") as f:
            f.write(comment)
            w = csv.writer(f, lineterminator="\n")
            w.writerow(header)
            w.writerows(out)
        check(path, "extract/" + name)
    print(f"{len(flame)} flame lines, {len(ne)} neon lines, {len(lev) - 1} sodium levels, {len(ion)} atoms")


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
