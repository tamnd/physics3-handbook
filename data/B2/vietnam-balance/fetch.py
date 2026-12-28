"""Fetch the energy balance of Viet Nam for 2023 from the United Nations Statistics Division (UNSD), 2023 Energy
Balances (B2 Chapter 1, Energy in numbers, Section 4).

Source: United Nations, Department of Economic and Social Affairs, Statistics Division, 2023 Energy Balances,
ST/ESA/STAT/SER.W/44, New York, 2025 (copyright 2025, issued in January 2026), the part of countries U to Z,
https://unstats.un.org/unsd/energystats/pubs/balance/2023/buz.pdf, printed page 349. The UNSD counts energy by physical
energy content: fuels by their heat of combustion, and the electricity of water, wind and sun by the energy of the
electricity. The table is in terajoules (TJ). A star in the book marks an estimate of the UNSD; the extract keeps the
number and names the column in `estimates`.

The book prints the table as a PDF. The script downloads it into the cache and checks its SHA-256, so that the numbers
below stay the numbers of that file. The numbers are typed from page 349. When `pdftotext` of poppler is on the PATH,
the script reads the page again and checks every typed number against it. In every case it checks the sums of the
balance: each row against its total, supply against production and trade, final consumption against supply and
transformation, and the sectors against final energy consumption, all within 2 TJ, the rounding of the book.

Fetched on 2026-12-28. The extract keeps balance-2023.csv: one row for each line of the balance that has a number in
2023, with the eleven columns of the book (TJ) and the columns that hold estimates.

Run: python3 -I fetch.py  (standard library; pdftotext optional). The cache is $XDG_CACHE_HOME/physics3/vietnam-balance.
"""
import hashlib
import os
import re
import shutil
import subprocess
import urllib.request

URL = "https://unstats.un.org/unsd/energystats/pubs/balance/2023/buz.pdf"
SHA = "575f5325eb5b5670604bd03767e0927673d82a453d5e6aa5cec6892c036da52f"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "vietnam-balance")
COLS = ("coal", "coal_products", "crude_oil", "oil_products", "gas", "biofuels_waste", "nuclear", "electricity",
        "heat", "total", "renewables")
N = None
# flow: values of the eleven columns in TJ (N for ".." in the book); a star in the book is "*" before the number.
TABLE = (
    ("Primary production", "1108035 N 376924 N 271221 *396636 N 430135 11 2582962 826782"),
    ("Imports", "1198255 20642 477409 570667 N 118 N 15199 N 2282290 118"),
    ("Exports", "-18921 N -117978 -66245 N -7077 N -2660 N -212881 -7077"),
    ("International marine bunkers", "N N N -10746 N N N N N -10746 N"),
    ("International aviation bunkers", "N N N -64562 N N N N N -64562 N"),
    ("Stock changes", "*-187568 N N -39 N N N N N *-187607 N"),
    ("Total energy supply", "2099800 20642 736356 429075 271221 *389676 N 442674 11 4389456 819822"),
    ("Statistical difference", "0 0 59117 54273 -4786 *59 N 0 0 108662 430194"),
    ("Transformation", "-1430323 138603 -677239 604372 -190374 -102920 N 556621 N -1101260 -102920"),
    ("Electricity plants", "-1430323 N N -26527 -190374 -49027 N 556621 N -1139630 -49027"),
    ("Coke ovens", "N 138603 N N N N N N N 138603 N"),
    ("NGL plants & gas blending", "N N -9182 10170 N N N N N 988 N"),
    ("Oil refineries", "N N -668057 620729 N N N N N -47328 N"),
    ("Other transformation", "N N N N N -53893 N N N -53893 -53893"),
    ("Energy industries own use", "N N N N N N N -27083 N -27083 N"),
    ("Losses", "N N N N N N N -64940 N -64940 N"),
    ("Final consumption", "*669477 159245 N 979175 85633 *286697 N 907272 11 *3087510 *286708"),
    ("Final energy consumption", "*669477 159245 N 909986 43167 *286697 N 907272 11 *2975856 *286708"),
    ("Manufacturing, const., mining", "*661412 159245 N 70588 42999 *215118 N 450817 N *1600179 *215118"),
    ("Transport", "N N N 640564 167 831 N N N 641562 831"),
    ("Road", "N N N 549796 N 831 N N N 550627 831"),
    ("Rail", "N N N 1419 N N N N N 1419 N"),
    ("Domestic aviation", "N N N 51597 N N N N N 51597 N"),
    ("Domestic navigation", "N N N 37752 N N N N N 37752 N"),
    ("Transport, n.e.s", "N N N N 167 N N N N 167 N"),
    ("Other", "8065 N N 198835 N 70749 N 456455 11 734114 70760"),
    ("Agriculture, forestry, fishing", "1055 N N 106452 N 20013 N 32890 N 160410 20013"),
    ("Commerce, public services", "94 N N 10230 N 3806 N 91184 N 105313 3806"),
    ("Households", "6917 N N 82153 N 46930 N 308441 11 444451 46941"),
    ("Other consumers", "N N N N N N N *23940 N *23940 N"),
    ("Non-energy use", "N N N 69188 42467 N N N N 111655 N"),
)


def parse(cells: str) -> tuple[list, list]:
    vals, stars = [], []
    for col, cell in zip(COLS, cells.replace("..", "N").split(), strict=True):
        if cell.startswith("*"):
            stars.append(col)
            cell = cell[1:]
        vals.append(None if cell == "N" else int(cell))
    return vals, stars


def near(a: int, b: int, what: str):
    assert abs(a - b) <= 2, (what, a, b)


def check_sums(rows: dict):
    z = {k: [0 if v is None else v for v in vals] for k, (vals, _) in rows.items()}
    for k, v in z.items():
        near(sum(v[:9]), v[9], f"row {k}")
    for i, col in enumerate(COLS[:10]):
        def g(k):
            return z[k][i]
        near(sum(g(k) for k in ("Primary production", "Imports", "Exports", "International marine bunkers",
                                "International aviation bunkers", "Stock changes")), g("Total energy supply"), col)
        near(g("Total energy supply") - g("Statistical difference") + g("Transformation")
             + g("Energy industries own use") + g("Losses"), g("Final consumption"), col)
        near(sum(g(k) for k in ("Electricity plants", "Coke ovens", "NGL plants & gas blending", "Oil refineries",
                                "Other transformation")), g("Transformation"), col)
        near(g("Final energy consumption") + g("Non-energy use"), g("Final consumption"), col)
        near(sum(g(k) for k in ("Manufacturing, const., mining", "Transport", "Other")),
             g("Final energy consumption"), col)
        near(sum(g(k) for k in ("Road", "Rail", "Domestic aviation", "Domestic navigation", "Transport, n.e.s")),
             g("Transport"), col)
        near(sum(g(k) for k in ("Agriculture, forestry, fishing", "Commerce, public services", "Households",
                                "Other consumers")), g("Other"), col)


def check_text(pdf: str, rows: dict) -> str:
    if shutil.which("pdftotext") is None:
        return "pdftotext not found: the typed numbers were not read again from the PDF"
    text = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True, check=True).stdout
    page = text[text.index("Viet Nam\n"):]
    page = page[page.index(" 2023\n"):page.index("Wallis and Futuna")]
    seen = {}
    for line in page.splitlines():
        m = re.match(r"^\s*(\S.*?)\s{2,}(\S.*)$", line)
        if m and m.group(1) in rows and len(m.group(2).split()) == len(COLS):
            seen[m.group(1)] = parse(m.group(2))
    for k, v in rows.items():
        assert seen.get(k) == v, (k, seen.get(k), v)
    return f"all {len(rows)} typed rows agree with the text of the PDF"


def main():
    os.makedirs(RAW, exist_ok=True)
    pdf = os.path.join(RAW, "buz.pdf")
    if not os.path.exists(pdf):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=600) as r, open(pdf, "wb") as f:
            f.write(r.read())
    got = hashlib.sha256(open(pdf, "rb").read()).hexdigest()
    assert got == SHA, f"the PDF changed: {got}"
    rows = {k: parse(cells) for k, cells in TABLE}
    check_sums(rows)
    print(check_text(pdf, rows))
    path = os.path.join(HERE, "extract", "balance-2023.csv")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write("# Energy balance of Viet Nam in 2023, UNSD 2023 Energy Balances, page 349, physical energy content;"
                " by data/B2/vietnam-balance/fetch.py; values in TJ, a blank for '..' in the book\n")
        f.write("flow," + ",".join(COLS) + ",estimates\n")
        for k, (vals, stars) in rows.items():
            cells = ["" if v is None else str(v) for v in vals]
            f.write(f'"{k}",' + ",".join(cells) + "," + ";".join(stars) + "\n")
    digest = hashlib.sha256(open(path, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else "the extract changed; check the sources")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/balance-2023.csv\n")
    print(f"{len(rows)} rows of the balance")


if __name__ == "__main__":
    main()
