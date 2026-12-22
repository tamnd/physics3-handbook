"""Write the extract of the senior world records of weightlifting in the total, 2018 to 2025, and check it (F1 Chapter 7).

Source: the International Weightlifting Federation (IWF), the senior world records in the ten body-weight
categories for men and the ten for women that were in use from 1 November 2018 to 31 May 2025. The IWF lists them
at https://iwf.sport/results/world-records/ . That page refused automatic reading when this extract was made
(HTTP 403), so the values were taken from the list of the English Wikipedia, "List of world records in Olympic
weightlifting", revision 1298068088 of 30 June 2025, section "Historical records", tables "Men (2018-2025)" and
"Women (2018-2025)". Each row there cites the IWF result of the competition. Revision 1290626208 of 16 May 2025,
when these categories were still in use, has the same totals.

When no lift reached the level that the IWF set for a new category in 2018, the IWF keeps that level as a "world
standard". In the total this is the case only for women 87 kg; the row has the kind "standard" and no athlete.

Run: python fetch.py           writes extract/totals.csv and extract/conditions.json, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("totals.csv", "conditions.json")

# sex, category, upper limit of body mass in kg (empty for the open category), total in kg, kind, athlete,
# nation, date, place
ROWS = [
    ("M", "55", 55, 294, "record", "Om Yun-chol", "PRK", "2019-09-18", "Pattaya"),
    ("M", "61", 61, 318, "record", "Li Fabin", "CHN", "2019-09-19", "Pattaya"),
    ("M", "67", 67, 339, "record", "Chen Lijun", "CHN", "2019-04-21", "Ningbo"),
    ("M", "73", 73, 365, "record", "Rizki Juniansyah", "INA", "2024-04-04", "Phuket"),
    ("M", "81", 81, 378, "record", "Lü Xiaojun", "CHN", "2019-09-22", "Pattaya"),
    ("M", "89", 89, 405, "record", "Karlos Nasar", "BUL", "2024-12-11", "Manama"),
    ("M", "96", 96, 417, "record", "Karlos Nasar", "BUL", "2025-04-19", "Chisinau"),
    ("M", "102", 102, 413, "record", "Liu Huanhua", "CHN", "2024-04-08", "Phuket"),
    ("M", "109", 109, 435, "record", "Simon Martirosyan", "ARM", "2018-11-09", "Ashgabat"),
    ("M", "+109", None, 492, "record", "Lasha Talakhadze", "GEO", "2021-12-17", "Tashkent"),
    ("W", "45", 45, 200, "record", "Zhao Jinhong", "CHN", "2024-12-06", "Manama"),
    ("W", "49", 49, 221, "record", "Ri Song-gum", "PRK", "2024-04-01", "Phuket"),
    ("W", "55", 55, 234, "record", "Kang Hyon-gyong", "PRK", "2024-04-02", "Phuket"),
    ("W", "59", 59, 249, "record", "Kim Il-gyong", "PRK", "2024-12-09", "Manama"),
    ("W", "64", 64, 264, "record", "Ri Suk", "PRK", "2024-12-10", "Manama"),
    ("W", "71", 71, 276, "record", "Song Kuk-hyang", "PRK", "2025-05-13", "Jiangshan"),
    ("W", "76", 76, 279, "record", "Liao Guifang", "CHN", "2025-05-13", "Jiangshan"),
    ("W", "81", 81, 284, "record", "Liang Xiaomei", "CHN", "2023-12-12", "Doha"),
    ("W", "87", 87, 294, "standard", "", "", "", ""),
    ("W", "+87", None, 335, "record", "Li Wenwen", "CHN", "2021-04-25", "Tashkent"),
]

CONDITIONS = {
    "source": "IWF senior world records, categories of 2018 to 2025, via English Wikipedia revision 1298068088",
    "valid": "categories in use from 2018-11-01 to 2025-05-31",
    "columns": {
        "sex": "M for men, W for women",
        "category": "the body-weight category, in kg; + marks the open category above the last limit",
        "limit_kg": "the upper limit of body mass of the category, in kg; empty for the open category",
        "total_kg": "the world record of the total, the best snatch plus the best clean and jerk, in kg",
        "kind": "record for a lift made, standard for the level set by the IWF in 2018 and not reached",
        "athlete": "the lifter who holds the record",
        "nation": "IOC code of the nation of the lifter",
        "date": "date of the competition",
        "place": "city of the competition",
    },
    "rows": len(ROWS),
}


def table() -> str:
    lines = ["sex,category,limit_kg,total_kg,kind,athlete,nation,date,place"]
    for sex, cat, lim, tot, kind, who, nat, day, place in ROWS:
        lines.append(f"{sex},{cat},{'' if lim is None else lim},{tot},{kind},{who},{nat},{day},{place}")
    return "\n".join(lines) + "\n"


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def checks():
    assert len(ROWS) == 20 and len({(r[0], r[1]) for r in ROWS}) == 20
    for sex in "MW":
        rows = [r for r in ROWS if r[0] == sex]
        lims = [r[2] for r in rows if r[2] is not None]
        assert len(rows) == 10 and lims == sorted(lims) and rows[-1][2] is None
    assert [r[1] for r in ROWS if r[4] == "standard"] == ["87"]


if __name__ == "__main__":
    checks()
    if "--check" in sys.argv:
        want = dict(reversed(line.split()) for line in open(os.path.join(HERE, "SHA256SUMS")) if line.strip())
        bad = [f for f in FILES if sha(os.path.join(OUT, f)) != want.get(f"extract/{f}")]
        assert open(os.path.join(OUT, "totals.csv")).read() == table(), "the extract differs from the table"
        print("ok" if not bad else f"changed: {', '.join(bad)}")
        sys.exit(1 if bad else 0)
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "totals.csv"), "w").write(table())
    json.dump(CONDITIONS, open(os.path.join(OUT, "conditions.json"), "w"), indent=1)
    open(os.path.join(OUT, "conditions.json"), "a").write("\n")
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for nm in FILES:
            f.write(f"{sha(os.path.join(OUT, nm))}  extract/{nm}\n")
    print(f"{len(ROWS)} categories")
