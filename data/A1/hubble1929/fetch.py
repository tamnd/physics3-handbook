"""Write two early tables of the velocities of the nebulae, for A1 Chapter 11:

1. Table 1 of E. Hubble, "A relation between distance and radial velocity among extra-galactic nebulae",
   Proceedings of the National Academy of Sciences 15, 168-173 (1929): the 24 nebulae whose distances Hubble
   estimated, with their distances and velocities (extract/hubble1929.csv).
2. Table I of V. M. Slipher, "Nebulae", Proceedings of the American Philosophical Society 56, 403-409 (1917):
   the radial velocities of 25 spiral nebulae (extract/slipher1917.csv).

No machine-readable copy of either table was found, so both were read by eye from scans and typed into this file
(HUBBLE and SLIPHER below). Each row was read twice.

Sources of the scans, fetched on 2026-12-23:
- Hubble: page 169 of the scan in PubMed Central (PMC522427),
  https://cdn.ncbi.nlm.nih.gov/pmc/blobs/45f4/522427/6978f1acb15a/pnas01016-0007.png
- Slipher: the scan of the paper on the page of J. A. Peacock at the Royal Observatory Edinburgh,
  https://www.roe.ac.uk/~jap/slipher/slipher_1917.pdf (7 pages, Table I on page 405).

The script downloads both scans again and checks their SHA-256 (the scans are the sources of the transcription;
the script reads no numbers from them), and writes the two extracts from the typed tables.

Run: python fetch.py  (standard library only; the cache is $XDG_CACHE_HOME/physics3/hubble1929)
"""
import csv
import hashlib
import os
import socket
import sys
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "hubble1929")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
SCANS = [
    ("https://cdn.ncbi.nlm.nih.gov/pmc/blobs/45f4/522427/6978f1acb15a/pnas01016-0007.png", "hubble1929-p169.png",
     "cc3f720d33dbe0d54e916c542e15fd60c15cc860f986896343631382624e4c31"),
    ("https://www.roe.ac.uk/~jap/slipher/slipher_1917.pdf", "slipher1917.pdf",
     "24de227557517d826b67adfd6c48d42634fc441cad5b7e137a634024a63caa1f"),
]

# Hubble (1929), Table 1: object, m_s (photographic magnitude of the brightest stars; "" where printed ".."),
# r (distance in units of 10^6 parsecs), v (velocity in km/s), m_t (visual magnitude of the nebula), M_t (its
# absolute visual magnitude). Only the first M_t is printed with its minus sign, but all are negative: the column
# mean is printed -15.5. They are typed here with the sign.
HUBBLE = """
S.Mag. - 0.032 +170 1.5 -16.0
L.Mag. - 0.034 +290 0.5 -17.2
NGC6822 - 0.214 -130 9.0 -12.7
NGC598 - 0.263 -70 7.0 -15.1
NGC221 - 0.275 -185 8.8 -13.4
NGC224 - 0.275 -220 5.0 -17.2
NGC5457 17.0 0.45 +200 9.9 -13.3
NGC4736 17.3 0.5 +290 8.4 -15.1
NGC5194 17.3 0.5 +270 7.4 -16.1
NGC4449 17.8 0.63 +200 9.5 -14.5
NGC4214 18.3 0.8 +300 11.3 -13.2
NGC3031 18.5 0.9 -30 8.3 -16.4
NGC3627 18.5 0.9 +650 9.1 -15.7
NGC4826 18.5 0.9 +150 9.0 -15.7
NGC5236 18.5 0.9 +500 10.4 -14.4
NGC1068 18.7 1.0 +920 9.1 -15.9
NGC5055 19.0 1.1 +450 9.6 -15.6
NGC7331 19.0 1.1 +500 10.4 -14.8
NGC4258 19.5 1.4 +500 8.7 -17.0
NGC4151 20.0 1.7 +960 12.0 -14.2
NGC4382 - 2.0 +500 10.0 -16.5
NGC4472 - 2.0 +850 8.8 -17.7
NGC4486 - 2.0 +800 9.7 -16.8
NGC4649 - 2.0 +1090 9.5 -17.0
"""
# Slipher (1917), Table I: NGC number and velocity in km/s ("The plus sign denotes the nebula is receding").
SLIPHER = """
221 -300
224 -300
598 -260
1023 +300
1068 +1100
2683 +400
3031 -30
3115 +600
3379 +780
3521 +730
3623 +800
3627 +650
4258 +500
4526 +580
4565 +1100
4594 +1100
4649 +1090
4736 +290
4826 +150
5005 +900
5055 +450
5194 +270
5236 +500
5866 +650
7331 +500
"""
NAMES = {"S.Mag.": "SMC", "L.Mag.": "LMC"}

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


def write(name: str, head: str, cols: list[str], rows: list[list[str]]) -> str:
    with open(os.path.join(EXTRACT, name), "w", newline="") as fh:
        fh.write(head + "\n")
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(cols)
        w.writerows(rows)
    return f"{hashlib.sha256(open(os.path.join(EXTRACT, name), 'rb').read()).hexdigest()}  extract/{name}\n"


def main() -> None:
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)
    for url, name, sha in SCANS:
        path = os.path.join(RAW, name)
        if not os.path.exists(path):
            with open(path, "wb") as f:
                f.write(download(url))
        got = hashlib.sha256(open(path, "rb").read()).hexdigest()
        if got != sha:
            sys.exit(f"{name} has SHA-256 {got}, expected {sha}")
    print("the two scans: SHA-256 checked")
    hub = [r.split() for r in HUBBLE.strip().splitlines()]
    if len(hub) != 24 or any(len(r) != 6 for r in hub):
        sys.exit("HUBBLE must have 24 rows of 6 fields")
    dist = [float(r[2]) for r in hub]
    if dist != sorted(dist):
        sys.exit("Table 1 is in the order of the distance")
    if round(sum(float(r[5]) for r in hub) / 24, 1) != -15.5:
        sys.exit("the mean of M_t is printed -15.5")
    rows = [[NAMES.get(r[0], r[0].replace("NGC", "NGC ")), "" if r[1] == "-" else r[1], r[2], r[3].lstrip("+"), r[4], r[5]]
            for r in hub]
    sums = write("hubble1929.csv", "# Hubble (1929), PNAS 15, 168, Table 1, transcribed from the PMC scan of page 169; "
                 "r in Mpc (10^6 pc), v in km/s", ["object", "m_s", "r_mpc", "v_kms", "m_t", "M_t"], rows)
    sli = [r.split() for r in SLIPHER.strip().splitlines()]
    if len(sli) != 25 or sum(r[1].startswith("-") for r in sli) != 4:
        sys.exit("SLIPHER must have 25 rows, 4 of them approaching")
    sums += write("slipher1917.csv", "# Slipher (1917), Proc. Am. Phil. Soc. 56, 403, Table I, transcribed from the "
                  "scan; v in km/s, + receding", ["ngc", "v_kms"], [[r[0], r[1].lstrip("+")] for r in sli])
    print(f"hubble1929.csv: 24 rows, r {dist[0]} to {dist[-1]} Mpc; slipher1917.csv: 25 rows")
    path = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(path):
        old = open(path).read()
        print("the extracts are as before" if old == sums else f"a checksum changed:\nnow\n{sums}before\n{old}")
    else:
        with open(path, "w") as fh:
            fh.write(sums)


if __name__ == "__main__":
    main()
