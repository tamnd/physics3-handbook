"""Write the measured values of the Hubble constant from 1927 to 2023, for A1 Chapter 11 (extract/h0.csv).

Each value is typed into this file (VALUES below) from its paper, and the script checks it against the paper:

- For a paper on arXiv, the script downloads the abstract page and checks that the sentence quoted in VALUES is
  there, word for word (after the HTML tags are removed and the spaces are joined).
- For a paper read in a scan (the papers before 1980, and Lemaitre's paper in its English translation of 2013),
  the script downloads the scan and checks its SHA-256. The quoted words are on the page named in `where`.

Sources, fetched on 2026-12-23: the abstract pages of arxiv.org; the scans of the NASA Astrophysics Data System
(articles.adsabs.harvard.edu); the PubMed Central scan of Hubble (1929); the copy of the English translation of
Lemaitre (1927), General Relativity and Gravitation 45, 1635-1646 (2013), on the course page
https://physics.umd.edu/grt/taj/675e/.

Run: python fetch.py  (standard library only; the cache is $XDG_CACHE_HOME/physics3/h0-2022)
"""
import csv
import hashlib
import html
import math
import os
import re
import socket
import sys
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "h0-2022")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
ADS = "https://articles.adsabs.harvard.edu/pdf/"

# year, H0 (km/s/Mpc), uncertainty (km/s/Mpc, "" if the paper gives none), kind (ladder: distances of galaxies;
# cmb: the cosmic microwave background and the standard model of cosmology), key in refs/, source, SHA-256 of a
# scan ("" for an arXiv page), where, quote.
VALUES = [
    (1927, "625", "", "ladder", "lemaitre1927", "https://physics.umd.edu/grt/taj/675e/Lemaitre1927.pdf",
     "91de2a1b60292c84672ea2b0589220ae3c354473ec2d064636c60de1bac7d8fa", "GRG 45, p. 1643",
     "a radial velocity of 600 Km/sec, i.e. 625 Km/sec at 10^6 parsecs"),
    (1929, "500", "", "ladder", "hubble1929",
     "https://cdn.ncbi.nlm.nih.gov/pmc/blobs/45f4/522427/2d4dc5689773/pnas01016-0008.png",
     "8f15b0e04a4697b11daf901cf774a7b01459ea6afc9e3c8e01c3027f57e03d3b", "PNAS 15, pp. 170-171",
     "Meanwhile round numbers, intermediate between the two solutions ... K = +500 km./sec. per million parsecs"),
    (1931, "560", "", "ladder", "hubble1931", ADS + "1931ApJ....74...43H",
     "e6fd31326198f059e3338c914abd99b237a5044fde0aa6ba74c397245a3c2e18", "ApJ 74, p. 43 and p. 76",
     "Vel. = Dist. (parsecs)/1790; may be rounded off to 560 km/sec. per million parsecs; "
     "uncertainty of the order of 10 per cent"),
    (1958, "75", "", "ladder", "sandage1958", ADS + "1958ApJ...127..513S",
     "eba94698395120bad4029fb0140ccd1f567d8a913fd7c9e5ac7354bea4c3e259", "ApJ 127, p. 513",
     "This gives H = 75 km/sec 10^6 pc ... with a possible uncertainty of a factor of 2"),
    (1976, "50.3", "4.3", "ladder", "sandage1976", ADS + "1976ApJ...210....7S",
     "3337d1003e3e8fa9266fa21cd2a20d724dc6f0eceff0614e0540e8e4668cdcad", "ApJ 210, p. 7",
     "The resulting global value of the Hubble constant is H0 = 50.3 +- 4.3 sigma km s-1 Mpc-1"),
    (1979, "100", "10", "ladder", "devaucouleurs1979", ADS + "1979ApJ...233..433D",
     "ebffd3cb35f6d772fd6a7fb9e3068f0198ed940b649cfa9cd039aa552a4cf431", "ApJ 233, p. 433",
     "<H0> = 100 +- 10 km s-1 Mpc-1"),
    (2001, "72", "8", "ladder", "freedman2001", "https://arxiv.org/abs/astro-ph/0012376", "", "abstract",
     "consistency with H0 = 72 +/- 8"),
    (2011, "73.8", "2.4", "ladder", "riess2011", "https://arxiv.org/abs/1103.2976", "", "abstract",
     "H0 = 73.8 \\pm 2.4 km s- 1 Mpc-1 including systematics"),
    (2013, "67.3", "1.2", "cmb", "planck2014xvi", "https://arxiv.org/abs/1303.5076", "", "abstract",
     "H0=67.3+/-1.2 km/s/Mpc"),
    (2016, "73.24", "1.74", "ladder", "riess2016", "https://arxiv.org/abs/1604.01424", "", "abstract",
     "Our best estimate of 73.24+/-1.74 km/sec/Mpc"),
    (2018, "67.4", "0.5", "cmb", "planck2020", "https://arxiv.org/abs/1807.06209", "", "abstract",
     "Hubble constant $H_0 = (67.4\\pm 0.5)$km/s/Mpc"),
    (2019, "69.8", "1.9", "ladder", "freedman2019", "https://arxiv.org/abs/1907.05922", "", "abstract",
     "Ho = 69.8 +/- 0.8 (+/-1.1\\% stat) +/- 1.7 (+/-2.4\\% sys) km/sec/Mpc"),
    (2022, "73.04", "1.04", "ladder", "riess2022", "https://arxiv.org/abs/2112.04510", "", "abstract",
     "H0=73.04+-1.04 km/s/Mpc"),
    (2023, "74.6", "0.8", "ladder", "tully2023", "https://arxiv.org/abs/2209.11238", "", "abstract",
     "$H_0=74.6$ km s$^{-1}$ Mpc$^{-1}$ with the small statistical error of $\\pm 0.8$ km s$^{-1}$ Mpc$^{-1}$ "
     "but a large potential systematic error of ~3 km s$^{-1}$ Mpc$^{-1}$"),
]
NOTES = {
    1927: "Lemaitre's value from 42 nebulae; a footnote gives 575 for unweighted values",
    1929: "Hubble's own fits give 465 +- 50 (24 nebulae) and 513 +- 60 (9 groups); 500 is his round value",
    1931: "10^6/1790 = 559; the paper rounds it to 560 and puts the uncertainty near 10 per cent",
    1958: "uncertain by a factor of 2",
    2019: "0.8 (statistical) and 1.7 (systematic) added in quadrature",
    2023: "statistical error only; the paper adds a possible systematic error of about 3",
}

# Where IPv6 does not work, urllib waits for its time-out before it tries IPv4. So try IPv4 first.
_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: sorted(_getaddrinfo(*a, **k), key=lambda x: x[0] != socket.AF_INET)


def download(url: str) -> bytes:
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                return r.read()
        except (urllib.error.HTTPError, OSError):
            if attempt == 4:
                raise
        time.sleep(5 * (attempt + 1))
    raise OSError(url)


def cached(url: str) -> bytes:
    path = os.path.join(RAW, hashlib.sha256(url.encode()).hexdigest()[:16])
    if not os.path.exists(path):
        with open(path, "wb") as f:
            f.write(download(url))
    return open(path, "rb").read()


def abstract(page: bytes) -> str:
    m = re.search(rb'<blockquote class="abstract[^>]*>(.*?)</blockquote>', page, re.S)
    if not m:
        sys.exit("no abstract in the arXiv page")
    text = re.sub(r"<[^>]*>", "", m.group(1).decode("utf-8"))
    return re.sub(r"\s+", " ", html.unescape(text))


def main() -> None:
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)
    # The combined uncertainty of Freedman et al. (2019).
    if f"{math.hypot(0.8, 1.7):.1f}" != "1.9":
        sys.exit("Freedman 2019: the combined uncertainty is not 1.9")
    rows = []
    for year, h0, err, kind, key, url, sha, where, quote in VALUES:
        data = cached(url)
        if sha:
            got = hashlib.sha256(data).hexdigest()
            if got != sha:
                sys.exit(f"{url} has SHA-256 {got}, expected {sha}")
            check = "scan SHA-256"
        else:
            if quote not in abstract(data):
                sys.exit(f"{url}: the abstract does not contain {quote!r}")
            check = "quote in abstract"
        rows.append([year, h0, err, kind, key, url, where, quote, NOTES.get(year, ""), check])
        print(f"{year} {key}: {h0} +- {err or '?'} ({check})")
    name = "h0.csv"
    with open(os.path.join(EXTRACT, name), "w", newline="") as fh:
        fh.write("# The Hubble constant measured from 1927 to 2023, in km/s/Mpc, each from its paper\n")
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["year", "h0", "err", "kind", "ref", "source", "where", "quote", "note", "check"])
        w.writerows(rows)
    sums = f"{hashlib.sha256(open(os.path.join(EXTRACT, name), 'rb').read()).hexdigest()}  extract/{name}\n"
    sumfile = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sumfile) and open(sumfile).read() != sums:
        sys.exit("the extract differs from SHA256SUMS")
    with open(sumfile, "w") as f:
        f.write(sums)
    print("extract/h0.csv:", len(rows), "values; SHA256SUMS checked")


if __name__ == "__main__":
    main()
