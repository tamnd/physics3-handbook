"""Write the tables of air conditioners and their labels used in B2 Chapter 5 (Heat pumps and buildings), and check
that the documents they come from are still the ones read.

The numbers of these tables are printed in documents, not served as data files, so they are typed here from the
pages named below, and the script writes them as CSV. With --check it also downloads the three PDF documents and
compares their SHA-256 with the ones read on 29 December 2026, so that a changed document is noticed.

Sources:
   https://hacspace.sfo3.digitaloceanspaces.com/pdfs/Daikin/OTERRA_FTXF_FTKF_RXF_RKF/DAIKIN%20OTERRA%20R-32%20FTXF-FTKF
   %20AXVJU%20SERIES%20-%20ENGINEERING%20DATA.pdf
Daikin, Engineering data ED3WM22S-NA24V1, FTKF-A and FTXF-A series (49 pages, file made in January 2024). Page 19
(PDF page 23, drawing 3D148831A) is the cooling capacity table of FTKF12A with RKF12A; the row for indoor air at
27 degrees C dry bulb and 19 degrees C wet bulb is kept. Page 23 (PDF page 27, drawing 3D148838C) is the heating
capacity table of FTXF12A with RXF12A; the row for indoor air at 21.1 degrees C dry bulb is kept.
   https://cdn.standards.iteh.ai/samples/56467/90c463d2acea405e9eb3ee48f2d34b38/ISO-16358-1-2013.pdf
the free sample of ISO 16358-1:2013 (12 pages). Table 3 on page 8 is the reference season of hours by outdoor
temperature.
   https://dulieuphapluat.vn/van-ban/dien-dien-tu-van-ban/tieu-chuan-quoc-gia-tcvn-78302021-ve-may-dieu-hoa-khong-khi-
   khong-ong-gio-hieu-suat-nang-luong-1152037.html
the text of TCVN 7830:2021; Table 1 gives the lowest CSPF of each of the five levels. The page is a web page that
changes with its advertising, so it is not checked by hash.
   https://www.energy-community.org/dam/jcr:d2ff43b5-12f1-4aef-bece-e7d71ca5b679/Regulation_626_2011_EE.pdf
the copy of Commission Delegated Regulation (EU) No 626/2011 kept by the Energy Community, with Annex II as in
https://eur-lex.europa.eu/eli/reg_del/2011/626/oj; Annex II, Table 1, gives the classes by SEER and SCOP.

What the script writes (standard library only), in extract/:
- daikin-ftkf12a-cooling.csv: outdoor_C, total_kW, sensible_kW, power_kW, for a room at 27/19 degrees C. The rows
  at 46 and 48 degrees C are those where the machine protects itself and runs at reduced speed.
- daikin-ftxf12a-heating.csv: outdoor_wb_C (wet bulb), capacity_kW, power_kW, for a room at 21.1 degrees C. The
  capacity includes the loss of defrosting, which shows near 0 degrees C.
- iso16358-bins.csv: outdoor_C, hours.
- tcvn7830-2021-levels.csv: type, capacity_min_W, capacity_max_W, level_1 ... level_5 (lowest CSPF of each level).
- eu626-classes.csv: class, seer_min, scop_min_average (empty for the lowest class, which has no minimum).

Run: python -I fetch.py [--check]. The downloads go to $XDG_CACHE_HOME/physics3/ac-labels.
"""
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "ac-labels")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
DOCS = {
    "daikin-ftkf.pdf": ("https://hacspace.sfo3.digitaloceanspaces.com/pdfs/Daikin/OTERRA_FTXF_FTKF_RXF_RKF/"
                        "DAIKIN%20OTERRA%20R-32%20FTXF-FTKF%20AXVJU%20SERIES%20-%20ENGINEERING%20DATA.pdf",
                        "5bfc486c52f0bec3d2554225197947aa2ded0f2aa54e626586d5dc11c70eeceb"),
    "iso16358-1.pdf": ("https://cdn.standards.iteh.ai/samples/56467/90c463d2acea405e9eb3ee48f2d34b38/"
                       "ISO-16358-1-2013.pdf",
                       "8d67a9f6caefd12181665137d96e3418d8ba0dc2182d59475096a3cfa2a7c39f"),
    "eu626.pdf": ("https://www.energy-community.org/dam/jcr:d2ff43b5-12f1-4aef-bece-e7d71ca5b679/"
                  "Regulation_626_2011_EE.pdf",
                  "8469fb686aecbe7ef196f58482d5b2d0cd3d19510075812fb708abf1691aef17"),
}

# Daikin page 19, indoor 27 C DB / 19 C WB: outdoor C, TC kW, SHC kW, PI kW.
COOLING = [(10, 5.17, 3.50, 0.74), (20, 4.01, 3.00, 0.74), (25, 3.85, 2.93, 0.82), (30, 3.68, 2.86, 0.89),
           (32, 3.61, 2.84, 0.91), (35, 3.52, 2.80, 0.96), (40, 3.36, 2.73, 1.04), (46, 1.72, 1.65, 0.59),
           (48, 1.69, 1.64, 0.58)]
# Daikin page 23, indoor 21.1 C DB: outdoor C WB, TC kW, PI kW.
HEATING = [(-15, 1.63, 0.65), (-10, 1.98, 0.68), (-5, 2.47, 0.70), (0, 2.85, 0.92), (6.1, 3.96, 1.04),
           (10, 4.32, 1.07), (18, 4.95, 1.15)]
# ISO 16358-1:2013, Table 3: outdoor C, hours.
BINS = list(zip(range(21, 36), [100, 139, 165, 196, 210, 215, 210, 181, 150, 120, 75, 35, 11, 6, 4]))
# TCVN 7830:2021, Table 1: type, capacity range in W, lowest CSPF for levels 1 to 5.
TCVN = [("single package", 0, 12000, 2.80, 3.00, 3.20, 3.40, 3.60),
        ("split", 0, 4500, 3.10, 3.40, 3.60, 4.80, 5.20),
        ("split", 4500, 7000, 3.00, 3.20, 3.40, 4.60, 5.00),
        ("split", 7000, 12000, 2.80, 3.00, 3.20, 4.40, 4.80)]
# Regulation (EU) No 626/2011, Annex II, Table 1: class, lowest SEER, lowest SCOP (average climate).
EU = [("A+++", 8.50, 5.10), ("A++", 6.10, 4.60), ("A+", 5.60, 4.00), ("A", 5.10, 3.40), ("B", 4.60, 3.10),
      ("C", 4.10, 2.80), ("D", 3.60, 2.50), ("E", 3.10, 2.20), ("F", 2.60, 1.90), ("G", "", "")]


def write(name: str, head: str, rows: list[tuple]) -> str:
    text = head + "\n" + "".join(",".join(f"{v:g}" if isinstance(v, (int, float)) else v for v in r) + "\n"
                                 for r in rows)
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    with open(os.path.join(HERE, "extract", name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def check() -> None:
    os.makedirs(RAW, exist_ok=True)
    for name, (url, digest) in DOCS.items():
        path = os.path.join(RAW, name)
        if not os.path.exists(path):
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300) as r:
                data = r.read()
            with open(path, "wb") as f:
                f.write(data)
        with open(path, "rb") as f:
            got = hashlib.sha256(f.read()).hexdigest()
        print(f"{name}: {'same as read' if got == digest else 'changed since 29 December 2026'}")


def main() -> None:
    # The rated point and the season of the text.
    assert abs(COOLING[5][1] / COOLING[5][3] - 3.67) < 0.005
    assert sum(h for _, h in BINS) == 1817
    assert all(r[3:] == tuple(sorted(r[3:])) for r in TCVN)
    digests = {
        "extract/daikin-ftkf12a-cooling.csv": write("daikin-ftkf12a-cooling.csv",
                                                    "outdoor_C,total_kW,sensible_kW,power_kW", COOLING),
        "extract/daikin-ftxf12a-heating.csv": write("daikin-ftxf12a-heating.csv",
                                                    "outdoor_wb_C,capacity_kW,power_kW", HEATING),
        "extract/iso16358-bins.csv": write("iso16358-bins.csv", "outdoor_C,hours", BINS),
        "extract/tcvn7830-2021-levels.csv": write(
            "tcvn7830-2021-levels.csv", "type,capacity_min_W,capacity_max_W,level_1,level_2,level_3,level_4,level_5",
            TCVN),
        "extract/eu626-classes.csv": write("eu626-classes.csv", "class,seer_min,scop_min_average", EU),
    }
    sums = os.path.join(HERE, "SHA256SUMS")
    old = {}
    if os.path.exists(sums):
        for line in open(sums, encoding="utf-8"):
            if line.strip():
                h, name = line.split()
                old[name] = h
    for name, digest in digests.items():
        print(f"{name}: {'OK' if old.get(name) == digest else 'differs from SHA256SUMS'}")
    if "--check" in sys.argv[1:]:
        check()


if __name__ == "__main__":
    sys.exit(main())
