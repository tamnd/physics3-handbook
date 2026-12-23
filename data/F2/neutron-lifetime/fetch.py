"""Write the extract of the measurements of the free neutron lifetime in the Review of Particle Physics 2024, and check it.

Source of record: the Particle Data Group, S. Navas et al., "Review of Particle Physics", Physical Review D 110,
030001 (2024), doi:10.1103/PhysRevD.110.030001; the listing "n MEAN LIFE" of the neutron Particle Listings, read in
the PDF that PDG serves (https://pdg.lbl.gov/2024/listings/rpp2024-list-n.pdf, created 7/25/2024). The values are on
page 3 of that PDF, the footnotes and the ideogram on page 4, the references on pages 16 to 19. The averaging rules
are Sec. 5.2.1 and 5.2.2 of the PDG Introduction (https://pdg.lbl.gov/2024/reviews/rpp2024-rev-rpp-intro.pdf,
pages 14 and 15). PDG 2024 has no separate mini-review of the neutron lifetime; the text at the head of the listing
is what it says about the disagreement of the beam and the bottle values.

The listing prints 29 measurements. PDG averages the eight best measurements with ultracold neutrons (UCN) and gets
878.4 +- 0.5 s with a scale factor 1.8 (chi-square 23.3 for the eight, confidence level 0.0015). It says that with
the one in-beam measurement of comparable error (YUE 13) the average would be 878.6 +- 0.6 s with a scale factor 2.2.
It uses no beam value. The values below were typed from page 3 of the 2024 PDF. They were checked against the
PDG API (https://pdgapi.lbl.gov/listings/S017T, which serves the 2026 edition on 2026-12-23) and against the 2025
update of the listing; the 29 rows are the same in all three, except that the 2026 edition adds MUSEDINOVIC 25 and
no longer uses GONZALEZ 21 (see NOTE_2026). The DOIs of the extract are those of the PDG API.

Method. A bottle value counts the ultracold neutrons left in a material, gravitational or magnetic trap after a
storage time. A beam value counts the decay protons from a cold neutron beam. The method of each row comes from the
comment of the listing, or from the row that a "See" comment points to, or from the title of the paper as the
PDG API gives it, or from Czarnecki, Marciano and Sirlin, Phys. Rev. Lett. 120, 202002 (2018), Table I (the paper
that the listing cites for the disagreement). The column method_basis says which.

The primary papers that are open on arXiv were read for the values: GONZALEZ 21, YUE 13, PATTIE 18, SEREBROV 18,
SEREBROV 05, and the 2014 preprint of EZHOV 18. Czarnecki et al. (2018) were read for their beam and trap sets.
SOURCES keeps the SHA-256 sum of each file as it was read on 2026-12-23. The PDG API pages carry a time stamp, so
their sums change at every download; so does the Crossref record of the licence (CC BY 4.0 for the 2024 Review).

Each uncertainty is combined in quadrature, statistical with systematic, as PDG does for its averages:
u+ = sqrt(stat^2 + syst+^2) and u- = sqrt(stat^2 + syst-^2). Two rows (GONZALEZ 21, PATTIE 18) of the average have
an asymmetric systematic error. The extract gives two treatments of them. "symmetric" uses u = (u+ + u-)/2 for every
row; it is the one for a plain weighted mean such as the simulation wmean. "pdg" follows the PDG Introduction: the
error of a row is u- when the average lies below x - u-, u+ when it lies above x + u+, and linear in between, found
by iteration; rows with u above 3 sqrt(N) times the error of the mean are left out of the scale factor. The "pdg"
treatment reproduces every number that the listing prints.

Run: python fetch.py             writes extract/measurements.csv and extract/conditions.json, then SHA256SUMS
     python fetch.py --check     checks the extract against SHA256SUMS and the table, and writes nothing
     python fetch.py --compare   downloads the PDG API listing, the PDG 2024 PDF and the arXiv abstracts again and
                                 compares them with the table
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

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("measurements.csv", "conditions.json")
READ_ON = "2026-12-23"
UA = "Mozilla/5.0 (data check)"

# The listing "n MEAN LIFE", PDG 2024, page 3, in its order. Each row:
# (document id, value, stat, syst+, syst-, single error, footnote, TECN, comment as printed, used in the average).
# A row with one printed error has it in "single" and no stat or syst. The listing truncates NESVIZHEVSKII 92,
# KOSSAKOWSKI 89 and BONDARENKO 78 to NESVIZHEV, KOSSAKOW and BONDAREN followed by three dots; the full names are in its
# footnotes and in the PDG API.
TABLE = [
    ("GONZALEZ 21", "877.75", "0.28", "0.22", "0.16", None, None, "CNTR", "UCN asym. magnetic trap", True),
    ("EZHOV 18", "878.3", "1.6", "1.0", "1.0", None, None, "CNTR", "UCN magneto-gravit. trap", True),
    ("PATTIE 18", "877.7", "0.7", "0.4", "0.2", None, 1, "CNTR", "UCN asym. magnetic trap", True),
    ("SEREBROV 18", "881.5", "0.7", "0.6", "0.6", None, None, "CNTR", "UCN gravitational trap", True),
    ("ARZUMANOV 15", "880.2", None, None, None, "1.2", 2, "CNTR", "UCN double bottle", True),
    ("STEYERL 12", "882.5", "1.4", "1.5", "1.5", None, 3, "CNTR", "UCN material bottle", True),
    ("PICHLMAIER 10", "880.7", "1.3", "1.2", "1.2", None, None, "CNTR", "UCN material bottle", True),
    ("SEREBROV 05", "878.5", "0.7", "0.3", "0.3", None, None, "CNTR", "UCN gravitational trap", True),
    ("WILSON 21", "887", "14", "7", "3", None, 4, "CNTR", "space-based n rate", False),
    ("YUE 13", "887.7", "1.2", "1.9", "1.9", None, 5, "CNTR", "In-beam n, trapped p", False),
    ("ARZUMANOV 12", "881.6", "0.8", "1.9", "1.9", None, 6, "CNTR", "See ARZUMANOV 15", False),
    ("NICO 05", "886.3", "1.2", "3.2", "3.2", None, None, "CNTR", "See YUE 13", False),
    ("DEWEY 03", "886.8", "1.2", "3.2", "3.2", None, None, "CNTR", "See NICO 05", False),
    ("ARZUMANOV 00", "885.4", "0.9", "0.4", "0.4", None, None, "CNTR", "See ARZUMANOV 12", False),
    ("BYRNE 96", "889.2", "3.0", "3.8", "3.8", None, None, "CNTR", "Penning trap", False),
    ("MAMPE 93", "882.6", None, None, None, "2.7", 7, "CNTR", "UCN material bottle", False),
    ("NESVIZHEVSKII 92", "888.4", "3.1", "1.1", "1.1", None, 8, "CNTR", "UCN material bottle", False),
    ("ALFIMENKOV 90", "888.4", None, None, None, "2.9", None, "CNTR", "See NESVIZHEVSKII 92", False),
    ("BYRNE 90", "893.6", "3.8", "3.7", "3.7", None, None, "CNTR", "See BYRNE 96", False),
    ("KOSSAKOWSKI 89", "878", "27", "14", "14", None, None, "TPC", "Pulsed beam", False),
    ("MAMPE 89", "887.6", None, None, None, "3.0", None, "CNTR", "See STEYERL 12", False),
    ("PAUL 89", "877", None, None, None, "10", None, "CNTR", "Magnetic storage ring", False),
    ("LAST 88", "876", "10", "19", "19", None, None, "SPEC", "Pulsed beam", False),
    ("SPIVAK 88", "891", None, None, None, "9", None, "CNTR", "Beam", False),
    ("KOSVINTSEV 86", "903", None, None, None, "13", None, "CNTR", "UCN material bottle", False),
    ("BYRNE 80", "937", None, None, None, "18", 9, "CNTR", "", False),
    ("KOSVINTSEV 80", "875", None, None, None, "95", None, "CNTR", "", False),
    ("BONDARENKO 78", "881", None, None, None, "8", None, "CNTR", "See SPIVAK 88", False),
    ("CHRISTENSEN 72", "918", None, None, None, "14", None, "CNTR", "", False),
]

# The references of the listing (pages 16 to 19) and the DOIs that the PDG API gives (none for some old papers)
REFS = {
    "GONZALEZ 21": ("PRL 127 162501", "10.1103/PhysRevLett.127.162501"),
    "EZHOV 18": ("JETPL 107 671", "10.1134/S0021364018110024"),
    "PATTIE 18": ("SCI 360 627", "10.1126/science.aan8895"),
    "SEREBROV 18": ("PR C97 055503", "10.1103/PhysRevC.97.055503"),
    "ARZUMANOV 15": ("PL B745 79", "10.1016/j.physletb.2015.04.021"),
    "STEYERL 12": ("PR C85 065503", "10.1103/PhysRevC.85.065503"),
    "PICHLMAIER 10": ("PL B693 221", "10.1016/j.physletb.2010.08.032"),
    "SEREBROV 05": ("PL B605 72", "10.1016/j.physletb.2004.11.013"),
    "WILSON 21": ("PR C104 045501", "10.1103/PhysRevC.104.045501"),
    "YUE 13": ("PRL 111 222501", "10.1103/PhysRevLett.111.222501"),
    "ARZUMANOV 12": ("JETPL 95 224", "10.1134/S0021364012050025"),
    "NICO 05": ("PR C71 055502", "10.1103/PhysRevC.71.055502"),
    "DEWEY 03": ("PRL 91 152302", "10.1103/PhysRevLett.91.152302"),
    "ARZUMANOV 00": ("PL B483 15", "10.1016/S0370-2693(00)00579-7"),
    "BYRNE 96": ("EPL 33 187", "10.1209/epl/i1996-00319-x"),
    "MAMPE 93": ("JETPL 57 82", ""),
    "NESVIZHEVSKII 92": ("JETP 75 405", ""),
    "ALFIMENKOV 90": ("JETPL 52 373", ""),
    "BYRNE 90": ("PRL 65 289", "10.1103/PhysRevLett.65.289"),
    "KOSSAKOWSKI 89": ("NP A503 473", "10.1016/0375-9474(89)90246-7"),
    "MAMPE 89": ("PRL 63 593", "10.1103/PhysRevLett.63.593"),
    "PAUL 89": ("ZPHY C45 25", "10.1007/BF01556667"),
    "LAST 88": ("PRL 60 995", "10.1103/PhysRevLett.60.995"),
    "SPIVAK 88": ("JETP 67 1735", ""),
    "KOSVINTSEV 86": ("JETPL 44 571", ""),
    "BYRNE 80": ("PL 92B 274", "10.1016/0370-2693(80)90262-2"),
    "KOSVINTSEV 80": ("JETPL 31 236", ""),
    "BONDARENKO 78": ("JETPL 28 303", ""),
    "CHRISTENSEN 72": ("PR D5 1628", "10.1103/PhysRevD.5.1628"),
}

# The footnotes of the listing, page 4, in short form
FOOTNOTES = {
    1: "PATTIE 18 uses a new technique, a semi-toroidal magneto-gravitational asymmetric trap and an in situ detector.",
    2: "ARZUMANOV 15 reanalyses the 2008-2010 data set, with improved systematic corrections of ARZUMANOV 00 and 12.",
    3: "STEYERL 12 reanalyses the storage loss corrections of the raw data of MAMPE 89 and replaces that value.",
    4: "WILSON 21 takes the value from the flux of neutrons escaping the Moon (Lunar Prospector Neutron Spectrometer).",
    5: "YUE 13 differs from NICO 05 by a better measurement of the neutron density in the fiducial volume; this "
       "shifted the lifetime by +1.4 s and cut the largest systematic uncertainty by a factor of five.",
    6: "ARZUMANOV 12 reanalyses its systematic corrections in ARZUMANOV 00.",
    7: "IGNATOVICH 95 calls into question corrections and averaging of MAMPE 93; BONDARENKO 96 denies the criticisms.",
    8: "The NESVIZHEVSKII 92 measurement has been withdrawn by A. Serebrov.",
    9: "The BYRNE 80 measurement has been withdrawn (J. Byrne, private communication, 1990).",
}

# The method of each row, and where it comes from. "comment": the comment of the row; "see": the comment of the row
# that a "See" comment names; "title": the title of the paper in the PDG API; "czarnecki18": Table I of Czarnecki et al.
METHOD = {
    "GONZALEZ 21": ("bottle", "comment"), "EZHOV 18": ("bottle", "comment"), "PATTIE 18": ("bottle", "comment"),
    "SEREBROV 18": ("bottle", "comment"), "ARZUMANOV 15": ("bottle", "comment"), "STEYERL 12": ("bottle", "comment"),
    "PICHLMAIER 10": ("bottle", "comment"), "SEREBROV 05": ("bottle", "comment"),
    "WILSON 21": ("other", "comment: neutrons escaping the Moon, neither bottle nor beam"),
    "YUE 13": ("beam", "comment"),
    "ARZUMANOV 12": ("bottle", "see: ARZUMANOV 15"), "NICO 05": ("beam", "see: YUE 13 (footnote 5)"),
    "DEWEY 03": ("beam", "see: NICO 05, then YUE 13"), "ARZUMANOV 00": ("bottle", "see: ARZUMANOV 12, then 15"),
    "BYRNE 96": ("beam", "czarnecki18: in the beam set of Table I; comment Penning trap (decay protons trapped)"),
    "MAMPE 93": ("bottle", "comment"), "NESVIZHEVSKII 92": ("bottle", "comment"),
    "ALFIMENKOV 90": ("bottle", "see: NESVIZHEVSKII 92"),
    "BYRNE 90": ("beam", "see: BYRNE 96; title 'Measurement of the Neutron Lifetime by Counting Trapped Protons'"),
    "KOSSAKOWSKI 89": ("beam", "comment"), "MAMPE 89": ("bottle", "see: STEYERL 12 (footnote 3)"),
    "PAUL 89": ("bottle", "comment: neutrons stored in a magnetic ring"), "LAST 88": ("beam", "comment"),
    "SPIVAK 88": ("beam", "comment"), "KOSVINTSEV 86": ("bottle", "comment"),
    "BYRNE 80": ("not stated", "no comment; title 'A New Measurement of the Neutron Lifetime'"),
    "KOSVINTSEV 80": ("bottle", "title 'Application of Ultracold Neutrons for Neutron Lifetime Measurement'"),
    "BONDARENKO 78": ("beam", "see: SPIVAK 88"),
    "CHRISTENSEN 72": ("not stated", "no comment; title 'Free Neutron beta Decay Halflife'"),
}

# What the listing prints about the average (pages 3 and 4) and the text at its head (page 3)
PDG = {
    "our_average": "878.4 +- 0.5", "our_average_value_s": "878.4", "our_average_error_s": "0.5",
    "scale_factor": "1.8",
    "ideogram_chi2": {"GONZALEZ 21": "3.7", "EZHOV 18": "0.0", "PATTIE 18": "0.9", "SEREBROV 18": "11.0",
                      "ARZUMANOV 15": "2.2", "STEYERL 12": "3.9", "PICHLMAIER 10": "1.6", "SEREBROV 05": "0.0"},
    "ideogram_chi2_total": "23.3", "confidence_level": "0.0015",
    "with_yue13": {"average_s": "878.6", "error_s": "0.6", "scale_factor": "2.2"},
    "head_text": [
        "We average eight of the best nine measurements, those made with ultracold neutrons (UCN's). If we include "
        "the one in-beam measurement with a comparable error (YUE 13), we get 878.6 +- 0.6 s, where the scale factor "
        "is now 2.2.",
        "For a recent discussion of the long-standing disagreement between in-beam and UCN results, see CZARNECKI 18 "
        "(Physical Review Letters 120 202002 (2018)). For a full review of all matters concerning the neutron "
        "lifetime until about 2010, see WIETFELDT 11, F.E. Wietfeldt and G.L. Greene, 'The neutron lifetime,' "
        "Reviews of Modern Physics 83 1173 (2011).",
    ],
}

# What the papers print, as read (arXiv versions). Values in s.
PRIMARY = {
    "GONZALEZ 21": "arXiv:2106.10375v2, abstract (p. 1) and p. 5: 877.75 +- 0.28 stat +0.22/-0.16 syst; same as PDG",
    "YUE 13": "arXiv:1309.2623v2, abstract (p. 1): (887.7 +- 1.2 [stat] +- 1.9 [syst]); same as PDG. Eq. (4), p. 3, "
              "prints the total as +- 2.3, where sqrt(1.2^2 + 1.9^2) = 2.25",
    "PATTIE 18": "arXiv:1707.01817v2, abstract (p. 1) and p. 6: 877.7 +- 0.7 (stat) +0.4/-0.2 (sys); same as PDG",
    "SEREBROV 18": "arXiv:1712.05663v1, abstract: 881.5 +- 0.7 stat +- 0.6 syst, and the table beside Fig. 22 "
                   "(p. 13): 881.5, 0.7, 0.6; same as PDG. The final equation in the body is an image, not read",
    "SEREBROV 05": "arXiv:nucl-ex/0408009v2, abstract (p. 1) and the table on p. 9: 878.5 +- 0.7 stat +- 0.3 syst; "
                   "same as PDG",
    "EZHOV 18": "arXiv:1412.7434v1 (the 2014 preprint, not the 2018 paper), abstract and Eq. (10), p. 3: "
                "(878.3 +- 1.9), one total error; sqrt(1.6^2 + 1.0^2) = 1.89 agrees. The split 1.6 and 1.0 was not "
                "checked in a primary source",
}
# Czarnecki, Marciano and Sirlin (2018), arXiv:1802.01804v3, Table I (p. 2): stat and syst in quadrature
CZARNECKI = {
    "trap": [("SEREBROV 18", "881.5", "0.92"), ("PATTIE 18", "877.7", "0.76"), ("EZHOV 18", "878.3", "1.9"),
             ("ARZUMANOV 15", "880.2", "1.2"), ("STEYERL 12", "882.5", "2.1"), ("PICHLMAIER 10", "880.7", "1.8"),
             ("SEREBROV 05", "878.5", "0.76"), ("MAMPE 93", "882.6", "2.7")],
    "trap_average": ("879.4", "0.6", "1.5"),
    "beam": [("YUE 13", "887.7", "2.2"), ("BYRNE 96", "889.2", "4.9")],
    "beam_average": ("888.0", "2.0"),
    "text": "Czarnecki et al. (abstract, p. 1) speak of a roughly 4 sigma difference between the beam average "
            "888.0(2.0) s and the trap average 879.4(6) s. Yue et al. (2013, p. 4) give beam minus bottle as "
            "(888.0 +- 2.1) s - (879.6 +- 0.8) s = (8.4 +- 2.2) s, a 3.8 sigma discrepancy, from the 2013 PDG data.",
}

# The 2025 update (https://pdg.lbl.gov/2025/listings/rpp2025-list-n.pdf, created 12/2/2025) prints the same rows,
# average, scale factor and ideogram as 2024. The 2026 edition (F. Takahashi et al. (PDG), Int. J. Mod. Phys. A 41,
# 2630011 (2026); https://pdg.lbl.gov/2026/listings/rpp2026-list-n.pdf, created 6/1/2026) differs:
NOTE_2026 = {
    "new_row": ("MUSEDINOVIC 25", "877.82", "0.22", "0.20", "0.17", "PR C111 045501", "10.1103/PhysRevC.111.045501",
                "UCN magneto-gravit. trap"),
    "footnote": "MUSEDINOVIC 25 is the average of the 2018-2019 data of GONZALEZ 21 with new 2020-2022 data; the new "
                "data alone give 877.96 +- 0.37 s. GONZALEZ 21 is superseded and no longer used.",
    "our_average": "878.3 +- 0.4", "scale_factor": "1.8", "ideogram_chi2_total": "19.7", "confidence_level": "0.0031",
    "api_value_s": "878.347449550673", "api_error_positive_s": "0.4357406107292319",
    "api_error_negative_s": "0.4128178886402047", "api_scale_factor": "1.811531",
}

SOURCES = {
    "https://pdg.lbl.gov/2024/listings/rpp2024-list-n.pdf":
        "00a79d84c74a348be420d68c52bdc378e761cd5d8f068b4b985c99c9e7f1f025",
    "https://pdg.lbl.gov/2024/reviews/rpp2024-rev-rpp-intro.pdf":
        "5cebf499e6900841642e86a2dd88bbcf1a87e557ad9ce8489d35d3ada6def084",
    "https://pdg.lbl.gov/2025/listings/rpp2025-list-n.pdf":
        "1b6c8d581fc88667d24259377fab5ef2ce890bedc500c19f88bebe6497ad9ef8",
    "https://pdg.lbl.gov/2026/listings/rpp2026-list-n.pdf":
        "c115909d8985f30e1109eaf669a52b03f515e5d36df9b028aff4be3be37595ff",
    "https://pdgapi.lbl.gov/listings/S017T": "df406e9c813137dccc9de3f13f21f6c01a4d7772504573ac53b417cadb9e76cc",
    "https://pdgapi.lbl.gov/summaries/S017T": "504c46d6c25f9d14583900b198d51381f4164bc9b65d02460df4dedef0311f65",
    "https://arxiv.org/pdf/2106.10375v2": "0d3af7568a4a66e5343088c15b3f30f2028672c110f47996e342dd1646e99c9b",
    "https://arxiv.org/pdf/1309.2623v2": "d0c75875849c988b259a1b6381297739f3c6c2e705f1d239f0a1724f5e25d15a",
    "https://arxiv.org/pdf/1707.01817v2": "c7010f585708cda352906ad0468b9197f44ce3c4240c5ca87e754bfe369ac3d2",
    "https://arxiv.org/pdf/1712.05663": "d0840fb0278f5114411ce326d8c7058ee0abe84e7f5d21eefca0df3f1daf332b",
    "https://arxiv.org/pdf/nucl-ex/0408009": "ddd444fbb644edbd60f3f600d9a186a63ee4e72bcf22fd8341d63e37cc1721d1",
    "https://arxiv.org/pdf/1412.7434v1": "952fe5ecf19304c75ee39c18a7e0935e22cff89b0afdf9f20484c278a6d93c38",
    "https://arxiv.org/pdf/1802.01804v3": "3ea65d3fdfd68f65be7a4567cf93ef1e4c36cb75c1cc46fd53a4443474b64987",
    "https://api.crossref.org/works/10.1103/PhysRevD.110.030001":
        "4b4bd50358c302c8b5cdf2d5976243f4084cb31e744fcbe658cde291e9579c67",
}

# The sets of conditions.json
BEAM_PAIR = ["YUE 13", "BYRNE 96"]
SETS = {
    "a_bottle_pdg_used": ("The eight UCN bottle values that PDG 2024 averages", None),
    "b_beam": ("The two beam values of the listing that are neither superseded nor withdrawn and have u below 5 s "
               "(YUE 13, BYRNE 96); PDG uses neither. They are the beam set of Czarnecki et al. (2018), Table I",
               BEAM_PAIR),
    "b2_beam_all_current": ("Every beam row with no 'See' comment and not withdrawn: YUE 13, BYRNE 96, KOSSAKOWSKI 89, "
                            "LAST 88, SPIVAK 88", ["YUE 13", "BYRNE 96", "KOSSAKOWSKI 89", "LAST 88", "SPIVAK 88"]),
    "c_all_pdg_used": ("All the values that PDG 2024 uses; the same eight as set a, since PDG uses no beam value",
                       None),
    "d_used_plus_yue13": ("The eight used values and YUE 13, the variant that the head of the listing prints",
                          ["YUE 13"]),
    "e_used_plus_beam": ("The eight used values and the two beam values of set b", BEAM_PAIR),
}


def f(s):
    return float(s) if s is not None else None


def rows():
    out = []
    for (ident, x, st, sp, sm, single, fn, tecn, comment, used) in TABLE:
        if single is not None:
            up = um = float(single)
        else:
            up, um = math.hypot(float(st), float(sp)), math.hypot(float(st), float(sm))
        out.append(dict(id=ident, x=float(x), up=up, um=um, u=(up + um) / 2, used=used, method=METHOD[ident][0]))
    return out


def by_id():
    return {r["id"]: r for r in rows()}


def members(name):
    used = [r["id"] for r in rows() if r["used"]]
    extra = SETS[name][1]
    if name == "a_bottle_pdg_used" or name == "c_all_pdg_used":
        return used
    if name in ("b_beam", "b2_beam_all_current"):
        return list(extra)
    return used + list(extra)


def pdg_error(x, up, um, m):
    """The error that PDG uses for a row with asymmetric errors, given the average m (Introduction, Sec. 5.2.1)."""
    if m <= x - um:
        return um
    if m >= x + up:
        return up
    return um + (up - um) * (m - (x - um)) / (up + um)


def q_chi2(chi2, dof):
    """The probability that chi-square with dof degrees of freedom exceeds chi2 (series of the lower gamma)."""
    a, x = dof / 2, chi2 / 2
    term = total = 1 / a
    n = 0
    while term > 1e-17 * total:
        n += 1
        term *= x / (a + n)
        total += term
    return 1 - math.exp(-x + a * math.log(x) - math.lgamma(a)) * total


def wmean(data, treatment):
    """Weighted mean of rows (dicts with x, up, um, u). treatment 'symmetric' or 'pdg'."""
    m = sum(r["x"] / r["u"] ** 2 for r in data) / sum(1 / r["u"] ** 2 for r in data)
    if treatment == "pdg":
        for _ in range(1000):
            w = [1 / pdg_error(r["x"], r["up"], r["um"], m) ** 2 for r in data]
            m2 = sum(wi * r["x"] for wi, r in zip(w, data)) / sum(w)
            done = abs(m2 - m) < 1e-12
            m = m2
            if done:
                break
        e = [pdg_error(r["x"], r["up"], r["um"], m) for r in data]
    else:
        e = [r["u"] for r in data]
    w = [1 / ei ** 2 for ei in e]
    m = sum(wi * r["x"] for wi, r in zip(w, data)) / sum(w)
    u = sum(w) ** -0.5
    terms = [wi * (r["x"] - m) ** 2 for wi, r in zip(w, data)]
    chi2, dof = sum(terms), len(data) - 1
    birge = math.sqrt(chi2 / dof) if dof else float("nan")
    d = dict(n=len(data), weighted_mean_s=m, u_s=u, chi2=chi2, dof=dof, birge_ratio=birge,
             p_value=q_chi2(chi2, dof) if dof else None,
             u_times_birge_if_above_1_s=u * max(birge, 1.0) if dof else u,
             errors_used_s={r["id"]: ei for r, ei in zip(data, e)},
             chi2_terms={r["id"]: t for r, t in zip(data, terms)})
    if treatment == "pdg":
        # PDG leaves rows with error above 3 sqrt(N) u out of the scale factor (Introduction, Sec. 5.2.2)
        cut = 3 * math.sqrt(len(data)) * u
        keep = [r["id"] for r, ei in zip(data, e) if ei <= cut]
        c2 = sum(d["chi2_terms"][k] for k in keep)
        s = math.sqrt(c2 / (len(keep) - 1)) if len(keep) > 1 else float("nan")
        d.update(pdg_cutoff_s=cut, pdg_rows_in_scale_factor=keep, pdg_chi2_for_scale_factor=c2,
                 pdg_scale_factor=s, pdg_scaled_error_s=u * max(s, 1.0) if len(keep) > 1 else u)
    return d


def sets():
    b = by_id()
    out = {}
    for name, (what, _) in SETS.items():
        ids = members(name)
        out[name] = {"what": what, "members": ids}
        for t in ("symmetric", "pdg"):
            out[name][t] = wmean([b[i] for i in ids], t)
    return out


def gap(s):
    out = {}
    for t in ("symmetric", "pdg"):
        a, bb = s["a_bottle_pdg_used"][t], s["b_beam"][t]
        d = a["weighted_mean_s"] - bb["weighted_mean_s"]
        u = math.hypot(a["u_s"], bb["u_s"])
        us = math.hypot(a["u_times_birge_if_above_1_s"], bb["u_times_birge_if_above_1_s"])
        out[t] = {"bottle_minus_beam_s": d, "u_s": u, "ratio": d / u,
                  "u_with_birge_scaling_s": us, "ratio_with_birge_scaling": d / us}
    return out


def measurements_csv():
    rs = by_id()
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["order", "document_id", "year", "reference", "doi", "value_s", "stat_s", "syst_plus_s", "syst_minus_s",
                "single_error_s", "printed", "footnote", "tecn", "comment", "method", "method_basis", "pdg_used",
                "status", "u_plus_s", "u_minus_s", "u_s", "pdg_chi2_printed", "primary_check"])
    for k, (ident, x, st, sp, sm, single, fn, tecn, comment, used) in enumerate(TABLE, 1):
        yy = int(ident.split()[-1])
        if single is not None:
            printed = f"{x} +- {single}"
        elif sp == sm:
            printed = f"{x} +- {st} +- {sp}"
        else:
            printed = f"{x} +- {st} +{sp} -{sm}"
        if used:
            status = "used in the average"
        elif fn in (8, 9):
            status = "withdrawn"
        elif comment.startswith("See ") or ident == "MAMPE 89":
            status = "superseded (" + comment + ")"
        else:
            status = "not used"
        r = rs[ident]
        ref, doi = REFS[ident]
        w.writerow([k, ident, 1900 + yy if yy > 50 else 2000 + yy, ref, doi, x, st or "", sp or "", sm or "",
                    single or "", printed, fn or "", tecn, comment, METHOD[ident][0], METHOD[ident][1],
                    "yes" if used else "no", status, repr(r["up"]), repr(r["um"]), repr(r["u"]),
                    PDG["ideogram_chi2"].get(ident, ""), PRIMARY.get(ident, "not read")])
    return out.getvalue()


def czarnecki_rows():
    """Each row of Czarnecki et al., Table I, against stat and syst in quadrature: (id, u computed, agrees).
    For PATTIE 18 they take the systematic error as 0.3 s, the mean of +0.4 and -0.2."""
    rs = by_id()
    out = []
    for ident, x, u in CZARNECKI["beam"] + CZARNECKI["trap"]:
        r = rs[ident]
        assert r["x"] == float(x), ident
        mine = math.hypot(0.7, 0.3) if ident == "PATTIE 18" else r["u"]
        out.append((ident, mine, abs(mine - float(u)) <= 0.5 * 10 ** -len(u.split(".")[1]) + 1e-12))
    return out


def check_2026():
    """Apply the PDG rule to the 2026 set (MUSEDINOVIC 25 for GONZALEZ 21) and return the result."""
    b = by_id()
    ident, x, st, sp, sm = NOTE_2026["new_row"][:5]
    up, um = math.hypot(float(st), float(sp)), math.hypot(float(st), float(sm))
    data = [dict(id=ident, x=float(x), up=up, um=um, u=(up + um) / 2)]
    data += [b[i] for i in members("a_bottle_pdg_used") if i != "GONZALEZ 21"]
    return wmean(data, "pdg")


def conditions():
    s = sets()
    r26 = check_2026()
    d = {
        "source": "Particle Data Group, S. Navas et al., Review of Particle Physics, Phys. Rev. D 110, 030001 "
                  "(2024), doi:10.1103/PhysRevD.110.030001; listing n MEAN LIFE",
        "where": {"values": "rpp2024-list-n.pdf, page 3", "footnotes_and_ideogram": "page 4",
                  "references": "pages 16 to 19", "averaging_rules": "rpp2024-rev-rpp-intro.pdf, Sec. 5.2.1 and "
                  "5.2.2, pages 14 and 15"},
        "read_on": READ_ON,
        "unit": "s",
        "uncertainty_note": "Statistical and systematic uncertainties are combined in quadrature, as PDG does. "
                            "'symmetric': u = (u+ + u-)/2 for each row. 'pdg': the asymmetric rule and the cutoff "
                            "of the scale factor of the PDG Introduction; it reproduces the printed numbers.",
        "pdg_printed": PDG,
        "footnotes": FOOTNOTES,
        "sets": s,
        "gap_bottle_minus_beam": {"what": "set a minus set b; u = sqrt(u_a^2 + u_b^2); ratio = difference/u. The "
                                          "'with_birge_scaling' variant multiplies u_a and u_b by their Birge "
                                          "ratios where these exceed 1 (only set a)", **gap(s)},
        "czarnecki2018_table1": {**CZARNECKI, "quadrature_computed_here_s": {k: v for k, v, _ in czarnecki_rows()},
                                 "note": "Every row agrees with stat and syst in quadrature to the printed digits "
                                         "except BYRNE 96: sqrt(3.0^2 + 3.8^2) = 4.84 s, printed 4.9 s."},
        "pdg_2025_update": "Same rows, average 878.4 +- 0.5 s, scale factor 1.8 and ideogram as 2024.",
        "pdg_2026_edition": {**NOTE_2026, "computed_here_with_pdg_rule": {
            k: r26[k] for k in ("weighted_mean_s", "u_s", "chi2", "pdg_cutoff_s", "pdg_rows_in_scale_factor",
                                "pdg_chi2_for_scale_factor", "pdg_scale_factor", "pdg_scaled_error_s")},
            "note": "STEYERL 12 (u = 2.052 s) lies above the cutoff 3 sqrt(8) u = 2.039 s in 2026, so PDG leaves "
                    "it out of the scale factor: chi2 19.7 over 7 rows, S = 1.8115. In 2024 the cutoff is "
                    "2.278 s and every row counts."},
        "wmean_input_note": "For a plain weighted mean take value_s and u_s of measurements.csv, grouped by method, "
                            "with pdg_used = yes for the bottle set and the document ids of set b for the beam set.",
        "source_sha256_as_read": SOURCES,
    }
    return json.dumps(d, indent=1, ensure_ascii=False) + "\n"


def contents():
    return {"measurements.csv": measurements_csv(), "conditions.json": conditions()}


def sha(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def rnd(v, places):
    return f"{v:.{places}f}"


def checks():
    assert len(TABLE) == 29 and len({t[0] for t in TABLE}) == 29
    assert set(REFS) == set(METHOD) == {t[0] for t in TABLE}
    assert sum(t[9] for t in TABLE) == 8
    assert all(METHOD[t[0]][0] == "bottle" for t in TABLE if t[9])
    s = sets()
    a = s["a_bottle_pdg_used"]["pdg"]
    # the printed average, error, scale factor, ideogram chi-square and confidence level, to the printed digits
    assert rnd(a["weighted_mean_s"], 1) == PDG["our_average_value_s"], a["weighted_mean_s"]
    assert rnd(a["pdg_scaled_error_s"], 1) == PDG["our_average_error_s"], a["pdg_scaled_error_s"]
    assert rnd(a["pdg_scale_factor"], 1) == PDG["scale_factor"], a["pdg_scale_factor"]
    assert len(a["pdg_rows_in_scale_factor"]) == 8
    assert rnd(a["chi2"], 1) == PDG["ideogram_chi2_total"], a["chi2"]
    # each term to the printed digit; PATTIE 18 is 0.847 here and printed 0.9, so allow 0.06
    for k, v in PDG["ideogram_chi2"].items():
        assert abs(a["chi2_terms"][k] - float(v)) < 0.06, (k, a["chi2_terms"][k])
    assert f"{a['p_value']:.4f}" == PDG["confidence_level"], a["p_value"]
    dd = s["d_used_plus_yue13"]["pdg"]
    assert rnd(dd["weighted_mean_s"], 1) == PDG["with_yue13"]["average_s"]
    assert rnd(dd["pdg_scaled_error_s"], 1) == PDG["with_yue13"]["error_s"]
    assert rnd(dd["pdg_scale_factor"], 1) == PDG["with_yue13"]["scale_factor"]
    # the beam average of Czarnecki et al., 888.0(2.0) s, and their rows in quadrature
    b = s["b_beam"]["symmetric"]
    assert rnd(b["weighted_mean_s"], 1) == CZARNECKI["beam_average"][0] and rnd(b["u_s"], 1) == "2.0"
    assert {k for k, _, _ in czarnecki_rows() if not _} == {"BYRNE 96"}
    # the 2026 edition: the API value to 1e-5 s and its scale factor to 1e-5
    r26 = check_2026()
    assert abs(r26["weighted_mean_s"] - float(NOTE_2026["api_value_s"])) < 1e-5, r26["weighted_mean_s"]
    assert abs(r26["pdg_scale_factor"] - float(NOTE_2026["api_scale_factor"])) < 1e-5, r26["pdg_scale_factor"]
    assert rnd(r26["pdg_chi2_for_scale_factor"], 1) == NOTE_2026["ideogram_chi2_total"]
    assert rnd(r26["weighted_mean_s"], 1) + " +- " + rnd(r26["pdg_scaled_error_s"], 1) == NOTE_2026["our_average"]


def write():
    checks()
    os.makedirs(OUT, exist_ok=True)
    for name, text in contents().items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf-8", newline="\n") as fh:
        for name in FILES:
            fh.write(f"{sha(os.path.join(OUT, name))}  extract/{name}\n")
    print(measurements_csv(), end="")


def check():
    checks()
    want = {}
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as fh:
        for line in fh:
            sm, name = line.split()
            want[name] = sm
    text = contents()
    for name in FILES:
        path = os.path.join(OUT, name)
        assert sha(path) == want[f"extract/{name}"], f"{name}: SHA256SUMS differs"
        with open(path, encoding="utf-8") as fh:
            assert fh.read() == text[name], f"{name}: differs from the table in fetch.py"
    print("ok: the extract matches SHA256SUMS and the table, and the checks against PDG 2024, PDG 2026 and "
          "Czarnecki et al. (2018) pass")


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        raw = r.read()
    time.sleep(3)
    return raw


def compare():
    bad = 0
    raw = get("https://pdg.lbl.gov/2024/listings/rpp2024-list-n.pdf")
    ok = hashlib.sha256(raw).hexdigest() == SOURCES["https://pdg.lbl.gov/2024/listings/rpp2024-list-n.pdf"]
    bad += not ok
    print("ok  " if ok else "DIFF", "PDG 2024 listing PDF, SHA-256 as read on", READ_ON)
    api = json.loads(get("https://pdgapi.lbl.gov/listings/S017T"))
    print("     PDG API edition", api.get("edition"))
    meas = {}
    for m in api["measurements"]:
        name = m["document_id"].split()
        meas[f"{name[0]} {name[1][-2:]}"] = m
    for (ident, x, st, sp, sm, single, fn, tecn, comment, used) in TABLE:
        m = meas.get(ident)
        if m is None:
            bad += 1
            print("DIFF", ident, "not in the API")
            continue
        v = m["measurement_values"][0]
        if single is not None:
            vals = [v["value"], v["error_positive"], v["error_negative"]]
            want = [float(x), float(single), float(single)]
        else:
            vals = [v["value"], v["stat_error_positive"], v["syst_error_positive"], v["syst_error_negative"]]
            want = [float(x), float(st), float(sp), float(sm)]
        ok = all(abs(p - q) < 1e-9 for p, q in zip(vals, want)) and m["publication_name"] == REFS[ident][0]
        bad += not ok
        note = "" if v["used_in_average"] == used else f" (used in the average: {used} in 2024, " \
                                                       f"{v['used_in_average']} in the API edition)"
        print("ok  " if ok else "DIFF", ident, v["value_text"], m["publication_name"] + note)
    ids = ",".join(["2106.10375", "1309.2623", "1707.01817", "1712.05663", "nucl-ex/0408009", "1412.7434",
                    "1802.01804"])
    text = get(f"https://export.arxiv.org/api/query?id_list={ids}&max_results=10").decode("utf-8", "replace")
    text = re.sub(r"\s+", " ", text)
    for label, pat in (("GONZALEZ 21", r"877\.75\\pm0\.28_\{\\text\{ stat\}\}\+0\.22/-0\.16"),
                       ("YUE 13", r"887\.7 \\pm 1\.2 \[\\textrm\{stat\}\] \\pm 1\.9"),
                       ("PATTIE 18", r"877\.7 \$\\pm\$ 0\.7 \(stat\) \+0\.4/-0\.2"),
                       ("SEREBROV 18", r"881\.5 \+/- 0\.7_stat \+/- 0\.6_syst"),
                       ("SEREBROV 05", r"878\.5 \+- 0\.7 stat\. \+- 0\.3 syst"),
                       ("EZHOV 18 (2014 preprint)", r"878\.3\\pm1\.9"),
                       ("CZARNECKI 18 trap average", r"879\.4\(6\)")):
        ok = re.search(pat, text) is not None
        bad += not ok
        print("ok  " if ok else "DIFF", "arXiv abstract", label)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    elif "--compare" in sys.argv:
        compare()
    else:
        write()
