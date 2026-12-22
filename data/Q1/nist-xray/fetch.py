"""Fetch the energies of five X-ray transitions of all elements from the NIST X-ray Transition Energies Database.

Source: R. D. Deslattes, E. G. Kessler Jr., P. Indelicato, L. de Billy, E. Lindroth, J. Anton, J. S. Coursey,
D. J. Schwab, C. Chang, R. Sukumar, K. Olsen and R. A. Dragoset, X-ray Transition Energies (version 1.2), National
Institute of Standards and Technology, Gaithersburg, MD, https://physics.nist.gov/XrayTrans, and Reviews of Modern
Physics 75, 35-99 (2003). Fetched on 2026-12-22.

The database gives, for each element from neon to fermium, a theoretical energy (eV) with its uncertainty and, where
one exists, a direct experimental energy (eV) with its uncertainty. The extract keeps the elements from neon (Z =
10) to uranium (Z = 92) and five transitions: KL2 (K-alpha 2), KL3 (K-alpha 1), KM3 (K-beta 1), L3M5 (L-alpha 1) and
the K edge (the energy that removes a K electron). The columns are the atomic number, the symbol, the mass number A
(given only for uranium, where the database lists two isotopes), the transition, its Siegbahn name, the theoretical
energy and its uncertainty, the direct experimental energy and its uncertainty (empty if there is none), and the
flag that the database prints after the experimental value: "*" for a value interpolated from nearby elements, "#"
for a large deviation between experiment and theory. The values come from the tab-delimited download of the
database; the flags, which the download leaves out, come from its page of results.

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/nist-xray.
"""
import csv
import hashlib
import html
import os
import re
import urllib.request

TRANS = {"KL2": "K-alpha 2", "KL3": "K-alpha 1", "KM3": "K-beta 1", "L3M5": "L-alpha 1", "Kedge": "K edge"}
SYMBOLS = ("H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr "
           "Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W "
           "Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm").split()
Z = {s: k + 1 for k, s in enumerate(SYMBOLS)}
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "nist-xray")
OUT = os.path.join(HERE, "extract", "xray-energies.csv")


def get(trans: str, kind: str) -> str:
    """The page of results (kind "html") or the tab-delimited download (kind "tab") of one transition."""
    path = os.path.join(RAW, f"{trans}.{kind}")
    if not os.path.exists(path):
        url = ("https://physics.nist.gov/cgi-bin/XrayTrans/search.pl?" + ("download=tab&" if kind == "tab" else "")
               + f"element=All&trans={trans}&lower=&upper=&units=eV")
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    return open(path, encoding="latin-1").read()


def flags(page: str) -> dict:
    """The flag ("*", "#" or "") of each element on a page of results."""
    text = re.sub(r"<[^>]+>", " ", re.sub(r"</t[dh]>", "|", page[page.index("<tbody"):]))
    cells = [html.unescape(c).replace("\xa0", " ").strip() for c in text.split("|")]
    out, el = {}, None
    for c in cells:
        if c in Z:
            el = c
            out[el] = ""
        elif el and c[-1:] in ("*", "#"):
            out[el] = c[-1]
    return out


def main():
    os.makedirs(RAW, exist_ok=True)
    out = []
    for trans, name in TRANS.items():
        flag = flags(get(trans, "html"))
        lines = get(trans, "tab").splitlines()
        head = lines.index(next(ln for ln in lines if ln.startswith("Ele.")))
        cols = lines[head].split("\t")
        assert cols[:7] == ["Ele.", "A", "Trans.", "Theory (eV)", "Unc. (eV)", "Direct (eV)", "Unc. (eV)"], cols
        for ln in lines[head + 1:]:
            r = ln.split("\t")
            if len(r) < 7 or r[0] not in Z or Z[r[0]] > 92:
                continue
            out.append((Z[r[0]], r[0], r[1], trans, name, r[3], r[4], r[5], r[6], flag[r[0]] if r[5] else ""))
        n = [o for o in out if o[3] == trans]
        assert len({o[0] for o in n}) == len(n) - (1 if any(o[1] == "U" and o[2] for o in n) else 0), trans
    out.sort(key=lambda o: (o[0], list(TRANS).index(o[3]), o[2]))
    get_ = {(o[1], o[3]): o for o in out}
    assert get_[("Cu", "KL3")][7:9] == ("8047.8227", "0.0026"), get_[("Cu", "KL3")]
    assert get_[("Mo", "KL3")][7] == "17479.372" and get_[("Fe", "KL3")][7] == "6404.0062"
    assert get_[("Tc", "KL3")][9] == "*" and get_[("Cu", "Kedge")][7] == "8980.476"
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        f.write("# X-ray transition energies (eV) of the NIST X-ray Transition Energies Database, theory and direct "
                "experiment, by data/Q1/nist-xray/fetch.py\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["Z", "element", "A", "transition", "siegbahn", "theory_eV", "theory_unc_eV", "exp_eV", "exp_unc_eV",
                    "flag"])
        w.writerows(out)
    check(OUT, "extract/xray-energies.csv")
    for trans in TRANS:
        n = [o for o in out if o[3] == trans]
        print(f"{trans}: {len(n)} rows, {sum(1 for o in n if o[7] and not o[9])} with a measured energy, "
              f"{sum(1 for o in n if o[9] == '*')} interpolated, {sum(1 for o in n if o[9] == '#')} flagged #")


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
