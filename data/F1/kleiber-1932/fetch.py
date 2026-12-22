"""Write the extract of Table 1 of Kleiber (1932), "Body size and metabolism", and check it (F1 Chapter 8).

Source: M. Kleiber, Body size and metabolism, Hilgardia 6 (11), 315-353, January 1932, doi:10.3733/hilg.v06n11p315,
Table 1 on page 317: "Basal metabolism of different groups of animals". The site of Hilgardia refused automatic
reading when this extract was made (a check against robots), so the values were typed from the scan at
https://pdodds.w3.uvm.edu/files/papers/others/1932/kleiber1932a.pdf and read against the printed table.

For each of the 13 groups the extract keeps the animal, the average weight W in kilograms, the heat production in
Calories (kilocalories) per 24 hours per animal, and, as a check of the typing, the heat production per unit of
W^0.75 that the table prints. These printed values agree with the heat over W^0.75 to within 0.7 % (group 2),
and most of them to within 0.2 %. Three of the groups (hen, pigeon, ring dove) are birds. Kleiber took each group
from a published study, which the footnotes of the table name.

Run: python fetch.py           writes extract/table1.csv and extract/conditions.json, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("table1.csv", "conditions.json")

# group, animal, class, W in kg, Cal per 24 h per animal, Cal per 24 h per kg^0.75 as printed
ROWS = [
    (1, "steer", "mammal", 679, 8274, 62.2),
    (2, "steer", "mammal", 342, 6255, 79.2),
    (3, "cow", "mammal", 388, 6421, 73.6),
    (4, "man", "mammal", 64.1, 1632, 72.0),
    (5, "woman", "mammal", 56.5, 1349, 65.5),
    (6, "sheep", "mammal", 45.6, 1219.9, 69.4),
    (7, "male dog", "mammal", 15.5, 525, 67.2),
    (8, "female dog", "mammal", 11.6, 443, 70.5),
    (9, "hen", "bird", 1.96, 106, 63.8),
    (10, "pigeon", "bird", 0.300, 30.8, 75.9),
    (11, "male rat", "mammal", 0.226, 25.5, 77.7),
    (12, "female rat", "mammal", 0.173, 20.2, 75.3),
    (13, "ring dove", "bird", 0.150, 19.5, 80.9),
]

CONDITIONS = {
    "source": "Kleiber (1932), Hilgardia 6:315, Table 1, page 317",
    "condition": "basal metabolism, as Kleiber took it from the study that each footnote of the table names",
    "columns": {
        "group": "the number of the group in Table 1",
        "animal": "the animal of the group",
        "class": "mammal or bird",
        "mass_kg": "W, the average weight of the animals of the group, in kg",
        "cal_per_day": "the heat production in Calories (kcal) per 24 hours per animal",
        "cal_per_kg075_printed": "the heat production per kg^0.75 as Table 1 prints it, a check of the typing",
    },
    "kcal_J": 4184,
    "rows": len(ROWS),
}


def table() -> str:
    lines = ["group,animal,class,mass_kg,cal_per_day,cal_per_kg075_printed"]
    for g, a, k, w, q, p in ROWS:
        lines.append(f"{g},{a},{k},{w},{q},{p}")
    return "\n".join(lines) + "\n"


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def checks():
    assert [r[0] for r in ROWS] == list(range(1, 14))
    for g, a, k, w, q, p in ROWS:
        assert abs(q / w**0.75 / p - 1) < 0.007, (g, a, q / w**0.75, p)   # the typing agrees with the table
    per = [r[5] for r in ROWS]
    assert abs(sum(per) / 13 - 71.8) < 0.05                                # the average that the table prints
    assert abs(sum(r[5] for r in ROWS if r[0] in (4, 5, 7, 8, 9, 10, 11, 12, 13)) / 9 - 72.1) < 0.05


if __name__ == "__main__":
    checks()
    if "--check" in sys.argv:
        want = dict(reversed(line.split()) for line in open(os.path.join(HERE, "SHA256SUMS")) if line.strip())
        bad = [f for f in FILES if sha(os.path.join(OUT, f)) != want.get(f"extract/{f}")]
        assert open(os.path.join(OUT, "table1.csv")).read() == table(), "the extract differs from the table"
        print("ok" if not bad else f"changed: {', '.join(bad)}")
        sys.exit(1 if bad else 0)
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "table1.csv"), "w").write(table())
    json.dump(CONDITIONS, open(os.path.join(OUT, "conditions.json"), "w"), indent=1)
    open(os.path.join(OUT, "conditions.json"), "a").write("\n")
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for nm in FILES:
            f.write(f"{sha(os.path.join(OUT, nm))}  extract/{nm}\n")
    print(f"{len(ROWS)} groups")
