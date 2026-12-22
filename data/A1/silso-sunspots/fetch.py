"""Fetch the monthly, the 13-month smoothed and the yearly mean total sunspot number (version 2.0) and the dates of
the minima and maxima of the solar cycles, from WDC-SILSO, for A1 Chapter 7.

Source: the World Data Center SILSO (Sunspot Index and Long-term Solar Observations), Royal Observatory of Belgium,
Brussels (https://www.sidc.be/SILSO/), its data files https://www.sidc.be/SILSO/DATA/SN_m_tot_V2.0.csv (monthly
mean, from January 1749), SN_ms_tot_V2.0.csv (13-month smoothed) and SN_y_tot_V2.0.csv (yearly mean, from 1700),
and its table of the minima and maxima of cycles 1 to 25, https://www.sidc.be/SILSO/cyclesminmax. Fetched on
2026-12-22.

The data files have one line per month (per year), fields separated by semicolons: year, month, decimal year (the
middle of the month), sunspot number, its standard deviation, the number of observations, and a marker (1 definitive,
0 provisional). SILSO writes -1 where there is no standard deviation or number of observations (before 1818); the
extract leaves these fields empty. The smoothed file writes -1 for the first and last six months, where the 13-month
window does not fit; the extract leaves them out. The extract stops at END, the last month in the files on the date
of the fetch, so that a later run gives the same months; SILSO can still revise the provisional months, and then the
checksum says so.

The table of the cycles is read from the HTML page (the table with id TableauCyclesMinMax); its decimal commas are
turned into points. The script checks it against the smoothed series: for each cycle the smoothed value in the month
of the minimum and of the maximum must be the number in the table (to 0.25; the script prints the months where they differ by more
than 0.05), and the maximum must be the largest smoothed value
between this minimum and the next one.

Run: python fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/silso-sunspots.
"""
import csv
import hashlib
import html
import os
import re
import urllib.request

BASE = "https://www.sidc.be/SILSO/"
FILES = {"monthly": "DATA/SN_m_tot_V2.0.csv", "smoothed": "DATA/SN_ms_tot_V2.0.csv",
         "yearly": "DATA/SN_y_tot_V2.0.csv", "cycles": "cyclesminmax"}
END = (2026, 11)            # the last month in the files on 2026-12-22
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "silso-sunspots")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "physics3-handbook-data/1.0"}


def get(key: str) -> str:
    path = os.path.join(RAW, os.path.basename(FILES[key]) + (".html" if key == "cycles" else ""))
    if not os.path.exists(path):
        req = urllib.request.Request(BASE + FILES[key], headers=UA)
        with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    return open(path, encoding="utf-8").read()


def rows(text: str) -> list[list[str]]:
    return [[x.strip() for x in line.split(";")] for line in text.splitlines() if line.strip()]


def opt(x: str, kind=float):
    """The value, or '' where SILSO writes -1 (no value)."""
    return "" if float(x) == -1 else kind(x)


def cycles(page: str) -> list[tuple]:
    i = page.index("TableauCyclesMinMax")
    table = page[i:page.index("</table>", i)]
    out = []
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", table, re.S):
        cells = [html.unescape(re.sub(r"<[^>]*>", "", c)).strip()
                 for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", tr, re.S)]
        if cells and cells[0].isdigit():
            n, y0, m0, s0, y1, m1, s1 = cells
            out.append((int(n), int(y0), int(m0), float(s0.replace(",", ".")), int(y1), int(m1),
                        float(s1.replace(",", "."))))
    return out


def write(name: str, header: list[str], data, comment: str) -> str:
    path = os.path.join(EXTRACT, name)
    with open(path, "w", newline="") as f:
        f.write(f"# {comment}\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(data)
    return path


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)
    src = "WDC-SILSO, Royal Observatory of Belgium, Brussels, doi:10.24414/qnza-ac80; read 2026-12-22 by fetch.py"

    monthly = [r for r in rows(get("monthly")) if (int(r[0]), int(r[1])) <= END]
    assert len(monthly[0]) == 7 and (monthly[0][0], monthly[0][1]) == ("1749", "01")
    assert (int(monthly[-1][0]), int(monthly[-1][1])) == END, monthly[-1]
    assert len(monthly) == (END[0] - 1749) * 12 + END[1]
    for k, r in enumerate(monthly):
        assert (int(r[0]), int(r[1])) == (1749 + k // 12, k % 12 + 1), r
        assert 0 <= float(r[3]) < 500 and r[6] in ("0", "1"), r
    m_rows = [(r[0], int(r[1]), r[2], r[3], opt(r[4], str), opt(r[5], int), 1 - int(r[6])) for r in monthly]
    out = [write("sn-monthly.csv", ["year", "month", "decimal_year", "sn", "sd", "n_obs", "provisional"], m_rows,
                 f"Monthly mean total sunspot number V2.0, {src}")]

    smoothed = {(int(r[0]), int(r[1])): float(r[3]) for r in rows(get("smoothed")) if (int(r[0]), int(r[1])) <= END}
    s_rows = [(r[0], int(r[1]), r[2], r[3]) for r in rows(get("smoothed"))
              if (int(r[0]), int(r[1])) <= END and float(r[3]) != -1]
    assert s_rows[0][:2] == ("1749", 7) and len(s_rows) == len(monthly) - 12, (s_rows[0], len(s_rows))
    out.append(write("sn-smoothed.csv", ["year", "month", "decimal_year", "sn_smoothed"], s_rows,
                     f"13-month smoothed monthly total sunspot number V2.0, {src}"))

    yearly = rows(get("yearly"))
    assert yearly[0][0] == "1700.5" and all(float(r[0]) == 1700.5 + k for k, r in enumerate(yearly))
    y_rows = [(r[0], r[1], opt(r[2], str), opt(r[3], int), 1 - int(r[4])) for r in yearly if float(r[0]) < END[0]]
    out.append(write("sn-yearly.csv", ["year", "sn", "sd", "n_obs", "provisional"], y_rows,
                     f"Yearly mean total sunspot number V2.0, {src}"))

    cyc = cycles(get("cycles"))
    assert [c[0] for c in cyc] == list(range(1, 26)), cyc
    c_rows = []
    for k, (n, y0, m0, s0, y1, m1, s1) in enumerate(cyc):
        for ym, v in (((y0, m0), s0), ((y1, m1), s1)):
            assert abs(smoothed[ym] - v) < 0.25, (n, ym, smoothed[ym], v)
            if abs(smoothed[ym] - v) > 0.05:
                print(f"cycle {n}: the table gives {v} for {ym[0]}-{ym[1]:02d}, the smoothed file {smoothed[ym]}")
        nxt = (cyc[k + 1][1], cyc[k + 1][2]) if k + 1 < len(cyc) else END
        window = [v for ym, v in smoothed.items() if (y0, m0) <= ym < nxt and v != -1]
        assert max(window) == smoothed[(y1, m1)], n
        length = f"{(cyc[k + 1][1] - y0) + (cyc[k + 1][2] - m0) / 12:.2f}" if k + 1 < len(cyc) else ""
        c_rows.append((n, y0, m0, s0, y1, m1, s1, f"{(y1 - y0) + (m1 - m0) / 12:.2f}", length))
    out.append(write("sn-cycles.csv", ["cycle", "min_year", "min_month", "min_sn_smoothed", "max_year", "max_month",
                                       "max_sn_smoothed", "rise_years", "length_years"], c_rows,
                     f"Minima and maxima of the 13-month smoothed sunspot number (SILSO table cyclesminmax), {src}"))

    lengths = [float(r[8]) for r in c_rows if r[8]]
    mean = sum(lengths) / len(lengths)
    sd = (sum((x - mean) ** 2 for x in lengths) / (len(lengths) - 1)) ** 0.5
    print(f"{len(monthly)} months to {END}, {len(s_rows)} smoothed, {len(y_rows)} years, {len(c_rows)} cycles")
    for r in c_rows:
        print(f"cycle {r[0]:2d}: min {r[1]}-{r[2]:02d} {r[3]:6.1f}  max {r[4]}-{r[5]:02d} {r[6]:6.1f}  "
              f"rise {r[7]}  length {r[8]}")
    print(f"mean length of cycles 1-24: {mean:.2f} years (sd {sd:.2f}, from {min(lengths)} to {max(lengths)})")

    sums = os.path.join(HERE, "SHA256SUMS")
    new = "".join(f"{hashlib.sha256(open(p, 'rb').read()).hexdigest()}  extract/{os.path.basename(p)}\n" for p in out)
    if os.path.exists(sums):
        old = open(sums).read()
        print("the extract is as before" if old == new else f"a checksum changed:\nnow\n{new}before\n{old}")
    else:
        with open(sums, "w") as f:
            f.write(new)


if __name__ == "__main__":
    main()
