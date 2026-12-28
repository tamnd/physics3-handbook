"""Write the extract of the strain noise of LIGO Hanford around GW150914, and check it.

Source: LIGO Scientific Collaboration and Virgo Collaboration, Gravitational Wave Open Science Center (GWOSC), the
strain of the Hanford detector H1 for the event GW150914 of the catalogue GWTC-1, version 3: the file
H-H1_GWOSC_4KHZ_R1-1126257415-4096.txt.gz, 4096 seconds sampled 4096 times a second from GPS time 1126257415, at
https://gwosc.org/eventapi/json/GWTC-1-confident/GW150914/v3/, under CC BY 4.0, read on 2026-12-28. The event
itself is at GPS time 1126259462.4, 2047.4 seconds into the file. The strain h is the dimensionless change of the
length of an arm, dL/L.

What the script does (needs numpy):
- The power spectral density of the strain by Welch's method: segments of 4 s with a Hann window, half overlapping,
  their mean removed, the squared moduli of their Fourier transforms averaged over all 2047 segments.
- The whitening: the whole series, its mean removed and its first and last 4 s tapered by half a cosine, is Fourier
  transformed, divided by the square root of that density (interpolated linearly in frequency) and kept between
  20 and 1000 Hz, with half-cosine edges from 15 to 20 Hz and from 1000 to 1100 Hz, then transformed back. Whitening
  gives every frequency the same weight, so the large noise below 20 Hz and the lines of the power mains no longer
  dominate the series.
- The first and last 8 s are dropped, which leaves 4080 s, 16 711 680 samples. The samples are put in units of a
  robust standard deviation: sigma = 1.4826 times the median of the absolute deviations from the median, which for
  a Gaussian equals its standard deviation but is not moved by a few large values. The unit of the whitened series
  is arbitrary, so only z = (x - median)/sigma is kept.
- extract/hist.csv counts the samples of z in bins of 0.25 from -12 to 12 (no sample falls outside).
  extract/seconds.csv gives for each second of the 4080 the largest |z| in it, with the second counted from the
  start of the file. extract/conditions.json gives the source, the steps and the counts of |z| >= 1, 2, ..., 8
  with what a Gaussian expects.

The samples of the whitened series are not independent (the band stops at 1000 Hz, so neighbours a quarter of a
millisecond apart are correlated), but the number of samples expected in a bin is still N times the probability
of the bin.

Run: python fetch.py               downloads the file (164 MB, kept in memory only), checks its SHA-256 sum and
                                   writes extract/ and SHA256SUMS
     python fetch.py --from FILE   does the same from a copy of the file already on the disk
     python fetch.py --check       checks the extract against SHA256SUMS and its sums; needs no network
"""
import gzip
import hashlib
import io
import json
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("hist.csv", "seconds.csv", "conditions.json")
NAME = "H-H1_GWOSC_4KHZ_R1-1126257415-4096.txt.gz"
URL = "https://gwosc.org/eventapi/json/GWTC-1-confident/GW150914/v3/" + NAME
SHA = "5097fe337fbf7fb2ce4873689981b34e4e6c5bdd91dfa728f9a6c3b858396a6b"
SIZE = 164479356
READ_ON = "2026-12-28"
FS = 4096          # samples a second
GPS0 = 1126257415  # GPS time of the first sample
EVENT = 1126259462.4
EDGE = 8           # seconds dropped at each end
BAND = (15.0, 20.0, 1000.0, 1100.0)  # Hz: the taper rises from 15 to 20 and falls from 1000 to 1100
BIN, ZMAX = 0.25, 12.0


def raw_bytes(argv):
    if "--from" in argv:
        with open(argv[argv.index("--from") + 1], "rb") as fh:
            raw = fh.read()
    else:
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=600) as r:
            raw = r.read()
    assert len(raw) == SIZE and hashlib.sha256(raw).hexdigest() == SHA, "the file has changed: read the event page again"
    return raw


def whiten(x):
    import numpy as np
    n = len(x)
    seg = 4 * FS
    w = np.hanning(seg)
    acc = np.zeros(seg // 2 + 1)
    k = 0
    for s in range(0, n - seg + 1, seg // 2):
        part = x[s:s + seg]
        acc += np.abs(np.fft.rfft(w * (part - part.mean()))) ** 2
        k += 1
    psd = acc / k * 2 / (FS * (w ** 2).sum())
    fp = np.fft.rfftfreq(seg, 1 / FS)
    taper = np.ones(n)
    rise = 0.5 * (1 - np.cos(np.pi * np.arange(4 * FS) / (4 * FS)))
    taper[:4 * FS], taper[-4 * FS:] = rise, rise[::-1]
    f = np.fft.rfftfreq(n, 1 / FS)
    lo1, lo2, hi1, hi2 = BAND
    band = np.where((f >= lo2) & (f <= hi1), 1.0, 0.0)
    m = (f > lo1) & (f < lo2)
    band[m] = 0.5 * (1 - np.cos(np.pi * (f[m] - lo1) / (lo2 - lo1)))
    m = (f > hi1) & (f < hi2)
    band[m] = 0.5 * (1 + np.cos(np.pi * (f[m] - hi1) / (hi2 - hi1)))
    y = np.fft.irfft(np.fft.rfft((x - x.mean()) * taper) / np.sqrt(np.interp(f, fp, psd)) * band, n=n)
    y = y[EDGE * FS:-EDGE * FS]
    med = np.median(y)
    return (y - med) / (1.4826 * np.median(np.abs(y - med))), k


def gauss_beyond(z):
    """The probability that a Gaussian variable lies at least z standard deviations from its mean."""
    return math.erfc(z / math.sqrt(2))


def write(argv):
    import numpy as np
    raw = raw_bytes(argv)
    with gzip.open(io.BytesIO(raw), "rt") as fh:
        x = np.loadtxt(fh, comments="#")
    del raw
    assert len(x) == 4096 * FS and not np.isnan(x).any()
    z, segments = whiten(x)
    n = len(z)
    edges = np.arange(-ZMAX, ZMAX + BIN / 2, BIN)
    h, _ = np.histogram(z, bins=edges)
    assert h.sum() == n, "a sample lies outside the bins"
    sec = np.abs(z).reshape(-1, FS).max(axis=1)
    beyond = {str(k): {"observed": int((np.abs(z) >= k).sum()), "gaussian": round(n * gauss_beyond(k), 6)}
              for k in range(1, 9)}
    hist = "lo,hi,count\n" + "".join(f"{a:.2f},{a + BIN:.2f},{c}\n" for a, c in zip(edges[:-1], h))
    secs = "second,gps,max_abs_z\n" + "".join(f"{EDGE + i},{GPS0 + EDGE + i},{v:.3f}\n" for i, v in enumerate(sec))
    top = int(np.argmax(np.abs(z)))
    cond = {
        "source": "LIGO Scientific Collaboration and Virgo Collaboration, Gravitational Wave Open Science Center, "
                  "GW150914 (GWTC-1-confident, v3), strain of H1",
        "url": URL,
        "licence": "CC-BY-4.0",
        "read_on": READ_ON,
        "source_sha256_as_read": SHA,
        "source_bytes": SIZE,
        "sample_rate_hz": FS,
        "gps_start": GPS0,
        "gps_event": EVENT,
        "seconds_dropped_at_each_end": EDGE,
        "psd": f"Welch, 4 s Hann segments, half overlap, {segments} segments",
        "band_hz": {"taper_from": BAND[0], "pass_from": BAND[1], "pass_to": BAND[2], "taper_to": BAND[3]},
        "sigma": "1.4826 times the median absolute deviation of the whitened series",
        "samples": n,
        "std_of_z": round(float(z.std()), 5),
        "kurtosis_of_z": round(float(((z - z.mean()) ** 4).mean() / z.var() ** 2), 4),
        "largest_abs_z": round(float(abs(z[top])), 3),
        "largest_abs_z_gps": round(GPS0 + EDGE + top / FS, 4),
        "largest_abs_z_within_half_second_of_event": round(float(np.abs(
            z[int((EVENT - GPS0 - EDGE - 0.5) * FS):int((EVENT - GPS0 - EDGE + 0.5) * FS)]).max()), 3),
        "abs_z_at_least": beyond,
        "numpy": np.__version__,
        "columns": {
            "hist.csv": "lo, hi: the edges of a bin of z; count: the samples with lo <= z < hi",
            "seconds.csv": "second: from the start of the file; gps: its GPS time; max_abs_z: the largest |z| in it",
        },
        "notes": [
            "Neighbouring samples are correlated by the band limit, so the counts are not independent draws.",
            "GWOSC asks users to acknowledge the data as CITATION.md gives.",
        ],
    }
    os.makedirs(OUT, exist_ok=True)
    text = {"hist.csv": hist, "seconds.csv": secs, "conditions.json": json.dumps(cond, indent=1) + "\n"}
    for name in FILES:
        with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text[name])
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf-8", newline="\n") as fh:
        for name in FILES:
            with open(os.path.join(OUT, name), "rb") as g:
                fh.write(f"{hashlib.sha256(g.read()).hexdigest()}  extract/{name}\n")
    print(json.dumps({k: cond[k] for k in ("samples", "std_of_z", "kurtosis_of_z", "largest_abs_z",
                                             "largest_abs_z_gps", "largest_abs_z_within_half_second_of_event")}))
    print(json.dumps(beyond))


def check():
    want = dict(reversed(line.split()) for line in open(os.path.join(HERE, "SHA256SUMS")) if line.strip())
    bad = []
    for f in FILES:
        with open(os.path.join(OUT, f), "rb") as fh:
            if hashlib.sha256(fh.read()).hexdigest() != want.get(f"extract/{f}"):
                bad.append(f)
    with open(os.path.join(OUT, "conditions.json"), encoding="utf-8") as fh:
        cond = json.load(fh)
    with open(os.path.join(OUT, "hist.csv"), encoding="utf-8") as fh:
        counts = [int(line.split(",")[2]) for line in fh.readlines()[1:]]
    with open(os.path.join(OUT, "seconds.csv"), encoding="utf-8") as fh:
        top = [float(line.split(",")[2]) for line in fh.readlines()[1:]]
    assert len(counts) == round(2 * ZMAX / BIN) and sum(counts) == cond["samples"]
    assert len(top) * FS == cond["samples"] and abs(max(top) - cond["largest_abs_z"]) < 0.001
    print("ok" if not bad else f"changed: {', '.join(bad)}")
    return not bad


if __name__ == "__main__":
    if "--check" in sys.argv:
        sys.exit(0 if check() else 1)
    write(sys.argv)
