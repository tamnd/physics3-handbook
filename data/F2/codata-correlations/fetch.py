"""Write the extract of CODATA 2022 correlation coefficients for pairs of constants, and check it.

Source: the CODATA 2022 recommended values of the fundamental physical constants, as NIST publishes them on its
pages "Correlation coefficient between two constants" (https://physics.nist.gov/cuu/Correlations/) and on the page of
each constant (https://physics.nist.gov/cgi-bin/cuu/Value?CODE). The adjustment is P. J. Mohr, D. B. Newell,
B. N. Taylor and E. Tiesinga, "CODATA recommended values of the fundamental physical constants: 2022", Reviews of
Modern Physics 97, 025002 (2025), doi:10.1103/RevModPhys.97.025002.

A least-squares adjustment gives the constants from the same input data, so their estimates share errors and are
correlated. Since the SI of 2019 fixed h, e, k and N_A, the masses of the electron, the proton and the other particles
in kilograms all come from the electron mass m_e = 2 h R_inf / (c alpha^2) times a ratio of masses that is measured
far better. Each mass in kilograms has a relative standard uncertainty of about 3 parts in 10^10, while their ratios
are known to parts in 10^11 or 10^12: the shared error cancels in a ratio.

The pages are HTML for a reader, not data files. The pages of a pair print the value, the standard uncertainty and
the concise form of each constant, and the correlation coefficient r to five decimals. The values below were typed
from the concise forms and the coefficients of the pages read on 2026-12-22, and PAGES keeps the SHA-256 sum of each
page as it was read. Each page carries a token of the web server that changes at every request, so a new download
has another sum; `--compare` downloads the pages again and compares the numbers on them with the table instead.

For each pair the extract gives the quantity y = x1^p1 x2^p2 that the pair forms, a ratio or a product, and its
relative standard uncertainty by the law of propagation with the covariance term,
    u_r(y)^2 = p1^2 u_r1^2 + p2^2 u_r2^2 + 2 p1 p2 r u_r1 u_r2,
beside the value of the same formula with r = 0 (as if the two were independent) and, where CODATA publishes y as a
constant of its own, the published relative uncertainty. The coefficients have five decimals and the uncertainties
two digits, so when r is close to +1 or -1 the formula subtracts nearly equal terms and loses most of its digits:
the column `u_r_y` is then only a rough value, and the published one is the better number.

Run: python fetch.py             writes extract/constants.csv, extract/pairs.csv and extract/conditions.json,
                                 then SHA256SUMS
     python fetch.py --check     checks the extract against SHA256SUMS and the table, and writes nothing
     python fetch.py --compare   downloads the NIST pages again and compares their numbers with the table
The script needs only the Python standard library.
"""
import csv
import hashlib
import html
import io
import json
import os
import re
import sys
import time
import urllib.request
from decimal import Decimal, getcontext

getcontext().prec = 40
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("constants.csv", "pairs.csv", "conditions.json")
READ_ON = "2026-12-22"
VALUE_URL = "https://physics.nist.gov/cgi-bin/cuu/Value?{code}"
PAIR_URL = "https://physics.nist.gov/cgi-bin/cuu/CCValue?{second}|ShowSecond=Browse&First={first}"

# (NIST code, name as the page prints it, concise form as printed, unit)
CONSTANTS = [
    ("me", "electron mass", "9.109 383 7139(28) x 10^-31", "kg"),
    ("mp", "proton mass", "1.672 621 925 95(52) x 10^-27", "kg"),
    ("mn", "neutron mass", "1.674 927 500 56(85) x 10^-27", "kg"),
    ("md", "deuteron mass", "3.343 583 7768(10) x 10^-27", "kg"),
    ("mmu", "muon mass", "1.883 531 627(42) x 10^-28", "kg"),
    ("u", "atomic mass constant", "1.660 539 068 92(52) x 10^-27", "kg"),
    ("alph", "fine-structure constant", "7.297 352 5643(11) x 10^-3", "1"),
    ("ae", "electron magnetic moment anomaly", "1.159 652 180 46(18) x 10^-3", "1"),
    ("ryd", "Rydberg constant", "10 973 731.568 157(12)", "m^-1"),
    ("rp", "proton rms charge radius", "8.4075(64) x 10^-16", "m"),
    ("bohrrada0", "Bohr radius", "5.291 772 105 44(82) x 10^-11", "m"),
    # constants that CODATA publishes as ratios of the pairs below
    ("mpsme", "proton-electron mass ratio", "1836.152 673 426(32)", "1"),
    ("are", "electron relative atomic mass", "5.485 799 090 441(97) x 10^-4", "1"),
    ("mpu", "proton mass in u", "1.007 276 466 5789(83)", "1"),
    ("mnsmp", "neutron-proton mass ratio", "1.001 378 419 46(40)", "1"),
    ("mmusme", "muon-electron mass ratio", "206.768 2827(46)", "1"),
    ("mdsmp", "deuteron-proton mass ratio", "1.999 007 501 2699(84)", "1"),
]

# (first, second, r as printed, p1, p2, the quantity y, the CODATA constant equal to y or "")
PAIRS = [
    ("me", "mp", "0.99845", -1, 1, "m_p/m_e", "mpsme"),
    ("me", "u", "0.99839", 1, -1, "m_e/m_u = A_r(e)", "are"),
    ("mp", "u", "0.99965", 1, -1, "m_p/m_u = A_r(p)", "mpu"),
    ("mp", "mn", "0.61281", -1, 1, "m_n/m_p", "mnsmp"),
    ("mp", "md", "0.99991", -1, 1, "m_d/m_p", "mdsmp"),
    ("me", "mmu", "0.00014", -1, 1, "m_mu/m_e", "mmusme"),
    ("alph", "me", "-0.99999", 2, 1, "alpha^2 m_e = 2 h R_inf / c", ""),
    ("alph", "bohrrada0", "0.99998", -1, 1, "a_0/alpha = 1/(4 pi R_inf)", ""),
    ("alph", "ae", "0.97556", -1, 1, "a_e/alpha", ""),
    ("ryd", "rp", "0.51503", -1, 1, "r_p/R_inf", ""),
]

# SHA-256 of each page as read on READ_ON (each page holds a per-request token of the server; see the docstring)
PAGES = {
    "Value?ae": "d279b3e6e9c05e80a1a8283198964014c3c3c8e8447a2d12776b3b487c99296c",
    "Value?alph": "f232b96766a2db0987601fa171cf45ee87185e57e9ed313538ffe4a6233cbd51",
    "Value?are": "75dcc64fb5c8c54d990a76e38b4e197611861b7feca7abfaeff56a590cd3e3ae",
    "Value?bohrrada0": "7c9cfb86c7cbebf1d78b9749701e6b91f24af34a2c1db4a5c7785958f86d0ad0",
    "Value?md": "7df714eb22415cc226c9ddfaf07566f9422b69e187d925282024d7caa4d10563",
    "Value?mdsmp": "bae9ebf197d6584a4275a840d55648b7b8a5487f88fb1b4440eb297d37ce2794",
    "Value?me": "3465ddc83e9ff7cba2b4cc90c153213537acf8422bf8005fbe5ed3b6d0b7b487",
    "Value?mmu": "43e91b40b32fa5ce0f23c015106165be0b5a493ea562cbd7b02b41089b44bfb9",
    "Value?mmusme": "8112cd5e8356709ce0e0169fe7ade7a53d92558b11523f946b77d086e1e43026",
    "Value?mn": "a3af5052e7a7d2cb97fb3d12bc186e6b13e7e7620892c6dae15f6e2c5629a5da",
    "Value?mnsmp": "6feb16c2f4e9d8bac4eb30ebf3384946e2dc0bc00cfa3730158f14ac8aa14d68",
    "Value?mp": "4ae672fc4fc4d53a3f206102f256b441b7ebbf68b315baa7d0905da2becbfd9c",
    "Value?mpsme": "dd6acfb17579a453a2a88840822404d8b571d3185030385e1e6ce0fad0b169ec",
    "Value?mpu": "7ded3f7b81b7e24b3cd15020ccb9fa834019a4268b56a559c53dfcce850d9eec",
    "Value?rp": "dd08921058035b9f2d834689584ef39973338d2dd9e83be22da3e48253e6cda5",
    "Value?ryd": "7cff33003a7ab5a05380b74571b1c8d8e33dea32ddb9fe2c52b1afd7cf7200e1",
    "Value?u": "a082dec00daa1a2eb93bd25b1ab515a02409015226bc4c8e271a45ad35bb3317",
    "CCValue me/mp": "68dfe5494843551b4de731c2f7e8a977b5c40e350d2d0e576b83b27b9eea2b1f",
    "CCValue me/u": "51a0922bda1b3d01e5dd7ebac586f2b18c9f630e3b9409a84252cab7fdfce939",
    "CCValue mp/u": "e3b51b689354ef8133563e4704926ed9f84a5b205c09765fc268df6f46b6c777",
    "CCValue mp/mn": "03af5de6a164379f57c68ec200326e8ebdd6daa964a4bba92edf73fab7635a45",
    "CCValue mp/md": "5593474dfc2beb19cec8a1679834227cd3fa09bdfd1a13c487ee933ac6c0553f",
    "CCValue me/mmu": "9e89c9d3b09cd8b30f5f3155cf44e1e4f6cb9381852d7435fecee58f304557c8",
    "CCValue alph/me": "bb2de1ccb541bc4b2c441b9370a283252483fbe9db0b558a4ddb8ce9e5be5c9b",
    "CCValue alph/bohrrada0": "c3a92cc53b2c94dad0c7d3f5af21caf5401af7ea6abcbb0ec6ac7f166230290a",
    "CCValue alph/ae": "22a2ab619ed7f33b1bd629bacbd5bdb9d1513dff47a8de48e5fad6f54c3ee86f",
    "CCValue ryd/rp": "d358ec6cc5df70473be8f986f0819e61e8b7b85bbc8ea3430a627d2607894470",
}


def parse_concise(text):
    """'1.672 621 925 95(52) x 10^-27' -> (value, standard uncertainty) as Decimals."""
    m = re.fullmatch(r"([0-9 .]+)\(([0-9]+)\)(?: x 10\^(-?[0-9]+))?", text)
    if not m:
        raise ValueError(text)
    digits = m.group(1).replace(" ", "")
    exp = int(m.group(3) or 0)
    decimals = len(digits.split(".")[1]) if "." in digits else 0
    value = Decimal(digits).scaleb(exp)
    u = Decimal(m.group(2)).scaleb(exp - decimals)
    return value, u


def const():
    out = {}
    for code, name, concise, unit in CONSTANTS:
        v, u = parse_concise(concise)
        out[code] = dict(name=name, concise=concise, unit=unit, value=v, u=u, u_r=u / v)
    return out


def sig(x, n=4):
    return f"{float(x):.{n - 1}e}"


def pairs():
    c = const()
    rows = []
    for a, b, r, p1, p2, y, pub in PAIRS:
        ra, rb, rr = c[a]["u_r"], c[b]["u_r"], Decimal(r)
        var = p1 * p1 * ra * ra + p2 * p2 * rb * rb + 2 * p1 * p2 * rr * ra * rb
        var0 = p1 * p1 * ra * ra + p2 * p2 * rb * rb
        rows.append(dict(first=a, second=b, r=r, p1=p1, p2=p2, y=y, u_r1=ra, u_r2=rb,
                         u_r_y=var.sqrt() if var > 0 else Decimal(0), u_r_y_independent=var0.sqrt(),
                         published=pub, u_r_published=c[pub]["u_r"] if pub else None))
    return rows


def constants_csv() -> str:
    f = io.StringIO()
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["code", "name", "concise_form", "value", "standard_uncertainty", "relative_standard_uncertainty",
                "unit"])
    for code, d in const().items():
        w.writerow([code, d["name"], d["concise"], f"{d['value']:E}", f"{d['u']:E}",
                    sig(d["u_r"], 3), d["unit"]])
    return f.getvalue()


def pairs_csv() -> str:
    f = io.StringIO()
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["first", "second", "r", "y", "p1", "p2", "u_r_first", "u_r_second", "u_r_y_with_r",
                "u_r_y_if_independent", "codata_constant_y", "u_r_y_published"])
    for p in pairs():
        w.writerow([p["first"], p["second"], p["r"], p["y"], p["p1"], p["p2"], sig(p["u_r1"], 3), sig(p["u_r2"], 3),
                    sig(p["u_r_y"], 2), sig(p["u_r_y_independent"], 3), p["published"],
                    sig(p["u_r_published"], 3) if p["published"] else ""])
    return f.getvalue()


def conditions() -> str:
    d = {
        "source": "CODATA 2022 recommended values, NIST pages 'Correlation coefficient between two constants'",
        "paper": "P. J. Mohr, D. B. Newell, B. N. Taylor, E. Tiesinga, Rev. Mod. Phys. 97, 025002 (2025), "
                 "doi:10.1103/RevModPhys.97.025002",
        "read_on": READ_ON,
        "urls": {"value": VALUE_URL, "pair": PAIR_URL},
        "page_sha256_as_read": PAGES,
        "r_decimals": 5,
        "formula": "u_r(y)^2 = p1^2 u_r1^2 + p2^2 u_r2^2 + 2 p1 p2 r u_r1 u_r2 for y = x1^p1 x2^p2",
        "notes": [
            "h, e, k and N_A are exact since 20 May 2019, so masses in kg share the error of m_e = 2 h R_inf/(c alpha^2).",
            "With r near +1 or -1 the formula subtracts nearly equal terms; five decimals of r and two digits of each "
            "uncertainty then fix u_r(y) only roughly, and the published constant is the better value.",
            "alpha^2 m_e = 2 h R_inf / c, and a_0/alpha = 1/(4 pi R_inf); h and c are exact, so both have the relative "
            "uncertainty of R_inf, 1.1e-12.",
        ],
    }
    return json.dumps(d, indent=1, ensure_ascii=False) + "\n"


def contents():
    return {"constants.csv": constants_csv(), "pairs.csv": pairs_csv(), "conditions.json": conditions()}


def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def checks():
    c = const()
    for code, d in c.items():
        assert d["u"] > 0 and d["value"] > 0, code
    for a, b, r, *_ in PAIRS:
        assert a in c and b in c and -1 <= Decimal(r) <= 1, (a, b)
    for p in pairs():
        if p["published"] and abs(Decimal(p["r"])) > Decimal("0.9"):
            # a strong positive correlation makes a ratio far better known than either constant
            assert p["u_r_published"] < min(p["u_r1"], p["u_r2"]) / 5, p["y"]
    # m_p/m_e from the pair reproduces the published uncertainty within the rounding of r and of the two digits
    pe = pairs()[0]
    assert abs(pe["u_r_y"] / pe["u_r_published"] - 1) < Decimal("0.1"), pe["u_r_y"]
    # the published ratios agree with the quotients of the masses within their uncertainties
    for a, b, pub in (("me", "mp", "mpsme"), ("mp", "mn", "mnsmp"), ("mp", "md", "mdsmp"), ("me", "mmu", "mmusme")):
        q = c[b]["value"] / c[a]["value"]
        assert abs(q / c[pub]["value"] - 1) < 3 * (c[a]["u_r"] + c[b]["u_r"]), pub


def write():
    checks()
    os.makedirs(OUT, exist_ok=True)
    for name, text in contents().items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf-8", newline="\n") as f:
        for name in FILES:
            f.write(f"{sha(os.path.join(OUT, name))}  extract/{name}\n")
    print(pairs_csv(), end="")


def check():
    checks()
    want = {}
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        for line in f:
            s, name = line.split()
            want[name] = s
    text = contents()
    for name in FILES:
        path = os.path.join(OUT, name)
        assert sha(path) == want[f"extract/{name}"], f"{name}: SHA256SUMS differs"
        with open(path, encoding="utf-8") as f:
            assert f.read() == text[name], f"{name}: differs from the table in fetch.py"
    print("ok: the extract matches SHA256SUMS and the table")


def page_text(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read().decode("utf-8", "replace")
    time.sleep(2)
    red = re.findall(r'COLOR="Red">([-0-9.]+)</FONT>', raw)
    text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw)))
    return text, red


def compare():
    bad = 0
    for code, name, concise, unit in CONSTANTS:
        text, _ = page_text(VALUE_URL.format(code=code))
        printed = concise.replace("^", " ")
        ok = printed in text
        bad += not ok
        print(("ok  " if ok else "DIFF"), code, concise)
    for a, b, r, *_ in PAIRS:
        _, red = page_text(PAIR_URL.format(first=a, second=b))
        ok = red == [r]
        bad += not ok
        print(("ok  " if ok else "DIFF"), a, b, r, red)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    elif "--compare" in sys.argv:
        compare()
    else:
        write()
