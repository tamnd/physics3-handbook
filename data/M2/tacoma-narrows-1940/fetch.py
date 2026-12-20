"""Write the extract of the motions of the Tacoma Narrows bridge in 1940, and check it.

Sources:
- R. G. Fuller, C. R. Lang and R. H. Lang, "Twin Views of the Tacoma Narrows Bridge Collapse: a user's guide to
  accompany the DVD", American Association of Physics Teachers (2000),
  https://www.aapt.org/store/upload/tacoma_narrows2.pdf
  The guide quotes the report of the Federal Works Agency of 1941 on the failure.
- K. Y. Billah and R. H. Scanlan, "Resonance, Tacoma Narrows bridge failure, and undergraduate physics textbooks",
  American Journal of Physics 59 (2), 118-124 (1991), doi:10.1119/1.16590.

The sources give the motions in their text, not as a data file, so there is nothing to download as data. The values
below were typed from the text. A rate in vibrations a minute is turned into a frequency in Hz by dividing by 60. The
sizes are the distance between the highest and the lowest point of the motion (feet), or the angle of the twist each
way (degrees), as the sources give them.

Run: python fetch.py           writes extract/motions.csv and extract/bridge.json, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("motions.csv", "bridge.json")

# when, motion, segments of the main span, rate per minute, size, unit of size, wind in miles an hour, source
MOTIONS = [
    ("1940-07 to 1940-11", "vertical", 1, 8, 2, "ft", "", "fuller2000"),
    ("1940-11-07 09:30", "vertical", "8 or 9", 36, 3, "ft", "40-45", "fuller2000"),
    ("1940-11-07 10:00", "torsion", 2, 14, "", "", "40-45", "fuller2000"),
    ("1940-11-07 after 10:00", "torsion", 2, 12, 35, "deg", "40-45", "fuller2000"),
]

BRIDGE = {
    "sources": ["fuller2000", "billah1991"],
    "opened": "1940-07-01",
    "failed": "1940-11-07, shortly after 11:00",
    "main_span_ft": 2800,
    "width_ft": 39,
    "girder_depth_ft": 8,
    "vertical_modes_before_november": ("0 to 8 nodes between the towers; the most common had no node, "
                                       "8 a minute, up to 2 ft"),
    "wind_and_motion": ("motions of several feet in a wind of 3 or 4 miles an hour, "
                        "and none at times in 35 miles an hour"),
    "vortex_shedding_hz_on_7_november": 1.0,
    "vortex_shedding_note": "Billah and Scanlan estimate about 1 Hz, five times the frequency of the twisting",
    "columns": {"when": "date and time", "motion": "vertical or torsion", "segments": "segments of the main span",
                "per_minute": "vibrations a minute", "f_hz": "frequency in Hz, per_minute/60",
                "size": "height from top to bottom (ft) or twist each way (deg)", "size_unit": "ft or deg",
                "wind_mph": "wind in miles an hour", "source": "key of the source"},
    "rows": len(MOTIONS),
}


def table() -> str:
    lines = ["when,motion,segments,per_minute,f_hz,size,size_unit,wind_mph,source"]
    for when, motion, seg, rate, size, unit, wind, src in MOTIONS:
        lines.append(",".join([when, motion, str(seg), str(rate), f"{rate / 60:.3f}", str(size), unit, wind, src]))
    return "\n".join(lines) + "\n"


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def checks():
    assert len(MOTIONS) == 4
    assert abs(36 / 60 - 0.60) < 1e-9 and round(14 / 60, 2) == 0.23 and round(12 / 60, 2) == 0.20


if __name__ == "__main__":
    checks()
    if "--check" in sys.argv:
        want = dict(reversed(line.split()) for line in open(os.path.join(HERE, "SHA256SUMS")) if line.strip())
        bad = [f for f in FILES if sha(os.path.join(OUT, f)) != want.get(f"extract/{f}")]
        assert open(os.path.join(OUT, "motions.csv")).read() == table(), "the extract differs from the table"
        print("ok" if not bad else f"changed: {', '.join(bad)}")
        sys.exit(1 if bad else 0)
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "motions.csv"), "w").write(table())
    json.dump(BRIDGE, open(os.path.join(OUT, "bridge.json"), "w"), indent=1)
    open(os.path.join(OUT, "bridge.json"), "a").write("\n")
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for nm in FILES:
            f.write(f"{sha(os.path.join(OUT, nm))}  extract/{nm}\n")
    print(f"{len(MOTIONS)} motions")
