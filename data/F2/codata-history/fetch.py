"""Write the extract of the history of the recommended values of eight constants, and check it.

The extract has three tables and a summary.

codata.csv holds the recommended values of h, e, G, N_A, 1/alpha, m_e, R_inf and k of the CODATA adjustments of
1973, 1986, 1998, 2002, 2006, 2010, 2014, 2018 and 2022, with their standard uncertainties, and the Josephson and
von Klitzing constants K_J and R_K of 1998 to 2014. It adds the 1969 set of Taylor, Parker and Langenberg, which
came just before the first CODATA set, marked as not CODATA. The sources:
  1969  B. N. Taylor, W. H. Parker, D. N. Langenberg, Rev. Mod. Phys. 41, 375 (1969), Table XXXII, pp. 477-478
  1973  E. R. Cohen, B. N. Taylor, J. Phys. Chem. Ref. Data 2, 663 (1973), Table 33.1, pp. 717-719
  1986  E. R. Cohen, B. N. Taylor, Rev. Mod. Phys. 59, 1121 (1987), Table VI, p. 1139
  1998 to 2022  the NIST lists of all values, allascii_YYYY.txt (the line of each value is in the table), except
        e of 1998, 2002 and 2006, which these lists do not print: e is from Mohr and Taylor, Rev. Mod. Phys. 72,
        351 (2000), Table XXIV, p. 448; Rev. Mod. Phys. 77, 1 (2005), Table XXVI, p. 63; and Mohr, Taylor and Newell,
        arXiv:0801.0028v1 (the 2006 report, Rev. Mod. Phys. 80, 633 (2008)), Table 50, p. 95.
before.csv holds the recommended values of e, h and c before CODATA, as printed: Birge 1929 and 1941, DuMond and
Cohen 1953, Cohen, DuMond, Layton and Rollett 1955, the 1963 values (from two later prints), and Taylor, Parker and
Langenberg 1969. millikan.csv holds the oil-drop e of Millikan 1913 and 1917 and the X-ray e of Backlin 1928 (as
Birge 1929 prints it) and Bearden 1931.

conditions.json holds what the text will print, computed here and unrounded: the shift z = (new - old)/u_old of
each constant between successive adjustments with the ratio u_new/u_old, the list of all z, the counts of |z| above
1, 2 and 3, the distance of every value of h, e, G and c from the 2022 value in units of its own uncertainty, the 2022
values, the conventional K_J-90 and R_K-90 against the exact SI values K_J = 2e/h and R_K = h/e^2, and the findings of
Henrion and Fischhoff (1986) and Bailey (2017) with their pages.

All values were typed from the files in SOURCES, read on 2026-12-23; SOURCES keeps the SHA-256 sum of each file as
read. The NIST lists are plain text. The papers are PDFs: the NIST copies of the CODATA reports, and scans on the
Internet Archive of the older journals.

Run: python fetch.py                writes extract/ (three CSV files and conditions.json), then SHA256SUMS
     python fetch.py --check        checks the extract against SHA256SUMS and the tables here, and writes nothing
     python fetch.py --compare      downloads the NIST lists again and compares every value typed from them, and
                                    downloads the other files (not the three scans over 100 MB) to compare SHA-256
     python fetch.py --compare --all  the same, with the three large scans too
The script needs only the Python standard library.
"""
import csv
import hashlib
import io
import json
import math
import os
import re
import sys
import time
import urllib.request
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 50
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("codata.csv", "before.csv", "millikan.csv", "conditions.json")
READ_ON = "2026-12-23"
UA = "Mozilla/5.0 (data check)"

NIST_LIST = "https://physics.nist.gov/cuu/Constants/ArchiveASCII/allascii_{}.txt"
NIST_2022 = "https://physics.nist.gov/cuu/Constants/Table/allascii.txt"
LIST_URL = {y: NIST_LIST.format(y) for y in (1998, 2002, 2006, 2010, 2014, 2018)}
LIST_URL[2022] = NIST_2022
IA = "https://archive.org/download/"
RPP41 = (IA + "sim_reports-on-progress-in-physics_reports-on-progress-in-physics_1941_8/"
         "sim_reports-on-progress-in-physics_reports-on-progress-in-physics_1941_8.pdf")
RMP53 = (IA + "zrxf_reviews-of-modern-physics-vol.-25-ed.-by-s.-a.-goudsmit-j.-w.-buchta-1953-americ/"
         "Reviews%20of%20Modern%20Physics%20Vol.%2025%20%20Ed.%20by%20S.%20A.%20Goudsmit%2C%20J.%20W.%20Buchta"
         "%201953%20-%20American%20Instittute%20of%20Physics.pdf")
RMP55 = (IA + "ybfp_reviews-of-modern-physics-vol.-27-ed.-by-j.-w-buchta-r.-c-rehman-r.-f-chirsty-j./"
         "Reviews%20of%20Modern%20Physics%20Vol.%2027%20Ed.%20by%20J.%20W%20Buchta%2C%20R.C%20Rehman%2C%20R.%20F"
         "%20Chirsty%2C%20J.%20W.%20M.%20Dumond%201955%20-%20American%20Instittute%20of%20Physica.pdf")

# The files read on READ_ON and their SHA-256 sums
SOURCES = {
    LIST_URL[1998]: "847bee08b633b1f37be41c1c26bf7ddafc40b8d52e300515d49656d339c9523a",
    LIST_URL[2002]: "9e80262e7f665d5649078e63713d316397b0e0674ba794d7a318230978a62dda",
    LIST_URL[2006]: "4bd54de1b198718b9144a2d5de69b2f112a0ae2ff1dbdba15b349809df53ccf3",
    LIST_URL[2010]: "6c9eeedca8693cd2ed772d017c7bb07ba3436cc38143c45f6aa6c0afc0ccebb2",
    LIST_URL[2014]: "c0c95610c9e6f01ffe57cc2e64ebc43ccf4958507ca4e83f0d1bf56843d739e0",
    LIST_URL[2018]: "8c47c05db62c4d314a5244db51a47b4831616e55a8d357ced373a8620ff43be1",
    LIST_URL[2022]: "77fb90e66c40db3e6eb16630bc9c88e4c7c8beddbe5e71be406f2f26e3f67e67",
    "https://physics.nist.gov/cuu/pdf/1969RMP.pdf":
        "6bad423013467ba531cf95fc9fff57ecdd4b5f8bb8c7a82968263696b1601a74",
    "https://physics.nist.gov/cuu/pdf/1973JPCRD.pdf":
        "c2f646c2a2bc8ff2c655388a069edd3e7cf1ae2502d479fcb0965eb18da68b17",
    "https://physics.nist.gov/cuu/pdf/1986RMP.pdf":
        "58b6515681240cb231964d3a618d7e6266db702b2d983f6bc95035577333d633",
    "https://physics.nist.gov/cuu/pdf/CODATA_RMP2000.pdf":
        "85b46e0dd87367fdea362e01b3591329407d4085f1fe7528f9d5e612b71d4933",
    "https://physics.nist.gov/cuu/pdf/CODATA_RMP2005.pdf":
        "1e14432a762b7b024f885972da778ebeba90f77523a4b35af1c6e7824f3027cd",
    "https://arxiv.org/pdf/0801.0028":
        "be9867ded8af495ce244a411926bc9168e0d1e669bc893241c9ad7998093370e",
    "https://physics.nist.gov/cuu/pdf/RevModPhysCODATA2010.pdf":
        "d9574553442b05a7d125189f4e8e1502e6edb6ee09f71c8ac2a11fbd7ca2386c",
    "https://physics.nist.gov/cuu/pdf/CODATA_RMP2016.pdf":
        "de8757458e8e439a87b2087a775b7d7de43144619aaa8e495b9e40afce91fbd0",
    IA + "recommendedunitp253unse/recommendedunitp253unse.pdf":
        "237af388ab440f15b3da2865159daf71d8f93655b14b544d24489c77376fd777",
    IA + "physicalreviewsu0000ahco/physicalreviewsu0000ahco.pdf":
        "440d990b6ab6f35c6218db7e831010450511499a7bf6fd67844ae3ec454bfe1a",
    RPP41: "9d509360d3c8debdde5f5b9027dc78fa865a97e0b50790f08ff5d53e067ecde2",
    RMP53: "d90e7de65a1d55a53b90f9aa61c78b9f3c3dc39c8bdf26045f342154a3762932",
    RMP55: "40bff9d18e323807a885da12ffe993f26519e9d3ffd57760b4a29ce6d6f12f4e",
    IA + "sim_physical-review_1913-08_2_2/sim_physical-review_1913-08_2_2.pdf":
        "0c028237ea484633ba13f44d2c900e18fbdbbca309f01c1f07f8afd4a5970bc9",
    IA + "jstor-83663/83663.pdf":
        "c2ebaeafe57422dbd723d3dff2a60a4d5b8afd4772db3fd62d2486901128e0e9",
    IA + "sim_physical-review_1931-05-15_37_10/sim_physical-review_1931-05-15_37_10.pdf":
        "944b7a7a7d2208420558268e6580d558f9e285e93c26b288268dc518ca93f4aa",
    "https://www.bipm.org/documents/20126/41483022/SI-Brochure-9-EN.pdf":
        "5442eea2c680caf77a9d96879205a97f57c7c270b98a0bd0126c18fefe47e02c",
    "https://gwern.net/doc/statistics/bias/1986-henrion.pdf":
        "82c493a6a3e396ac7b47fd7343f2bfcbb75fe7d021329f69be06a2146cac07d6",
    "https://arxiv.org/pdf/1612.00778v2":
        "8d790be218680529c584912c1eb0f6d1dbab76a827348d8a6cbbe2e19333741e",
    "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5319323/fullTextXML":
        "c08e3cb577b139918380bacb0e2c5e0494ce703bbeae781004efa9d243cad4dd",
}
LARGE = (RPP41, RMP53, RMP55)  # scans over 100 MB

# What each ref key stands for, and which file it was read in
REFS = {
    "taylor1969": ("B. N. Taylor, W. H. Parker, D. N. Langenberg, Rev. Mod. Phys. 41, 375 (1969)",
                   "https://physics.nist.gov/cuu/pdf/1969RMP.pdf"),
    "cohen1973": ("E. R. Cohen, B. N. Taylor, J. Phys. Chem. Ref. Data 2, 663 (1973)",
                  "https://physics.nist.gov/cuu/pdf/1973JPCRD.pdf"),
    "cohen1987": ("E. R. Cohen, B. N. Taylor, Rev. Mod. Phys. 59, 1121 (1987)",
                  "https://physics.nist.gov/cuu/pdf/1986RMP.pdf"),
    "mohr2000": ("P. J. Mohr, B. N. Taylor, Rev. Mod. Phys. 72, 351 (2000)",
                 "https://physics.nist.gov/cuu/pdf/CODATA_RMP2000.pdf"),
    "mohr2005": ("P. J. Mohr, B. N. Taylor, Rev. Mod. Phys. 77, 1 (2005)",
                 "https://physics.nist.gov/cuu/pdf/CODATA_RMP2005.pdf"),
    "mohr2008": ("P. J. Mohr, B. N. Taylor, D. B. Newell, Rev. Mod. Phys. 80, 633 (2008); read as arXiv:0801.0028v1",
                 "https://arxiv.org/pdf/0801.0028"),
    "mohr2012": ("P. J. Mohr, B. N. Taylor, D. B. Newell, Rev. Mod. Phys. 84, 1527 (2012)", LIST_URL[2010]),
    "mohr2016": ("P. J. Mohr, D. B. Newell, B. N. Taylor, Rev. Mod. Phys. 88, 035009 (2016)", LIST_URL[2014]),
    "tiesinga2021": ("E. Tiesinga, P. J. Mohr, D. B. Newell, B. N. Taylor, Rev. Mod. Phys. 93, 025010 (2021)",
                     LIST_URL[2018]),
    "mohr2025": ("P. J. Mohr, D. B. Newell, B. N. Taylor, E. Tiesinga, Rev. Mod. Phys. 97, 025002 (2025)",
                 LIST_URL[2022]),
    "birge1929": ("R. T. Birge, Rev. Mod. Phys. 1, 1 (1929)",
                  IA + "physicalreviewsu0000ahco/physicalreviewsu0000ahco.pdf"),
    "birge1941": ("R. T. Birge, Rep. Prog. Phys. 8, 90 (1941)", RPP41),
    "dumond1953": ("J. W. M. DuMond, E. R. Cohen, Rev. Mod. Phys. 25, 691 (1953)", RMP53),
    "cohen1955": ("E. R. Cohen, J. W. M. DuMond, T. W. Layton, J. S. Rollett, Rev. Mod. Phys. 27, 363 (1955)",
                  RMP55),
    "nbs1969": ("NBS Miscellaneous Publication 253, card 2, General physical constants recommended by NAS-NRC, "
                "revised May 1969", IA + "recommendedunitp253unse/recommendedunitp253unse.pdf"),
    "millikan1913": ("R. A. Millikan, Phys. Rev. 2, 109 (1913)",
                     IA + "sim_physical-review_1913-08_2_2/sim_physical-review_1913-08_2_2.pdf"),
    "millikan1917": ("R. A. Millikan, Proc. Natl. Acad. Sci. 3, 231 (1917)", IA + "jstor-83663/83663.pdf"),
    "bearden1931": ("J. A. Bearden, Phys. Rev. 37, 1210 (1931)",
                    IA + "sim_physical-review_1931-05-15_37_10/sim_physical-review_1931-05-15_37_10.pdf"),
    "bipm2019": ("BIPM, The International System of Units (SI), 9th edition, read in its V4.01 of June 2026",
                 "https://www.bipm.org/documents/20126/41483022/SI-Brochure-9-EN.pdf"),
    "henrion1986": ("M. Henrion, B. Fischhoff, Am. J. Phys. 54, 791 (1986)",
                    "https://gwern.net/doc/statistics/bias/1986-henrion.pdf"),
    "bailey2017": ("D. C. Bailey, R. Soc. Open Sci. 4, 160600 (2017); pages are those of arXiv:1612.00778v2",
                   "https://arxiv.org/pdf/1612.00778v2"),
}

CONSTANTS = [
    ("h", "Planck constant", "J s"),
    ("e", "elementary charge", "C"),
    ("G", "Newtonian constant of gravitation", "m^3 kg^-1 s^-2"),
    ("N_A", "Avogadro constant", "mol^-1"),
    ("alpha_inv", "inverse fine-structure constant", "1"),
    ("m_e", "electron mass", "kg"),
    ("R_inf", "Rydberg constant", "m^-1"),
    ("k", "Boltzmann constant", "J K^-1"),
]
DERIVED = [("K_J", "Josephson constant", "Hz V^-1"), ("R_K", "von Klitzing constant", "ohm")]
NAME = {s: n for s, n, _ in CONSTANTS + DERIVED}
UNIT = {s: u for s, _, u in CONSTANTS + DERIVED}
YEARS = (1973, 1986, 1998, 2002, 2006, 2010, 2014, 2018, 2022)
ADJ = {1969: "Taylor, Parker and Langenberg 1969 (not CODATA)", 1973: "CODATA 1973", 1986: "CODATA 1986"}
ADJ.update({y: f"CODATA {y}" for y in YEARS[2:]})
LIST_REF = {1998: "mohr2000", 2002: "mohr2005", 2006: "mohr2008", 2010: "mohr2012", 2014: "mohr2016",
            2018: "tiesinga2021", 2022: "mohr2025"}

# The recommended values: (year, symbol, value as printed in the concise form, or the exact value, power of ten,
# unit as printed, exact, source key, where it is printed). A number as the last item is the line of the NIST list.
X = "exact"
TABLE = [
    (1969, "h", "6.626196(50)", -34, "J sec", "", "taylor1969", "Table XXXII, p. 477"),
    (1969, "e", "1.6021917(70)", -19, "C", "", "taylor1969", "Table XXXII, p. 477"),
    (1969, "G", "6.6732(31)", -11, "N m^2 kg^-2", "", "taylor1969", "Table XXXII, p. 478"),
    (1969, "N_A", "6.022169(40)", 23, "mole^-1", "", "taylor1969",
     "Table XXXII, p. 477 (cgs column; the SI column prints 10^26 kmole^-1)"),
    (1969, "alpha_inv", "137.03602(21)", 0, "", "", "taylor1969", "Table XXXII, p. 477"),
    (1969, "m_e", "9.109558(54)", -31, "kg", "", "taylor1969", "Table XXXII, p. 477"),
    (1969, "R_inf", "1.09737312(11)", 7, "m^-1", "", "taylor1969", "Table XXXII, p. 477"),
    (1969, "k", "1.380622(59)", -23, "J K^-1", "", "taylor1969", "Table XXXII, p. 478"),
    (1973, "h", "6.626176(36)", -34, "J s", "", "cohen1973", "Table 33.1, p. 718"),
    (1973, "e", "1.6021892(46)", -19, "C", "", "cohen1973", "Table 33.1, p. 718"),
    (1973, "G", "6.6720(41)", -11, "m^3 s^-2 kg^-1", "", "cohen1973", "Table 33.1, p. 719"),
    (1973, "N_A", "6.022045(31)", 23, "mol^-1", "", "cohen1973", "Table 33.1, p. 718"),
    (1973, "alpha_inv", "137.03604(11)", 0, "", "", "cohen1973", "Table 33.1, p. 717"),
    (1973, "m_e", "9.109534(47)", -31, "kg", "", "cohen1973", "Table 33.1, p. 718"),
    (1973, "R_inf", "1.097373177(83)", 7, "m^-1", "", "cohen1973", "Table 33.1, p. 718"),
    (1973, "k", "1.380662(44)", -23, "J K^-1", "", "cohen1973", "Table 33.1, p. 719"),
    (1986, "h", "6.626 075 5(40)", -34, "J s", "", "cohen1987", "Table VI, p. 1139"),
    (1986, "e", "1.602 177 33(49)", -19, "C", "", "cohen1987", "Table VI, p. 1139"),
    (1986, "G", "6.672 59(85)", -11, "m^3 kg^-1 s^-2", "", "cohen1987", "Table VI, p. 1139"),
    (1986, "N_A", "6.022 136 7(36)", 23, "mol^-1", "", "cohen1987", "Table VI, p. 1139"),
    (1986, "alpha_inv", "137.035 989 5(61)", 0, "", "", "cohen1987", "Table VI, p. 1139"),
    (1986, "m_e", "9.109 389 7(54)", -31, "kg", "", "cohen1987", "Table VI, p. 1139"),
    (1986, "R_inf", "10 973 731.534(13)", 0, "m^-1", "", "cohen1987", "Table VI, p. 1139"),
    (1986, "k", "1.380 658(12)", -23, "J K^-1", "", "cohen1987", "Table VI, p. 1139"),
    (1998, "h", "6.626 068 76(52)", -34, "J s", "", "mohr2000", 246),
    (1998, "e", "1.602 176 462(63)", -19, "C", "", "mohr2000", "Table XXIV, p. 448 (also Table XXIII, p. 447)"),
    (1998, "G", "6.673(10)", -11, "m^3 kg^{-1} s^{-2}", "", "mohr2000", 239),
    (1998, "N_A", "6.022 141 99(47)", 23, "mol^{-1}", "", "mohr2000", 51),
    (1998, "alpha_inv", "137.035 999 76(50)", 0, "", "", "mohr2000", 147),
    (1998, "m_e", "9.109 381 88(72)", -31, "kg", "", "mohr2000", 92),
    (1998, "R_inf", "10 973 731.568 549(83)", 0, "m^{-1}", "", "mohr2000", 275),
    (1998, "k", "1.380 6503(24)", -23, "J K^{-1}", "", "mohr2000", 58),
    (1998, "K_J", "483 597.898(19)", 9, "Hz V^{-1}", "", "mohr2000", 156),
    (1998, "R_K", "25 812.807 572(95)", 0, "Ohm", "", "mohr2000", 311),
    (2002, "h", "6.626 0693(11)", -34, "J s", "", "mohr2005", 247),
    (2002, "e", "1.602 176 53(14)", -19, "C", "", "mohr2005", "Table XXVI, p. 63 (also Table XXV, p. 62)"),
    (2002, "G", "6.6742(10)", -11, "m^3 kg^{-1} s^{-2}", "", "mohr2005", 240),
    (2002, "N_A", "6.022 1415(10)", 23, "mol^{-1}", "", "mohr2005", 51),
    (2002, "alpha_inv", "137.035 999 11(46)", 0, "", "", "mohr2005", 148),
    (2002, "m_e", "9.109 3826(16)", -31, "kg", "", "mohr2005", 93),
    (2002, "R_inf", "10 973 731.568 525(73)", 0, "m^{-1}", "", "mohr2005", 279),
    (2002, "k", "1.380 6504(24)", -23, "J K^{-1}", "", "mohr2005", 58),
    (2002, "K_J", "483 597.879(41)", 9, "Hz V^{-1}", "", "mohr2005", 157),
    (2002, "R_K", "25 812.807 449(86)", 0, "Ohm", "", "mohr2005", 315),
    (2006, "h", "6.626 068 96(33)", -34, "J s", "", "mohr2008", 248),
    (2006, "e", "1.602 176 487(40)", -19, "C", "", "mohr2008",
     "arXiv:0801.0028v1, Table 50, p. 95 (also Table 49, p. 94)"),
    (2006, "G", "6.674 28(67)", -11, "m^3 kg^{-1} s^{-2}", "", "mohr2008", 241),
    (2006, "N_A", "6.022 141 79(30)", 23, "mol^{-1}", "", "mohr2008", 51),
    (2006, "alpha_inv", "137.035 999 679(94)", 0, "", "", "mohr2008", 149),
    (2006, "m_e", "9.109 382 15(45)", -31, "kg", "", "mohr2008", 94),
    (2006, "R_inf", "10 973 731.568 527(73)", 0, "m^{-1}", "", "mohr2008", 281),
    (2006, "k", "1.380 6504(24)", -23, "J K^{-1}", "", "mohr2008", 58),
    (2006, "K_J", "483 597.891(12)", 9, "Hz V^{-1}", "", "mohr2008", 158),
    (2006, "R_K", "25 812.807 557(18)", 0, "Ohm", "", "mohr2008", 331),
    (2010, "h", "6.626 069 57(29)", -34, "J s", "", "mohr2012", 261),
    (2010, "e", "1.602 176 565(35)", -19, "C", "", "mohr2012", 123),
    (2010, "G", "6.673 84(80)", -11, "m^3 kg^-1 s^-2", "", "mohr2012", 254),
    (2010, "N_A", "6.022 141 29(27)", 23, "mol^-1", "", "mohr2012", 53),
    (2010, "alpha_inv", "137.035 999 074(44)", 0, "", "", "mohr2012", 158),
    (2010, "m_e", "9.109 382 91(40)", -31, "kg", "", "mohr2012", 99),
    (2010, "R_inf", "10 973 731.568 539(55)", 0, "m^-1", "", "mohr2012", 294),
    (2010, "k", "1.380 6488(13)", -23, "J K^-1", "", "mohr2012", 60),
    (2010, "K_J", "483 597.870(11)", 9, "Hz V^-1", "", "mohr2012", 167),
    (2010, "R_K", "25 812.807 4434(84)", 0, "ohm", "", "mohr2012", 342),
    (2014, "h", "6.626 070 040(81)", -34, "J s", "", "mohr2016", 261),
    (2014, "e", "1.602 176 6208(98)", -19, "C", "", "mohr2016", 123),
    (2014, "G", "6.674 08(31)", -11, "m^3 kg^-1 s^-2", "", "mohr2016", 254),
    (2014, "N_A", "6.022 140 857(74)", 23, "mol^-1", "", "mohr2016", 53),
    (2014, "alpha_inv", "137.035 999 139(31)", 0, "", "", "mohr2016", 158),
    (2014, "m_e", "9.109 383 56(11)", -31, "kg", "", "mohr2016", 99),
    (2014, "R_inf", "10 973 731.568 508(65)", 0, "m^-1", "", "mohr2016", 294),
    (2014, "k", "1.380 648 52(79)", -23, "J K^-1", "", "mohr2016", 60),
    (2014, "K_J", "483 597.8525(30)", 9, "Hz V^-1", "", "mohr2016", 167),
    (2014, "R_K", "25 812.807 4555(59)", 0, "ohm", "", "mohr2016", 342),
    (2018, "h", "6.626 070 15", -34, "J Hz^-1", X, "tiesinga2021", 270),
    (2018, "e", "1.602 176 634", -19, "C", X, "tiesinga2021", 131),
    (2018, "G", "6.674 30(15)", -11, "m^3 kg^-1 s^-2", "", "tiesinga2021", 263),
    (2018, "N_A", "6.022 140 76", 23, "mol^-1", X, "tiesinga2021", 54),
    (2018, "alpha_inv", "137.035 999 084(21)", 0, "", "", "tiesinga2021", 168),
    (2018, "m_e", "9.109 383 7015(28)", -31, "kg", "", "tiesinga2021", 106),
    (2018, "R_inf", "10 973 731.568 160(21)", 0, "m^-1", "", "tiesinga2021", 308),
    (2018, "k", "1.380 649", -23, "J K^-1", X, "tiesinga2021", 61),
    (2022, "h", "6.626 070 15", -34, "J Hz^-1", X, "mohr2025", 271),
    (2022, "e", "1.602 176 634", -19, "C", X, "mohr2025", 132),
    (2022, "G", "6.674 30(15)", -11, "m^3 kg^-1 s^-2", "", "mohr2025", 264),
    (2022, "N_A", "6.022 140 76", 23, "mol^-1", X, "mohr2025", 55),
    (2022, "alpha_inv", "137.035 999 177(21)", 0, "", "", "mohr2025", 169),
    (2022, "m_e", "9.109 383 7139(28)", -31, "kg", "", "mohr2025", 107),
    (2022, "R_inf", "10 973 731.568 157(12)", 0, "m^-1", "", "mohr2025", 309),
    (2022, "k", "1.380 649", -23, "J K^-1", X, "mohr2025", 62),
]
# The NIST lists of 1998, 2002 and 2006 have no line for e; their line "electron volt" (in J) has the same digits
EV_LINE = {1998: (100, "1.602 176 462(63)"), 2002: (101, "1.602 176 53(14)"), 2006: (102, "1.602 176 487(40)")}
# The 2002 report prints k = 1.380 6505(24) x 10^-23 J/K (Table XXV, p. 62; Table XXVIII, p. 68); the NIST list
# of 2002 prints 1.380 6504(24). The table keeps the list; conditions.json notes both.
K_2002_REPORT = "1.380 6505(24)"

# The speed of light, exact since 1983 (NIST list 2022, line 330)
C_2022 = ("299 792 458", 330)

# Before CODATA: (source key, values as of, symbol, quantity as printed, value as printed, uncertainty as printed,
# power of ten, unit as printed, kind of uncertainty, where printed, note). A digit after "_" is printed as a
# subscript (a guard digit) in Birge 1941.
PE = "probable error"
BEFORE = [
    ("birge1929", "1929-01-01", "c", "c", "2.99796", "0.00004", 10, "cm sec^-1", PE, "Table a, p. 59", ""),
    ("birge1929", "1929-01-01", "e", "e", "4.770", "0.005", -10, "abs-es-units", PE, "Table a, p. 59", ""),
    ("birge1929", "1929-01-01", "h", "h", "6.547", "0.008", -27, "erg sec", PE, "Table a, p. 59", ""),
    ("birge1941", "1941-08", "c", "c", "2.99776", "0.00004", 10, "cm sec^-1", PE, "Table a, p. 126", ""),
    ("birge1941", "1941-08", "e", "e = F/N_0", "1.60203_3", "0.00034", -20, "abs-e.m.u.", PE, "Table a, p. 127",
     "e in electromagnetic units"),
    ("birge1941", "1941-08", "e", "e' = ec", "4.8025_1", "0.0010", -10, "abs-e.s.u.", PE, "Table a, p. 127",
     "e in electrostatic units"),
    ("birge1941", "1941-08", "h", "h", "6.624_2", "0.002_4", -27, "erg sec", PE, "Table c, p. 129", ""),
    ("dumond1953", "1952", "c", "c", "299792.9", "0.8", 0, "km sec^-1",
     "standard error by external consistency", "Sec. II, adjusted output values, p. 706", ""),
    ("dumond1953", "1952", "e", "e", "4.80288", "0.00021", -10, "esu",
     "standard error by external consistency", "Sec. II, adjusted output values, p. 706", ""),
    ("dumond1953", "1952", "e", "e' = e/c", "1.60207", "0.00007", -20, "emu",
     "standard error by external consistency", "Sec. II, adjusted output values, p. 706", ""),
    ("dumond1953", "1952", "h", "h", "6.6252", "0.0005", -27, "erg sec",
     "standard error by external consistency", "Sec. II, adjusted output values, p. 706", ""),
    ("cohen1955", "1955", "c", "c", "299793.0", "0.3", 0, "km sec^-1", "standard error",
     "Table XII, auxiliary constants, p. 377", "an input constant of the adjustment, not an output"),
    ("cohen1955", "1955", "e", "e", "4.80286", "0.00009", -10, "esu", "standard error", "Table XIII, p. 378", ""),
    ("cohen1955", "1955", "e", "e' = e/c", "1.60206", "0.00003", -20, "emu", "standard error",
     "Table XIII, p. 378", ""),
    ("cohen1955", "1955", "h", "h", "6.62517", "0.00023", -27, "erg sec", "standard error", "Table XIII, p. 378", ""),
    ("taylor1969", "1963", "e", "e", "1.60210(2)", "", -19, "C", "error in ppm (12 ppm); kind not stated in the table",
     "Table XXXVI, p. 480", "the 1963 adjustment of Cohen and DuMond (1965) as Taylor et al. print it; "
     "Cohen and Taylor (1973), Table 34.2, p. 724, print the same"),
    ("taylor1969", "1963", "h", "h", "6.62559(16)", "", -34, "J sec",
     "error in ppm (24 ppm); kind not stated in the table", "Table XXXVI, p. 480",
     "the 1963 adjustment of Cohen and DuMond (1965) as Taylor et al. print it; "
     "Cohen and Taylor (1973), Table 34.2, p. 724, print the same"),
    ("nbs1969", "1963", "c", "c", "2.997925", "3", 8, "m s^-1", "estimated error limit, 3 standard deviations",
     "card 2 (PDF page 2)", "the error limit applies to the last digits"),
    ("nbs1969", "1963", "e", "e", "1.60210", "7", -19, "C", "estimated error limit, 3 standard deviations",
     "card 2 (PDF page 2)", "the error limit applies to the last digits"),
    ("nbs1969", "1963", "e", "e", "4.80298", "20", -10, "esu", "estimated error limit, 3 standard deviations",
     "card 2 (PDF page 2)", "the error limit applies to the last digits"),
    ("nbs1969", "1963", "h", "h", "6.6256", "5", -34, "J s", "estimated error limit, 3 standard deviations",
     "card 2 (PDF page 2)", "the error limit applies to the last digits"),
    ("taylor1969", "1969", "c", "c", "2.9979250(10)", "", 8, "m sec^-1",
     "one standard deviation, internal consistency", "Table XXXII, p. 477", ""),
    ("taylor1969", "1969", "e", "e", "1.6021917(70)", "", -19, "C",
     "one standard deviation, internal consistency", "Table XXXII, p. 477", ""),
    ("taylor1969", "1969", "e", "e", "4.803250(21)", "", -10, "esu",
     "one standard deviation, internal consistency", "Table XXXII, p. 477", ""),
    ("taylor1969", "1969", "h", "h", "6.626196(50)", "", -34, "J sec",
     "one standard deviation, internal consistency", "Table XXXII, p. 477", ""),
]

# Oil-drop and X-ray e: (source key, year, method, value as printed, uncertainty as printed, power, unit as printed,
# kind of uncertainty, where printed, note)
MILLIKAN = [
    ("millikan1913", 1913, "oil drop", "4.774", ".009", -10, "electrostatic units",
     "estimated limit of uncertainty, not a probable error (p. 143)", "p. 140 and Table XXI, p. 143",
     "p. 140: the uncertainty is the square root of the sum of the squares of four uncertainties, 2 parts in 1000"),
    ("millikan1917", 1917, "oil drop", "4.774", "0.005", -10, "(no unit printed; electrostatic units)",
     "estimated uncertainty, no more than 1 part in 1000 (p. 235)", "p. 235 and the summary table, p. 236",
     "p. 233: the probable error of the mean of the 25 drops, by least squares, is 1 part in 4000"),
    ("birge1929", 1928, "X-ray (Backlin, Uppsala dissertation 1928, as Birge prints it)", "4.793", "0.015", -10,
     "abs. es units", "the mean error of a single observation, which Backlin seems to take as a limit of error "
     "(Birge, pp. 41-42)", "Birge 1929, p. 41", "Backlin's own result; Birge recomputes e = 4.794 ± 0.015 (p. 41)"),
    ("birge1929", 1928, "X-ray (Backlin 1928, recomputed by Birge)", "4.794", "0.024", -10, "abs. es units",
     "limit of error (straight sum of the limits), as Birge recomputes it", "Birge 1929, p. 42",
     "Birge: the probable error is then not over 0.006; he rejects the value (p. 42)"),
    ("bearden1931", 1931, "X-ray (ruled grating wavelengths and calcite)", "4.806", "0.003", -10, "e.s.u.",
     "not stated", "p. 1229", "Bearden calls his N and e entirely too high and points to the mosaic structure "
     "of the crystals (p. 1229)"),
]

# Conversions to SI. 1 C = 2 997 924 580 esu exactly (10 times the numerical value of c in m/s).
ESU = Decimal(2997924580)
TO_SI = {
    "cm sec^-1": (Decimal("0.01"), "m s^-1"), "km sec^-1": (Decimal(1000), "m s^-1"),
    "m s^-1": (Decimal(1), "m s^-1"), "m sec^-1": (Decimal(1), "m s^-1"),
    "abs-es-units": (1 / ESU, "C"), "abs-e.s.u.": (1 / ESU, "C"), "esu": (1 / ESU, "C"),
    "abs. es units": (1 / ESU, "C"), "e.s.u.": (1 / ESU, "C"), "electrostatic units": (1 / ESU, "C"),
    "(no unit printed; electrostatic units)": (1 / ESU, "C"),
    "abs-e.m.u.": (Decimal(10), "C"), "emu": (Decimal(10), "C"),
    "C": (Decimal(1), "C"), "erg sec": (Decimal("1e-7"), "J s"), "J sec": (Decimal(1), "J s"),
    "J s": (Decimal(1), "J s"),
}
PE_FACTOR = Decimal("0.6745")

# CIPM 1988, Recommendations 1 and 2, as the SI Brochure (9th edition, V4.01) prints them, Appendix 1
K_J_90 = ("483 597.9", "GHz/V", "CIPM 1988, Recommendation 1; SI Brochure, Appendix 1, p. 174; NIST list 2022, "
          "line 74, prints 483 597.9 e9 Hz V^-1 (exact)")
R_K_90 = ("25 812.807", "ohm", "CIPM 1988, Recommendation 2; SI Brochure, Appendix 1, pp. 174-175; NIST list 2022, "
          "line 77, prints 25 812.807 ohm (exact)")

# Henrion and Fischhoff (1986), Am. J. Phys. 54, 791-798, and Bailey (2017), as read
LITERATURE = {
    "henrion1986": {
        "ref": "M. Henrion and B. Fischhoff, Assessing uncertainty in physical constants, Am. J. Phys. 54, 791-798 "
               "(1986), doi:10.1119/1.14447",
        "findings": [
            {"page": 793, "text": "Fig. 1 shows the measurements of c from 1875 to 1958; the error bars are "
                                  "standard errors, taken as 1.48 times the probable error (the notes, p. 797, say "
                                  "the same factor 1.48 for every probable error)."},
            {"page": 794, "text": "Table I, calibration of uncertainty. Columns: number of values, Birge ratio "
                                  "R_B, interquartile index (expected 50%), surprise index (expected 2%). "
                                  "c 1875-1941: 13, 1.47, 23%, 8%. c 1947-1958: 14, 1.32, 57%, 14%. "
                                  "c 1875-1958: 27, 1.42, 41%, 11%. G 1798-1983: 14, 1.38, 41%, 29%. "
                                  "Recommended values 1928-1973: 40, 7.42, 22%, 57%."},
            {"page": 794, "text": "Birge in 1941 thought c had settled down; nine years later the recommended value "
                                  "had shifted by 2.4 of his 1941 standard deviations, and the 1950 value was in "
                                  "turn replaced by a value different by over 2 of its standard deviations."},
            {"page": 794, "text": "The 306 particle lifetimes and masses from the Particle Data Group have a Birge "
                                  "ratio of 1.24 and a surprise index of 6%."},
            {"page": 795, "text": "The 1963 to 1969 shift was three to five 1963 standard deviations for all five "
                                  "constants of Fig. 3. For eight reviews from 1929 to 1969, with residuals against "
                                  "the 1973 values, the surprise index is 57%: the later values would have "
                                  "surprised the earlier reviewers in more than half the cases."},
            {"page": 796, "text": "Millikan's notebooks: of 107 oil drops he observed, he left out 49 that seemed "
                                  "discrepant; this changed e little but raised the apparent precision."},
            {"page": 796, "text": "A preexisting recommended value can lead workers to discard or adjust "
                                  "unexpected results, which explains what Franklin called the bandwagon effect, "
                                  "the clustering of the measurements of c around particular values in different "
                                  "periods. The Birge ratio of the precise measurements of 1/alpha is 2.95."},
            {"page": 796, "text": "Remedies proposed: referees could judge an experiment blind, before they know "
                                  "its outcome; workers could ask how their estimate might be off by four standard "
                                  "deviations; and the uncertainty could be built up source by source."},
        ],
    },
    "bailey2017": {
        "ref": "D. C. Bailey, Not normal: the uncertainties of scientific measurements, R. Soc. Open Sci. 4, 160600 "
               "(2017), doi:10.1098/rsos.160600; pages of arXiv:1612.00778v2",
        "findings": [
            {"page": 1, "text": "The study covers 41000 measurements of 3200 quantities from medicine, nuclear and "
                                "particle physics, and interlaboratory comparisons."},
            {"page": 3, "text": "Eq. (1): for two measurements of the same quantity, z_ij = |x_i - x_j| / "
                                "sqrt(u_i^2 + u_j^2)."},
            {"page": 5, "text": "The constants data set has 7 quantities, 320 measurements and 9098 pairs: the "
                                "Avogadro number, the fine-structure constant, the Planck constant, G, the deuteron "
                                "binding energy, the Rydberg constant and c (before it was defined)."},
            {"page": 5, "text": "Table I, chance of a disagreement larger than z = 1, 2, 3, 5, 10: constants 0.42, "
                                "0.22, 0.14, 0.078, 0.029; Normal 0.32, 0.046, 0.0027, 5.7e-7, 1.5e-23. The z that "
                                "bounds 95% is 7.2 for the constants and 1.96 for the Normal."},
            {"page": 6, "text": "Table II, Student t fit: constants nu = 1.81 ± 0.15, sigma = 0.89 ± 0.06."},
            {"page": 9, "text": "Table IV: constants nu = 1.8 ± 0.2, sigma = 0.89 ± 0.06 (7 quantities, 320 "
                                "measurements, 9098 pairs); without G nu = 3.2 ± 0.5, sigma = 0.99 ± 0.11 "
                                "(6, 231, 5182)."},
            {"page": 11, "text": "A 6.5 sigma difference between the CODATA 2006 and 2010 values of the "
                                 "fine-structure constant came from a mistake in some eighth-order terms of the "
                                 "theory of the electron magnetic moment anomaly. A PTB value of G differed by 50 "
                                 "sigma, and the cause took 8 years to find."},
        ],
    },
}


# ---------------------------------------------------------------------------------------------------------------

def parse_concise(text):
    """'6.626 068 76(52)' -> (value, standard uncertainty) as Decimals; an exact value has uncertainty 0."""
    m = re.fullmatch(r"([0-9 .]+)\(([0-9]+)\)", text)
    if not m:
        return Decimal(text.replace(" ", "")), Decimal(0)
    digits = m.group(1).replace(" ", "")
    decimals = len(digits.split(".")[1]) if "." in digits else 0
    return Decimal(digits), Decimal(m.group(2)).scaleb(-decimals)


def num(text):
    return Decimal(text.replace(" ", "").replace("_", ""))


def last_digits(value_text, digits_text):
    """The NBS card prints the error limit in units of the last digits of the value."""
    v = value_text.replace(" ", "")
    decimals = len(v.split(".")[1]) if "." in v else 0
    return Decimal(digits_text).scaleb(-decimals)


def fmt(d):
    return "0" if d == 0 else format(d, "e")


def fmtc(d, sig):
    """A computed number: exact if it has at most sig digits, else rounded to sig significant digits."""
    if d == 0:
        return "0"
    if len(d.normalize().as_tuple().digits) <= sig:
        return fmt(d)
    return format(d, f".{sig - 1}e")


def codata_rows():
    rows = []
    for year, sym, printed, power, unit_p, exact, key, where in TABLE:
        v, u = parse_concise(printed)
        rows.append(dict(year=year, sym=sym, printed=printed, power=power, unit_printed=unit_p,
                         exact=exact == X, value=v.scaleb(power), u=u.scaleb(power), key=key,
                         where=(f"NIST list allascii_{year}.txt, line {where}" if isinstance(where, int) else where)))
    return rows


def value_of(year, sym):
    for r in codata_rows():
        if r["year"] == year and r["sym"] == sym:
            return r
    return None


def before_rows():
    rows = []
    for key, asof, sym, qty, printed, unc, power, unit_p, kind, where, note in BEFORE:
        if "(" in printed:
            v, u = parse_concise(printed)
        elif key == "nbs1969":
            v, u = num(printed), last_digits(printed, unc)
        else:
            v, u = num(printed), num(unc)
        if kind == PE:
            us, rule = u / PE_FACTOR, "probable error / 0.6745"
        elif kind.startswith("estimated error limit, 3"):
            us, rule = u / 3, "error limit / 3"
        else:
            us, rule = u, "as stated"
        f, unit_si = TO_SI[unit_p]
        rows.append(dict(key=key, asof=asof, sym=sym, qty=qty, printed=printed, unc=unc, power=power,
                         unit_printed=unit_p, kind=kind, value=v.scaleb(power), u=u.scaleb(power),
                         u_std=us.scaleb(power), rule=rule, value_si=v.scaleb(power) * f, u_std_si=us.scaleb(power) * f,
                         unit_si=unit_si, where=where, note=note))
    return rows


def millikan_rows():
    rows = []
    for key, year, method, printed, unc, power, unit_p, kind, where, note in MILLIKAN:
        v, u = num(printed), num(unc)
        f, unit_si = TO_SI[unit_p]
        rows.append(dict(key=key, year=year, method=method, printed=printed, unc=unc, power=power,
                         unit_printed=unit_p, kind=kind, value=v.scaleb(power), u=u.scaleb(power),
                         value_si=v.scaleb(power) * f, u_si=u.scaleb(power) * f, unit_si=unit_si, where=where,
                         note=note))
    return rows


def to_csv(header, rows):
    f = io.StringIO()
    w = csv.writer(f, lineterminator="\n")
    w.writerow(header)
    w.writerows(rows)
    return f.getvalue()


def codata_csv():
    out = []
    for r in codata_rows():
        ur = "" if r["exact"] else f"{r['u'] / r['value']:.3e}"
        out.append([r["year"], ADJ[r["year"]], "no" if r["year"] == 1969 else "yes", r["sym"], NAME[r["sym"]],
                    r["printed"], r["power"], r["unit_printed"], UNIT[r["sym"]], "yes" if r["exact"] else "no",
                    fmt(r["value"]), fmt(r["u"]), ur, r["key"], r["where"]])
    return to_csv(["year", "adjustment", "codata", "symbol", "constant", "value_printed", "power_of_ten",
                   "unit_printed", "unit", "exact", "value", "u", "u_r", "source", "location"], out)


def before_csv():
    out = []
    for r in before_rows():
        out.append([r["key"], r["asof"], r["sym"], r["qty"], r["printed"], r["unc"], r["power"], r["unit_printed"],
                    r["kind"], fmt(r["value"]), fmt(r["u"]), fmtc(r["u_std"], 4), r["rule"], fmtc(r["value_si"], 10),
                    fmtc(r["u_std_si"], 4), r["unit_si"], r["where"], r["note"]])
    return to_csv(["source", "values_as_of", "symbol", "quantity_printed", "value_printed", "uncertainty_printed",
                   "power_of_ten", "unit_printed", "uncertainty_kind", "value", "u_stated", "u_standard",
                   "u_standard_rule", "value_si", "u_standard_si", "unit_si", "location", "note"], out)


def millikan_csv():
    out = []
    for r in millikan_rows():
        out.append([r["key"], r["year"], r["method"], r["printed"], r["unc"], r["power"], r["unit_printed"],
                    r["kind"], fmt(r["value"]), fmt(r["u"]), fmtc(r["value_si"], 10), fmtc(r["u_si"], 4), r["unit_si"],
                    r["where"], r["note"]])
    return to_csv(["source", "year", "method", "value_printed", "uncertainty_printed", "power_of_ten",
                   "unit_printed", "uncertainty_kind", "value", "u_stated", "value_si", "u_stated_si", "unit_si",
                   "location", "note"], out)


def shift(old, new):
    d = {"from": old["year"], "to": new["year"], "old": fmt(old["value"]), "u_old": fmt(old["u"]),
         "new": fmt(new["value"]), "u_new": fmt(new["u"])}
    if old["u"] == 0:
        d.update(z=None, u_ratio=None, note="both values exact, no z")
    else:
        d.update(z=float((new["value"] - old["value"]) / old["u"]), u_ratio=float(new["u"] / old["u"]))
        if new["exact"]:
            d["note"] = "the new value is exact"
    return d


def shifts():
    out, derived, z = {}, {}, []
    for sym, _, _ in CONSTANTS:
        seq = [value_of(y, sym) for y in YEARS]
        out[sym] = [shift(a, b) for a, b in zip(seq, seq[1:])]
        z += [(s["z"], sym, s["from"], s["to"]) for s in out[sym] if s["z"] is not None]
    for sym, _, _ in DERIVED:
        seq = [value_of(y, sym) for y in (1998, 2002, 2006, 2010, 2014)]
        derived[sym] = [shift(a, b) for a, b in zip(seq, seq[1:])]
    pre = {sym: shift(value_of(1969, sym), value_of(1973, sym)) for sym, _, _ in CONSTANTS}
    return out, derived, pre, z


def normal_tail(k):
    return math.erfc(k / math.sqrt(2))


def distances():
    """Each value of h, e, G and c against the 2022 value, in units of its own uncertainty."""
    out = {}
    for sym in ("h", "e", "G"):
        ref = value_of(2022, sym)["value"]
        lst = []
        for r in before_rows() if sym != "G" else []:
            if r["sym"] == sym:
                lst.append({"source": r["key"], "values_as_of": r["asof"], "quantity": r["qty"],
                            "unit_printed": r["unit_printed"], "value_si": fmtc(r["value_si"], 10),
                            "u_standard_si": fmtc(r["u_std_si"], 4), "uncertainty_kind": r["kind"],
                            "d": float((r["value_si"] - ref) / r["u_std_si"]),
                            "d_in_stated_uncertainty": float((r["value_si"] - ref) / (r["u_std_si"] * r["u"] / r["u_std"]))})
        for r in millikan_rows() if sym == "e" else []:
            lst.append({"source": r["key"], "year": r["year"], "method": r["method"], "value_si": fmtc(r["value_si"], 10),
                        "u_stated_si": fmtc(r["u_si"], 4), "uncertainty_kind": r["kind"],
                        "d_in_stated_uncertainty": float((r["value_si"] - ref) / r["u_si"])})
        for y in (1969,) + YEARS:
            r = value_of(y, sym)
            item = {"source": r["key"], "year": y, "adjustment": ADJ[y], "value": fmt(r["value"]), "u": fmt(r["u"])}
            item["d"] = None if r["exact"] else float((r["value"] - ref) / r["u"])
            if r["exact"]:
                item["note"] = "exact"
            lst.append(item)
        out[sym] = {"value_2022": fmt(ref), "unit": UNIT[sym], "values": lst}
    ref = num(C_2022[0])
    out["c"] = {"value_2022": fmt(ref), "unit": "m s^-1",
                "values": [{"source": r["key"], "values_as_of": r["asof"], "value_si": fmtc(r["value_si"], 10),
                            "u_standard_si": fmtc(r["u_std_si"], 4), "uncertainty_kind": r["kind"],
                            "d": float((r["value_si"] - ref) / r["u_std_si"])}
                           for r in before_rows() if r["sym"] == "c"]}
    return out


def josephson():
    e, h = Fraction(str(num("1.602 176 634e-19"))), Fraction(str(num("6.626 070 15e-34")))
    kj, rk = 2 * e / h, h / (e * e)
    kj90, rk90 = Fraction(str(num(K_J_90[0]))) * 10 ** 9, Fraction(str(num(R_K_90[0])))
    rel_k, rel_r = (kj90 - kj) / kj, (rk90 - rk) / rk

    def dec(fr):
        return format(Decimal(fr.numerator) / Decimal(fr.denominator), ".40e")

    return {
        "K_J_90": {"value": "483597.9e9", "unit": "Hz V^-1", "exact": True, "printed": "483 597.9 GHz/V exactly",
                   "source": K_J_90[2]},
        "R_K_90": {"value": "25812.807", "unit": "ohm", "exact": True, "printed": "25 812.807 ohm exactly",
                   "source": R_K_90[2]},
        "uncertainty_1988": "CIPM 1988 estimated that the volt and the ohm kept with K_J-90 and R_K-90 had "
                            "one-standard-deviation uncertainties of 4 parts in 10^7 and 2 parts in 10^7 with respect "
                            "to the SI units (SI Brochure, pp. 174 and 175)",
        "abrogated": "the 26th CGPM in 2018 (Resolution 1) abrogated both conventional values (notes in the SI "
                     "Brochure, pp. 174 and 175); the revised SI came into force on 20 May 2019",
        "e_h_exact": {"e": "1.602176634e-19 C", "h": "6.62607015e-34 J Hz^-1",
                      "source": "NIST list 2022, lines 132 and 271 (exact); the same in the 2018 list, lines 131 "
                                "and 270"},
        "K_J": {"formula": "2e/h", "exact_fraction": f"{kj.numerator}/{kj.denominator}", "value_40": dec(kj),
                "printed_by_nist_2022": "483 597.848 4 e9 Hz V^-1, followed by three dots, exact (line 178)"},
        "R_K": {"formula": "h/e^2", "exact_fraction": f"{rk.numerator}/{rk.denominator}", "value_40": dec(rk),
                "printed_by_nist_2022": "25 812.807 45 ohm, followed by three dots, exact (line 362)"},
        "rel_diff_K_J": {"formula": "(K_J-90 - K_J)/K_J", "exact_fraction": f"{rel_k.numerator}/{rel_k.denominator}",
                         "value_40": dec(rel_k), "value": float(rel_k)},
        "rel_diff_R_K": {"formula": "(R_K-90 - R_K)/R_K", "exact_fraction": f"{rel_r.numerator}/{rel_r.denominator}",
                         "value_40": dec(rel_r), "value": float(rel_r)},
    }


def conditions():
    main, derived, pre, z = shifts()
    zs = [t[0] for t in z]
    counts = {"n": len(zs)}
    for k in (1, 2, 3):
        n = sum(abs(x) > k for x in zs)
        counts[f"abs_z_gt_{k}"] = n
        counts[f"fraction_gt_{k}"] = n / len(zs)
        counts[f"normal_expected_fraction_gt_{k}"] = normal_tail(k)
        counts[f"normal_expected_count_gt_{k}"] = normal_tail(k) * len(zs)
    big = sorted(z, key=lambda t: -abs(t[0]))[:8]
    e63, h63 = [r for r in before_rows() if r["key"] == "taylor1969" and r["asof"] == "1963"]
    e69, h69 = value_of(1969, "e"), value_of(1969, "h")
    d = {
        "title": "Recommended values of eight constants, 1969 to 2022, and the values before them",
        "read_on": READ_ON,
        "refs": {k: v[0] for k, v in REFS.items()},
        "values_2022": {sym: {"printed": value_of(2022, sym)["printed"], "value": fmt(value_of(2022, sym)["value"]),
                              "u": fmt(value_of(2022, sym)["u"]), "exact": value_of(2022, sym)["exact"],
                              "unit": UNIT[sym], "where": value_of(2022, sym)["where"]} for sym, _, _ in CONSTANTS},
        "z_definition": "z = (new - old)/u_old for successive adjustments 1973, 1986, 1998, 2002, 2006, 2010, 2014, "
                        "2018, 2022; u_ratio = u_new/u_old. Pairs whose old value is exact have no z.",
        "shifts": main,
        "all_z": zs,
        "all_z_labels": [f"{s} {a}-{b}" for _, s, a, b in z],
        "z_counts": counts,
        "largest_abs_z": [{"z": t[0], "constant": t[1], "from": t[2], "to": t[3]} for t in big],
        "shifts_K_J_R_K": derived,
        "shifts_1969_to_1973": pre,
        "shift_1963_to_1969": {
            "note": "the 1963 values as Taylor et al. 1969 print them (Table XXXVI, p. 480), against their 1969 "
                    "values; z = (1969 - 1963)/u_1963",
            "e": {"z": float((e69["value"] - e63["value"]) / e63["u"]), "change_ppm_printed": "+57"},
            "h": {"z": float((h69["value"] - h63["value"]) / h63["u"]), "change_ppm_printed": "+91"},
        },
        "distance_from_2022": distances(),
        "distance_note": "d = (value - value_2022)/u. For before.csv u is the standard uncertainty u_standard_si "
                         "(probable error/0.6745 or limit/3); d_in_stated_uncertainty uses the uncertainty as "
                         "printed. Values in esu are turned into C with 1 C = 2 997 924 580 esu exactly; the "
                         "c each source used differs from the exact one by at most 5.5e-5 (Birge 1941, c = 2.99776), "
                         "less than a fifth of the standard uncertainty of any of these e values.",
        "josephson_klitzing": josephson(),
        "k_2002": {"nist_list": "1.380 6504(24) e-23 J K^-1 (allascii_2002.txt, line 58)",
                   "report": K_2002_REPORT + " x 10^-23 J K^-1 (Rev. Mod. Phys. 77, 1, Table XXV, p. 62, and "
                             "Table XXVIII, p. 68)", "kept": "the NIST list"},
        "literature": LITERATURE,
        "source_sha256_as_read": SOURCES,
        "notes": [
            "All uncertainties of 1969 to 2022 are standard uncertainties (one standard deviation).",
            "The 1973 set gives e also as 4.803242(14) x 10^-10 esu (Table 33.1, p. 718).",
            "The NIST lists of 1998, 2002 and 2006 have no line for e; their line for the electron volt in J has "
            "the same digits as the e of the reports.",
            "The NIST list of 1998 prints the conventional K_J-90 as 483 597 900 000 000.0 GHz V^{-1}, a slip for "
            "Hz V^-1; the lists of 2002 to 2022 print 483 597.9 e9 Hz V^-1.",
            "From 2018 h, e, N_A and k are exact and their z is not defined after 2018.",
            "z here uses only u_old, as the shift of the recommended value seen from the earlier adjustment; "
            "Bailey's z_ij uses both uncertainties in quadrature.",
        ],
    }
    return json.dumps(d, indent=1, ensure_ascii=False) + "\n"


def contents():
    return {"codata.csv": codata_csv(), "before.csv": before_csv(), "millikan.csv": millikan_csv(),
            "conditions.json": conditions()}


def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def checks():
    rows = codata_rows()
    keys = [(r["year"], r["sym"]) for r in rows]
    assert len(keys) == len(set(keys))
    for y in YEARS + (1969,):
        assert all((y, s) in keys for s, _, _ in CONSTANTS), y
    for y in (1998, 2002, 2006, 2010, 2014):
        assert (y, "K_J") in keys and (y, "R_K") in keys
    # exact values: the same in 2018 and 2022, and only h, e, N_A and k
    for s, _, _ in CONSTANTS:
        a, b = value_of(2018, s), value_of(2022, s)
        assert a["exact"] == b["exact"] == (s in ("h", "e", "N_A", "k")), s
        if a["exact"]:
            assert a["value"] == b["value"] and a["u"] == 0
    assert value_of(2018, "G")["printed"] == value_of(2022, "G")["printed"]
    # K_J = 2e/h and R_K = h/e^2 of each adjustment agree with its printed K_J and R_K within the uncertainty
    # plus the rounding of the printed h and e (half a unit in the last digit, as a relative amount)
    def half_ulp(r):
        return Decimal("0.5") / int(re.sub(r"[^0-9]", "", r["printed"].split("(")[0]))
    for y in (1998, 2002, 2006, 2010, 2014):
        er, hr = value_of(y, "e"), value_of(y, "h")
        e, h = er["value"], hr["value"]
        kj, rk = value_of(y, "K_J"), value_of(y, "R_K")
        rel = half_ulp(er) + half_ulp(hr)
        assert abs(2 * e / h - kj["value"]) <= kj["u"] + kj["value"] * rel, (y, 2 * e / h)
        assert abs(h / e ** 2 - rk["value"]) <= rk["u"] + rk["value"] * (rel + half_ulp(er)), (y, h / e ** 2)
    # the exact SI K_J and R_K start with the digits NIST prints
    j = josephson()
    assert j["K_J"]["value_40"].replace(".", "").startswith("4835978484"), j["K_J"]["value_40"]
    assert j["R_K"]["value_40"].replace(".", "").startswith("2581280745"), j["R_K"]["value_40"]
    assert 1.06e-7 < j["rel_diff_K_J"]["value"] < 1.07e-7 and -1.8e-8 < j["rel_diff_R_K"]["value"] < -1.7e-8
    # e in esu against e in C (or emu) from the same source. Each source made its esu value with its own c,
    # so after conversion with the exact c the ratio esu/C must equal c(source)/c(exact).
    pairs, c_src = {}, {}
    for r in before_rows():
        if r["sym"] == "e":
            pairs.setdefault((r["key"], r["asof"]), []).append(r)
        if r["sym"] == "c":
            c_src[(r["key"], r["asof"])] = r["value_si"]
    for (key, asof), rs in pairs.items():
        if len(rs) == 2:
            esu = [r for r in rs if TO_SI[r["unit_printed"]][0] == 1 / ESU]
            other = [r for r in rs if TO_SI[r["unit_printed"]][0] != 1 / ESU]
            assert len(esu) == len(other) == 1, (key, asof)
            ratio = esu[0]["value_si"] / other[0]["value_si"]
            assert abs(ratio / (c_src[(key, asof)] / ESU * 10) - 1) < Decimal("1.5e-5"), (key, asof, ratio)
    e73 = value_of(1973, "e")["value"]
    assert abs(e73 * ESU / Decimal("4.803242e-10") - 1) < Decimal("3e-7")
    # the probable errors become standard uncertainties only in the computed column
    for r in before_rows():
        if r["kind"] == PE:
            assert r["u_std"] > r["u"]
    # every source key has a file that was read
    for r in rows:
        assert r["key"] in REFS
    for key in {t[0] for t in BEFORE} | {t[0] for t in MILLIKAN}:
        assert key in REFS
    for k, (_, url) in REFS.items():
        assert url in SOURCES, k
    # no dash or ellipsis characters in any output
    for name, text in contents().items():
        for ch in ("\u2013", "\u2014", "\u2026"):
            assert ch not in text, (name, ch)


def write():
    checks()
    os.makedirs(OUT, exist_ok=True)
    for name, text in contents().items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf-8", newline="\n") as f:
        for name in FILES:
            f.write(f"{sha(os.path.join(OUT, name))}  extract/{name}\n")
    print("wrote", ", ".join("extract/" + n for n in FILES), "and SHA256SUMS")


def check():
    checks()
    want = {}
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        for line in f:
            s, name = line.split()
            want[name] = s
    text = contents()
    for name in FILES:
        path = os.path.join(OUT, name)
        assert sha(path) == want[f"extract/{name}"], f"{name}: SHA256SUMS differs"
        with open(path, encoding="utf-8") as f:
            assert f.read() == text[name], f"{name}: differs from the tables in fetch.py"
    print("ok: the extract matches SHA256SUMS and the tables")


def download(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    h = hashlib.sha256()
    data = bytearray()
    with urllib.request.urlopen(req, timeout=600) as r:
        while True:
            block = r.read(1 << 20)
            if not block:
                break
            h.update(block)
            if len(data) < 1 << 21:
                data += block
    time.sleep(2)
    return h.hexdigest(), bytes(data)


def list_value(line):
    """A line of a NIST list -> (value, uncertainty) as Decimals, for both the old and the new layout."""
    parts = re.split(r"\s{2,}", line.strip())
    if "(" in parts[1]:  # 1998 to 2006: '6.022 141 99(47) e23'
        m = re.fullmatch(r"(.+?)(?: e(-?[0-9]+))?", parts[1])
        v, u = parse_concise(m.group(1))
        p = int(m.group(2) or 0)
        return v.scaleb(p), u.scaleb(p)
    def one(t):
        m = re.fullmatch(r"(.+?)(?: e(-?[0-9]+))?", t)
        return Decimal(m.group(1).replace(" ", "")).scaleb(int(m.group(2) or 0))
    if parts[2] == "(exact)":
        return one(parts[1]), Decimal(0)
    return one(parts[1]), one(parts[2])


def compare():
    bad = 0
    lists = {}
    for y, url in LIST_URL.items():
        s, data = download(url)
        ok = s == SOURCES[url]
        bad += not ok
        print("ok  " if ok else "DIFF", "sha256", url)
        lists[y] = data.decode("utf-8", "replace").replace("\r", "").split("\n")
    for r in codata_rows():
        y = r["year"]
        line = None
        if y in lists and r["where"].startswith("NIST list"):
            line = int(r["where"].rsplit(" ", 1)[1])
        elif y in EV_LINE and r["sym"] == "e":
            line = EV_LINE[y][0]
        if line is None:
            continue
        text = lists[y][line - 1]
        v, u = list_value(text)
        ok = (v, u) == (r["value"], r["u"])
        bad += not ok
        print("ok  " if ok else "DIFF", y, r["sym"], r["printed"], "|", text.strip()[:60])
    c = re.split(r"\s{2,}", lists[2022][C_2022[1] - 1].strip())
    ok = c[0] == "speed of light in vacuum" and c[1] == C_2022[0]
    bad += not ok
    print("ok  " if ok else "DIFF", "c 2022", C_2022[0])
    for line, val in ((74, "483 597.9 e9"), (77, "25 812.807")):
        ok = val in lists[2022][line - 1]
        bad += not ok
        print("ok  " if ok else "DIFF", "conventional value, line", line, val)
    for url, want in SOURCES.items():
        if url in LIST_URL.values() or (url in LARGE and "--all" not in sys.argv):
            continue
        try:
            s, _ = download(url)
        except Exception as exc:  # a site may refuse or be down
            print("FAIL", url, exc)
            bad += 1
            continue
        ok = s == want
        bad += not ok
        print("ok  " if ok else "DIFF", "sha256", url)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    elif "--compare" in sys.argv:
        compare()
    else:
        write()
