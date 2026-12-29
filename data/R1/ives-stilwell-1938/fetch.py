"""Fetch the source of the ives-stilwell-1938 data set, check it and write the extract.

H. E. Ives and G. R. Stilwell, "An Experimental Study of the Rate of a Moving Atomic Clock", Journal of the Optical
Society of America 28, 215-226 (1938), doi:10.1364/JOSA.28.000215. The paper is not open.

The values are typed from a secondary source that tables them: C. Wang, "Study on data analysis for Ives-Stilwell-type
experiments based on first principles", arXiv:2212.13107v16 (2026), Table I, "taken from Table I and Table III of"
the paper of 1938. Fetched 2026-12-29. Each row is one line of H-beta on one plate: atoms from the ions H2+ or H3+,
the speed beta, the first-order shift beta lambda_0 computed from the voltage, the first-order shift observed, the
shift of the mean computed as 0.5 beta^2 lambda_0, and the shift of the mean observed, all in angstrom, with
lambda_0 = 4861 angstrom.

Row 3 (plate 163) is printed as the table prints it, although its numbers do not agree: 0.5 (15.30)^2 / 4861 is
0.0241 angstrom, but the table gives 0.0238. Wang points this out below his Table I and puts it down to the rounding of
beta lambda_0 to two decimals in the paper of 1938. The book plots the row with beta lambda_0 = 15.30 and the
observed shift 0.0225, against the curve 0.5 beta^2 lambda_0, and does not use the printed 0.0238.

The script checks the SHA-256 of the PDF of arXiv, the title of the paper of 1938 at Crossref, that each beta is
beta lambda_0 / 4861, that each computed shift of the mean is 0.5 (beta lambda_0)^2 / 4861 within the rounding
except in row 3, and that the observed shifts of the mean lie between 0.91 and 1.04 times the computed ones. Then it
writes extract/ives-stilwell-1938.csv and SHA256SUMS. Use --offline to skip the downloads.

Run: python3 -I fetch.py  (standard library only). The PDF goes to a cache outside the repository,
$XDG_CACHE_HOME/physics3/ives-stilwell-1938.
"""
import hashlib
import json
import os
import sys
import urllib.request

PDF = ("wang-2212.13107v16.pdf", "https://arxiv.org/pdf/2212.13107v16",
       "0cdd68610526eef21de42c7ef25bf366e0184fcee8c19fbac911af968ee28115")
DOI = "10.1364/JOSA.28.000215"
TITLE = "An Experimental Study of the Rate of a Moving Atomic Clock"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "ives-stilwell-1938")
LAMBDA0 = 4861.0  # angstrom, as in the table

# case, plate, line, beta, beta lambda_0, first-order shift observed, 0.5 beta^2 lambda_0, shift of the mean observed
ROWS = [
    (1, 169, "H3", 0.002184736, 10.62, 10.35, 0.0116, 0.011),
    (2, 160, "H2", 0.002888295, 14.04, 14.02, 0.0203, 0.0185),
    (3, 163, "H2", 0.003147501, 15.30, 15.40, 0.0238, 0.0225),
    (4, 170, "H2", 0.003361448, 16.34, 16.49, 0.0275, 0.027),
    (5, 165, "H3", 0.002855380, 13.88, 14.07, 0.0198, 0.0205),
    (6, 172, "H2", 0.003805801, 18.50, 18.67, 0.0352, 0.0345),
    (7, 172, "H3", 0.003096071, 15.05, 15.14, 0.0233, 0.0215),
    (8, 177, "H2", 0.004433244, 21.55, 21.37, 0.0478, 0.047),
]


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def fetch():
    os.makedirs(RAW, exist_ok=True)
    name, url, sha = PDF
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        with open(path, "wb") as f:
            f.write(get(url))
    digest = hashlib.sha256(open(path, "rb").read()).hexdigest()
    print(name, "sha256", digest)
    if digest != sha:
        print("the file differs from the one the values were typed from: check Table I by eye")
    title = json.loads(get("https://api.crossref.org/works/" + DOI))["message"]["title"][0]
    print("Crossref:", title)
    assert title.strip().rstrip(".").lower() == TITLE.lower()


def check_numbers():
    for case, _, _, beta, bl, _, half, obs in ROWS:
        assert abs(bl / LAMBDA0 - beta) < 1e-9, case
        calc = 0.5 * bl ** 2 / LAMBDA0
        if case == 3:
            assert abs(calc - 0.0241) < 0.00005 and abs(calc - half) > 0.0002
        else:
            assert abs(calc - half) < 0.00006, case
        assert 0.91 < obs / calc < 1.04, case


def main():
    if "--offline" not in sys.argv:
        fetch()
    check_numbers()
    path = os.path.join(HERE, "extract", "ives-stilwell-1938.csv")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="\n") as f:
        f.write("case,plate,line,beta,beta_lambda0_A,shift_first_order_observed_A,half_beta2_lambda0_A,"
                "shift_of_mean_observed_A\n")
        for case, plate, line, beta, bl, fo, half, obs in ROWS:
            f.write(f"{case},{plate},{line},{beta:.9f},{bl:.2f},{fo:.2f},{half:.4f},{obs}\n")
    with open(path, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        f.write(f"{PDF[2]}  {PDF[0]}\n{digest}  extract/ives-stilwell-1938.csv\n")
    print("wrote", path, digest)


if __name__ == "__main__":
    main()
