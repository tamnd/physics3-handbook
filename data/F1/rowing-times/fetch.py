"""Write the extract of the world best times of rowing over 2000 m, and check it (F1 Chapter 6).

Source: World Rowing, "World Rowing Cup Media Guide 2026", section 4.1, World Best Times, for the bests set before
2026, https://d2cx26qpfwuhvu.cloudfront.net/worldrowing/wp-content/uploads/2026/05/28113242/WR-Cup-Media-Guide-2026_v2.pdf
and the official results of the finals of the 2026 World Rowing Championships, Amsterdam, for the three bests set
there (men's eight, women's four, women's eight),
https://d3fpn4c9813ycf.cloudfront.net/pdfDocuments/WCH_2026_1/WCH_2026_1_ROW-------------------DAY-003000--_C74A_20260830X6041.PDF
and https://worldrowing.com/2026/08/29/race-report-usa-soars-to-top-of-medal-table-on-day-6/

World Rowing gives the times in PDF files and web pages, not as a data file, so there is nothing to download as data.
The twelve rows below were typed from those pages: the twelve Olympic boat classes of 2000 m, open weight. The news
page of 30 August 2026 prints the men's eight as 6:17.75; the official result is 5:17.75, which the extract keeps.

Run: python fetch.py           writes extract/times.csv and extract/conditions.json, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("times.csv", "conditions.json")
DISTANCE_M = 2000

# class, rowers, oars per rower, cox, time (min:s), nation, date, venue
ROWS = [
    ("M1x", 1, 2, 0, "6:30.74", "NZL", "2017-06-18", "Poznan"),
    ("M2-", 2, 1, 0, "6:08.50", "NZL", "2012-07-28", "Dorney Lake"),
    ("M2x", 2, 2, 0, "5:59.72", "CRO", "2014-08-29", "Amsterdam"),
    ("M4-", 4, 1, 0, "5:37.86", "GBR", "2012-05-25", "Lucerne"),
    ("M4x", 4, 2, 0, "5:32.03", "NED", "2021-07-28", "Tokyo"),
    ("M8+", 8, 1, 1, "5:17.75", "NED", "2026-08-30", "Amsterdam"),
    ("W1x", 1, 2, 0, "7:07.71", "BUL", "2002-09-21", "Seville"),
    ("W2-", 2, 1, 0, "6:47.41", "NZL", "2021-07-28", "Tokyo"),
    ("W2x", 2, 2, 0, "6:37.31", "AUS", "2014-08-29", "Amsterdam"),
    ("W4-", 4, 1, 0, "6:09.87", "USA", "2026-08-29", "Amsterdam"),
    ("W4x", 4, 2, 0, "6:05.13", "CHN", "2021-07-28", "Tokyo"),
    ("W8+", 8, 1, 1, "5:51.88", "ROU", "2026-08-30", "Amsterdam"),
]

CONDITIONS = {
    "source": "World Rowing, Cup Media Guide 2026, section 4.1, and the results of the 2026 World Rowing Championships",
    "distance_m": DISTANCE_M,
    "columns": {
        "class": "boat class: M or W, then the rowers, then x for sculls (two oars each), - for no cox, + for a cox",
        "rowers": "number of rowers, the cox not counted",
        "oars_per_rower": "2 for sculling, 1 for sweep rowing",
        "cox": "1 if the boat carries a cox, else 0",
        "time": "world best time over 2000 m, min:s",
        "time_s": "the same time in s",
        "speed_m_s": "2000 m over the time, in m/s, to 4 decimals",
        "nation": "nation of the crew",
        "date": "date of the race",
        "venue": "place of the race",
    },
    "rows": len(ROWS),
}


def seconds(t: str) -> float:
    m, s = t.split(":")
    return 60 * int(m) + float(s)


def table() -> str:
    lines = ["class,rowers,oars_per_rower,cox,time,time_s,speed_m_s,nation,date,venue"]
    for cl, n, oars, cox, t, nat, day, venue in ROWS:
        ts = seconds(t)
        lines.append(f"{cl},{n},{oars},{cox},{t},{ts:.2f},{DISTANCE_M / ts:.4f},{nat},{day},{venue}")
    return "\n".join(lines) + "\n"


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def checks():
    assert len(ROWS) == 12 and len({r[0] for r in ROWS}) == 12
    for sex in "MW":
        for oars in (1, 2):
            ts = [seconds(r[4]) for r in ROWS if r[0][0] == sex and r[2] == oars]
            assert all(a > b for a, b in zip(ts, ts[1:])), "a larger crew is faster"
    assert seconds("5:17.75") == 317.75 and abs(DISTANCE_M / seconds("6:30.74") - 5.1185) < 5e-4


if __name__ == "__main__":
    checks()
    if "--check" in sys.argv:
        want = dict(reversed(line.split()) for line in open(os.path.join(HERE, "SHA256SUMS")) if line.strip())
        bad = [f for f in FILES if sha(os.path.join(OUT, f)) != want.get(f"extract/{f}")]
        assert open(os.path.join(OUT, "times.csv")).read() == table(), "the extract differs from the table"
        print("ok" if not bad else f"changed: {', '.join(bad)}")
        sys.exit(1 if bad else 0)
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "times.csv"), "w").write(table())
    json.dump(CONDITIONS, open(os.path.join(OUT, "conditions.json"), "w"), indent=1)
    open(os.path.join(OUT, "conditions.json"), "a").write("\n")
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for nm in FILES:
            f.write(f"{sha(os.path.join(OUT, nm))}  extract/{nm}\n")
    print(f"{len(ROWS)} classes")
