"""Write the extract of Michelson's 100 measurements of the speed of light (Annapolis, 1879), and check it.

Source: A. A. Michelson, "Experimental determination of the velocity of light, made at the U.S. Naval Academy,
Annapolis", Astronomical Papers of the American Ephemeris and Nautical Almanac, Vol. I, Part III, pp. 109-145
(Washington, 1880; the volume is dated 1882). The 100 sets are the table of pp. 135-138, 25 sets to a page. The
formulae are on p. 133, the groupings of sets on p. 139, the discussion of errors on pp. 139-141 and the final
result on p. 141. Michelson's own revision is in "Supplementary measures of the velocities of white and colored
light in air, water, and carbon disulphide", Astronomical Papers Vol. II, Part IV, pp. 231-258 (1891), pp. 243-244.
Newcomb's list of results is in Astronomical Papers Vol. II, Part III, p. 202.

The table below was typed from the Project Gutenberg text of the paper (eBook 11753) and then read set by set
against the page scans of Vol. I at the Internet Archive (01Astronomicalpap00newcgoog). Where the two differ the
scan wins, and the note column says what the Gutenberg text has. Misprints of the scan are kept as values that
make sense, with the printed form in the note. Pages 202 and 243-244 of Vol. II were read in the scan
02aAstronomicalPapersPreparedForTheUse. SOURCES keeps the SHA-256 sum of each file as it was read on 2026-12-23.

The extract gives every printed column of each set, its order in time and its page, a second table with the
quantities recomputed from the printed columns by Michelson's formulae, his corrections with their numbers as
printed, his groupings of sets with the same groups recomputed here, and conditions.json with the mean, the sample
standard deviation and the standard uncertainty of the mean (unrounded), the final values as Michelson and Newcomb
print them, and the distance of each from c = 299792.458 km/s.

Run: python fetch.py             writes extract/*.csv and extract/conditions.json, then SHA256SUMS
     python fetch.py --check     checks the extract against SHA256SUMS and the table, and writes nothing
     python fetch.py --compare   downloads the Gutenberg text and the R data set morley again and compares them
                                 with the table
The script needs only the Python standard library.
"""
import csv
import hashlib
import io
import json
import math
import os
import sys
import time
import urllib.request
from decimal import Decimal, getcontext

getcontext().prec = 40
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("observations.csv", "recomputed.csv", "corrections.csv", "groups.csv", "conditions.json")
READ_ON = "2026-12-23"
C_SI = Decimal("299792.458")  # km/s, exact since 1983 (refs/cgpm1983.yaml)

# The table of pp. 135-138 in its printed order, which is the order in time. Columns as printed:
# date | distinctness of image (3 good, 2 fair, 1 poor) | temperature, Fahr. | position of deflected image |
# position of slit | displacement of image in divisions | difference between greatest and least values | B | Cor. |
# number of revolutions per second | radius of measurement, in feet | value of one turn of the screw |
# velocity of light in air, in kilometers | remarks
TABLE = """\
June 5|3|76|114.85|0.300|114.55|0.17|+1.423|-0.132|257.36|28.672|0.99614|299850|Electric light.
June 7|2|72|114.64|0.074|114.56|0.10|1.533|-0.084|257.52|28.655|0.99614|299740|P.M. Frame inclined at various angles.
June 7|2|72|114.58|0.074|114.50|0.08|1.533|-0.084|257.52|28.647|0.99614|299900|P.M. Frame inclined at various angles.
June 7|2|72|85.91|0.074|85.84|0.12|1.533|-0.084|193.14|28.647|0.99598|300070|P.M. Frame inclined at various angles.
June 7|2|72|85.97|0.074|85.89|0.07|1.533|-0.084|193.14|28.650|0.99598|299930|P.M. Frame inclined at various angles.
June 7|2|72|114.61|0.074|114.53|0.07|1.533|-0.084|257.42|28.650|0.99614|299850|P.M. Frame inclined at various angles.
June 9|3|83|114.54|0.074|114.47|0.07|1.533|-0.216|257.39|28.658|0.99614|299950|P.M. Frame inclined at various angles.
June 9|3|83|114.54|0.074|114.46|0.10|1.533|-0.216|257.39|28.658|0.99614|299980|P.M. Frame inclined at various angles.
June 9|3|83|114.57|0.074|114.47|0.08|1.533|-0.216|257.39|28.662|0.99614|299980|P.M. Frame inclined at various angles.
June 9|3|83|114.57|0.074|114.50|0.06|1.533|-0.216|257.39|28.660|0.99614|299880|P.M. Frame inclined at various angles.
June 9|2|83|114.61|0.074|114.53|0.13|1.533|-0.216|257.39|28.678|0.99614|300000|P.M. Frame inclined at various angles.
June 10|2|90|114.60|0.074|114.52|0.11|1.517|-0.300|257.29|28.685|0.99614|299980|P.M.
June 10|2|90|114.62|0.074|114.54|0.08|1.517|-0.300|257.29|28.685|0.99614|299930|P.M.
June 12|2|71|114.81|0.074|114.74|0.09|1.450|-0.072|257.45|28.690|0.99614|299650|A.M.
June 12|2|71|114.78|0.074|114.70|0.05|1.450|-0.072|257.45|28.690|0.99614|299760|A.M.
June 12|1|71|114.76|0.074|114.68|0.09|1.450|-0.072|257.45|28.690|0.99614|299810|A.M.
June 13|3|72|112.64|0.074|112.56|0.09|1.500|-0.084|257.49|28.172|0.99614|300000|A.M.
June 13|3|72|112.63|0.074|112.56|0.10|1.500|-0.084|257.49|28.172|0.99614|300000|A.M.
June 13|2|72|112.65|0.074|112.57|0.08|1.500|-0.084|257.49|28.172|0.99614|299960|A.M.
June 13|3|79|112.82|0.260|112.56|0.06|1.517|-0.168|257.42|28.178|0.99614|299960|P.M.
June 13|3|79|112.82|0.260|112.56|0.13|1.517|-0.168|257.42|28.178|0.99614|299960|P.M.
June 13|3|79|112.83|0.260|112.57|0.07|1.517|-0.168|257.42|28.178|0.99614|299940|P.M.
June 13|3|79|112.82|0.260|112.56|0.06|1.517|-0.168|257.42|28.178|0.99614|299960|P.M.
June 13|3|79|112.83|0.260|112.57|0.11|1.517|-0.168|257.42|28.178|0.99614|299940|P.M.
June 13|3|79|113.41|0.260|113.15|11|1.517|-0.168|258.70|28.152|0.99614|299880|P.M. Set micrometer and counted oscillations.
June 13|3|79|112.14|0.260|111.88|6|1.517|-0.168|255.69|28.152|0.99614|299800|Oscillations of image of revolving mirror.
June 14|1|64|112.83|0.260|112.57|0.12|1.500|+0.012|257.58|28.152|0.99614|299850|A.M.
June 14|1|64|112.83|0.260|112.57|0.05|1.517|+0.012|257.60|28.152|0.99614|299880|A.M.
June 14|1|65|112.81|0.260|112.55|0.11|1.517|0.000|257.59|28.152|0.99614|299900|A.M.
June 14|1|66|112.83|0.260|112.57|0.09|1.517|-0.012|257.57|28.152|0.99614|299840|A.M.
June 14|1|67|112.83|0.260|112.57|0.12|1.517|-0.024|257.56|28.152|0.99614|299830|A.M.
June 14|1|84|112.78|0.260|112.52|0.06|1.517|-0.228|257.36|28.159|0.99614|299790|P.M. Readings taken by Lieut. Nazro.
June 14|1|85|112.76|0.260|112.50|0.08|1.500|-0.240|257.33|28.159|0.99614|299810|P.M. Readings taken by Lieut. Nazro.
June 14|1|84|112.72|0.260|112.46|0.08|1.483|-0.228|257.32|28.159|0.99614|299880|P.M. Readings taken by Lieut. Nazro.
June 14|1|84|112.73|0.260|112.47|0.09|1.483|-0.228|257.32|28.159|0.99614|299880|P.M.
June 14|1|84|112.75|0.260|112.49|0.09|1.483|-0.228|257.32|28.159|0.99614|299830|P.M.
June 17|2|62|112.85|0.260|112.59|0.09|1.517|+0.036|257.62|28.149|0.99614|299800|A.M.
June 17|2|63|112.84|0.260|112.58|0.06|1.500|+0.024|257.59|28.149|0.99614|299790|A.M.
June 17|1|64|112.85|0.260|112.59|0.07|1.500|+0.012|257.58|28.149|0.99614|299760|A.M.
June 17|3|77|112.80|0.260|112.54|0.07|1.500|-0.144|257.43|28.157|0.99614|299800|P.M. Readings taken by Mr. Clason.
June 17|3|77|112.77|0.260|112.51|0.08|1.500|-0.144|257.43|28.157|0.99614|299880|P.M. Readings taken by Mr. Clason.
June 17|3|77|112.77|0.260|112.51|0.11|1.500|-0.144|257.43|28.157|0.99614|299880|P.M. Readings taken by Mr. Clason.
June 17|3|77|112.77|0.260|112.51|0.09|1.500|-0.144|257.43|28.157|0.99614|299880|P.M. Readings taken by Mr. Clason.
June 17|3|77|112.78|0.260|112.52|0.08|1.500|-0.144|257.43|28.157|0.99614|299860|P.M. Readings taken by Mr. Clason.
June 18|1|58|112.90|0.265|112.64|0.07|1.500|+0.084|257.65|28.150|0.99614|299720|A.M.
June 18|1|58|112.90|0.265|112.64|0.10|1.500|+0.084|257.65|28.150|0.99614|299720|A.M.
June 18|1|59|112.92|0.265|112.66|0.07|1.483|+0.072|257.62|28.150|0.99614|299620|A.M.
June 18|2|75|112.79|0.265|112.52|0.09|1.483|-0.120|257.43|28.158|0.99614|299860|P.M.
June 18|2|75|112.75|0.265|112.48|0.10|1.483|-0.120|257.43|28.158|0.99614|299970|P.M.
June 18|2|75|112.76|0.265|112.49|0.08|1.483|-0.120|257.43|28.158|0.99614|299950|P.M.
June 20|3|60|112.94|0.265|112.67|0.07|1.517|+0.063|257.65|28.172|0.99614|299880|A.M.
June 20|3|61|112.92|0.265|112.65|0.09|1.517|+0.048|257.63|28.172|0.99614|299910|A.M.
June 20|2|62|112.94|0.265|112.67|0.07|1.517|+0.036|257.62|28.172|0.99614|299850|A.M.
June 20|2|63|112.93|0.265|112.66|0.03|1.517|+0.024|257.61|28.172|0.99614|299870|A.M.
June 20|2|78|133.48|0.265|133.21|0.13|1.450|-0.156|257.36|33.345|0.99627|299840|P.M.
June 20|2|79|133.49|0.265|133.23|0.09|1.500|-0.168|257.40|33.345|0.99627|299840|P.M.
June 20|2|80|133.49|0.265|133.22|0.07|1.500|-0.180|257.39|33.345|0.99627|299850|P.M.
June 20|2|79|133.50|0.265|133.24|0.13|1.483|-0.168|257.39|33.345|0.99627|299840|P.M.
June 20|2|79|133.49|0.265|133.22|0.06|1.483|-0.168|257.38|33.345|0.99627|299840|P.M.
June 20|2|79|133.49|0.265|133.22|0.10|1.483|-0.168|257.38|33.345|0.99627|299840|P.M.
June 21|2|61|133.56|0.265|133.29|0.12|1.533|+0.048|257.65|33.332|0.99627|299890|A.M.
June 21|2|62|133.58|0.265|133.31|0.08|1.533|+0.036|257.64|33.332|0.99627|299810|A.M.
June 21|2|63|133.57|0.265|133.31|0.09|1.533|+0.024|257.63|33.332|0.99627|299810|A.M.
June 21|2|64|133.57|0.265|133.30|0.11|1.533|+0.012|257.61|33.332|0.99627|299820|A.M.
June 21|2|65|133.56|0.265|133.30|0.13|1.533|0.000|257.60|33.332|0.99627|299800|A.M.
June 21|3|80|133.48|0.265|133.21|0.06|1.533|-0.180|257.42|33.330|0.99627|299770|P.M.
June 21|3|81|133.46|0.265|133.19|0.10|1.500|-0.192|257.38|33.330|0.99627|299760|P.M.
June 21|3|82|133.46|0.265|133.20|0.05|1.500|-0.204|257.37|33.330|0.99627|299740|P.M.
June 21|3|82|133.46|0.265|133.20|0.08|1.517|-0.204|257.38|33.330|0.99627|299750|P.M.
June 21|3|81|133.46|0.265|133.19|0.08|1.500|-0.192|257.38|33.330|0.99627|299760|P.M.
June 23|3|89|133.43|0.265|133.16|0.08|1.542|-0.288|257.32|33.345|0.99627|299910|P.M.
June 23|3|89|133.42|0.265|133.15|0.06|1.550|-0.288|257.33|33.345|0.99627|299920|P.M.
June 23|3|90|133.43|0.265|133.17|0.09|1.550|-0.300|257.32|33.345|0.99627|299890|P.M.
June 23|3|90|133.43|0.265|133.16|0.07|1.533|-0.300|257.30|33.345|0.99627|299860|P.M.
June 23|3|90|133.42|0.265|133.16|0.07|1.517|-0.300|257.29|33.345|0.99627|299880|P.M.
June 24|3|72|133.47|0.265|133.20|0.15|1.517|-0.084|257.50|33.319|0.99627|299720|A.M.
June 24|3|73|133.44|0.265|133.17|0.04|1.517|-0.096|257.49|33.319|0.99627|299840|A.M.
June 24|3|74|133.42|0.265|133.16|0.11|1.517|-0.108|257.48|33.319|0.99627|299850|A.M.
June 24|3|75|133.42|0.265|133.16|0.06|1.517|-0.120|257.47|33.319|0.99627|299850|A.M.
June 24|3|76|133.44|0.265|133.18|0.10|1.517|-0.132|257.45|33.319|0.99627|299780|A.M.
June 26|2|86|133.42|0.265|133.15|0.05|1.508|-0.252|257.33|33.339|0.99627|299890|P.M.
June 26|2|86|133.44|0.265|133.17|0.08|1.508|-0.252|257.33|33.339|0.99627|299840|P.M.
June 27|3|73|133.49|0.265|133.22|0.11|1.483|-0.096|257.46|33.328|0.99627|299780|A.M.
June 27|3|74|133.47|0.265|133.20|0.06|1.483|-0.108|257.44|33.328|0.99627|299810|A.M.
June 27|3|75|133.47|0.265|133.21|0.09|1.483|-0.120|257.43|33.328|0.99627|299760|A.M.
June 27|3|75|133.45|0.265|133.19|0.09|1.467|-0.120|257.42|33.328|0.99627|299810|A.M.
June 27|3|76|133.47|0.265|133.20|0.08|1.483|-0.132|257.42|33.328|0.99627|299790|A.M.
June 27|3|76|133.45|0.265|133.19|0.10|1.483|-0.132|257.42|33.328|0.99627|299810|A.M.
June 30|2|85|35.32|135.00|99.68|0.05|1.500|-0.240|193.00|33.274|0.99645|299820|P.M. Mirror inverted.
June 30|2|86|35.34|135.00|99.67|0.06|1.508|-0.252|193.00|33.274|0.99645|299850|P.M. Mirror inverted.
June 30|2|86|35.34|135.00|99.66|0.10|1.508|-0.252|193.00|33.274|0.99645|299870|P.M. Mirror inverted.
June 30|2|86|35.34|135.00|99.66|0.09|1.517|-0.252|193.00|33.274|0.99645|299870|P.M. Mirror inverted.
July 1|2|83|02.17|135.145|132.98|0.07|1.500|-0.216|257.35|33.282|0.99627|299810|P.M. Mirror inverted.
July 1|2|84|02.15|135.145|133.00|0.09|1.500|-0.228|257.34|33.282|0.99627|299740|P.M. Mirror inverted.
July 1|2|86|02.14|135.145|133.01|0.06|1.467|-0.252|257.28|33.311|0.99627|299810|P.M. Mirror inverted.
July 1|2|86|02.14|135.145|133.00|0.08|1.467|-0.252|257.28|33.311|0.99627|299940|P.M. Mirror inverted.
July 2|3|86|99.85|0.400|99.45|0.05|1.450|-0.252|192.95|33.205|0.99606|299950|P.M. Mirror erect.
July 2|3|86|66.74|0.400|66.34|0.03|1.450|-0.252|128.63|33.205|0.99586|299800|P.M. Mirror erect.
July 2|3|86|50.16|0.400|47.96|0.07|1.467|-0.252|96.48|33.205|0.99580|299810|P.M. Mirror erect.
July 2|3|85|33.57|0.400|33.17|0.06|1.450|-0.240|64.32|33.205|0.99574|299870|P.M. Mirror erect.
"""

# What the scan prints where the table above or the Gutenberg text differs from it, and printed numbers that do
# not agree with the other columns. Keys are the order of the set (1 to 100).
NOTES = {
    5: "Gutenberg text has O.07 for the difference 0.07.",
    6: "Gutenberg text has 114-53 for 114.53. The printed n 257.42 does not equal 256.070 + 1.533 - 0.084 = "
       "257.519, which the other sets of June 7 print as 257.52; the printed V fits n = 257.52.",
    9: "The printed displacement 114.47 does not equal 114.57 - 0.074 = 114.496.",
    25: "Micrometer fixed at 113.41; the speed of rotation was measured by counting 60 oscillations of the image "
        "of the revolving mirror (p. 139). The difference column holds 11, a difference in seconds.",
    26: "Micrometer fixed at 112.14, as set 25. The difference column holds 6, a difference in seconds.",
    36: "The scan prints the radius 28.159; the Gutenberg text has 28.129.",
    40: "Gutenberg text has 257-43 for 257.43.",
    44: "The scan and the Gutenberg text print n as 257 43, with no point.",
    47: "Least value of the table. Michelson prints least value 299650 on p. 139.",
    48: "Gutenberg text has 257-43 for 257.43.",
    49: "Gutenberg text has 257-43 for 257.43.",
    50: "Gutenberg text has 257-43 for 257.43.",
    51: "The scan prints the value of one turn of the screw as 9.99614 (the Gutenberg text has 0.99614). The "
        "printed Cor. +0.063 does not equal 0.012 x (65 - 60) = 0.060.",
    68: "The scan prints the value of one turn of the screw as 9.99627 (the Gutenberg text has 0.99627).",
    99: "The printed displacement 47.96 does not equal 50.16 - 0.400 = 49.76; the printed V fits 49.76.",
}

# Michelson's corrections and constants, with the numbers as printed, Vol. I unless the page says Vol. II.
# (quantity, value as printed, unit, page, what it is)
CORRECTIONS = [
    ("preliminary result 1878", "186500 ± 300", "miles per second", "115",
     "Mean of the preliminary experiments of 1878, printed also as 300140 kilometers per second."),
    ("preliminary result 1878", "300140", "km/s", "115", "The same mean in kilometers per second."),
    ("steel tape, corrected length", "100.006", "feet", "125", "Length of the nominal 100 foot tape after its "
     "comparison with the copy of the standard yard."),
    ("correction for length of tape", "+0.12", "feet", "127", "Correction to the distance for the tape length."),
    ("correction for stretch of tape", "+0.33", "feet", "128", "Correction for the whole distance; the stretch "
     "for 10 pounds is 5.1 mm = 0.0167 feet per tape length."),
    ("mean of five measurements of the distance", "1985.082", "feet", "128",
     "Caps of the piers; allowance made for temperature in each measurement."),
    ("cap of pier to revolving mirror", "+.70", "feet", "128", "Added to the mean distance."),
    ("true distance between mirrors", "1986.23", "feet", "128", "1985.082 + .70 + .33 + .12 = 1986.232, printed to two decimals."),
    ("D, twice the distance between the mirrors", "3972.46", "feet", "133", "Used in the formulae."),
    ("rate of standard Ut3 fork, first determination", "256.072", "vibrations per second at 65° Fahr.", "129",
     "Mean of the first determination; repeated as the result of the first determination on p. 132."),
    ("rate of standard fork, second determination", "256.094", "vibrations per second", "132",
     "Mean of the second determination before the correction for support and scrape."),
    ("effect of support and scrape", "- .026", "vibrations per second", "132",
     "Correction applied to the second determination, giving the corrected mean 256.068."),
    ("rate of standard fork, final value", "256.070", "vibrations per second at 65° Fahr.", "132",
     "Mean of 256.072 and 256.068; used in the formulae of p. 133."),
    ("rate of standard fork including earlier work", "256.089", "vibrations per second", "132",
     "Mean if earlier work and Mayer's first result are included; Michelson does not use it."),
    ("log sec alpha", ".00008", "", "133", "Included in log c′; alpha is the inclination of the plane of "
     "rotation, tan alpha = 0.02 (0.015 in the last twelve observations)."),
    ("log c′", ".51607", "", "133", "Constant of formula (3), tan phi = c′ d T / r; .51603 in the last twelve "
     "observations. The characteristic is not printed; tan phi comes out right with log c′ = .51607 - 3."),
    ("log c", ".49670", "", "133", "Constant of formula (4), V = c n / phi in seconds of arc, with V in km/s. "
     "The characteristic is not printed; V comes out right with log c = 6.49670."),
    ("error of D", ".00004", "fraction of the result", "140", "Greatest error due to the distance."),
    ("probable error of the fork rate", ".000016", "fraction of the result", "140", ""),
    ("error of n", ".00002", "fraction of the result", "140", "The error in the measurement of n was less "
     "than this."),
    ("error of the value of one turn of the screw", ".00005", "fraction of the result", "140", ""),
    ("error of r", ".00004", "fraction of the result", "141", "Greatest error of the radius, as for D."),
    ("temperature correction to tan phi", "-.000003 t", "per degree Fahr.", "141",
     "Screw -.0000066, brass scale +.0000105, steel tape +.0000066 per degree."),
    ("temperature difference", "75.6-62.5 = 13.1", "degrees Fahr.", "141",
     "Average temperature of the experiments minus 62.5."),
    ("correction to phi", "-.000003×13.1 = -.00004", "fraction", "141",
     "phi is divided by 1.00004, so the result is multiplied by 1.00004."),
    ("correction for temperature", "+12", "km/s", "141", "Added to the mean of the table. Michelson withdrew it "
     "in 1891 (Vol. II, p. 243)."),
    ("greatest error of phi", ".00009", "fraction of the result", "141", "Excluding the temperature correction."),
    ("total constant error", ".00015", "fraction of the result", "141",
     "In the most unfavorable case, all errors in the same direction."),
    ("probable error of the result", ".00002", "fraction of the result", "141", ""),
    ("limiting value of the error of the final result", "±.00017", "fraction of the result", "141",
     "Total constant error plus the probable error."),
    ("limiting error", "±51", "km/s", "141", "The same in kilometers per second."),
    ("correction for vacuo", "+80", "km/s", "141", "Speed in air times the index of refraction of air at the "
     "temperature of the experiments."),
    ("mean value of V from the tables", "299852", "km/s in air", "141", ""),
    ("velocity of light in air", "299864", "km/s", "141", "299852 + 12."),
    ("velocity of light in vacuo", "299944±51", "km/s", "141", "299864 + 80."),
    ("final value", "299940", "km/s", "141", "Printed also as 186380 miles per second."),
    ("final value", "186380", "miles per second", "141", ""),
    ("first error of 1879", "hypothenuse", "", "Vol. II, 243", "In measuring r the hypothenuse of a triangle "
     "was measured instead of the base."),
    ("second error of 1879", "correction on page 141 for phi", "", "Vol. II, 243",
     "The correction on page 141 for phi should be omitted."),
    ("correction for the two errors", "34", "km/s", "Vol. II, 244", "Reduces the result by 34 kilometers."),
    ("revised result of 1879", "299910 ± 50", "km/s", "Vol. II, 244", "Printed as the previous result, beside "
     "the present result 299853 ± 60 of Cleveland, 1882."),
]

# The groupings of p. 139: (group as printed, number of sets printed, V printed)
GROUPS = [
    ("Electric light (1 set)", 1, "299850"),
    ("Set micrometer counting oscillations (2)", 2, "299840"),
    ("Readings taken by Lieutenant Nazro (3)", 3, "299830"),
    ("Readings taken by Mr. Clason (5)", 5, "299860"),
    ("Mirror inverted (8)", 8, "299840"),
    ("Speed of rotation, 192 (7)", 7, "299990"),
    ("Speed of rotation, 128 (1)", 1, "299800"),
    ("Speed of rotation, 96 (1)", 1, "299810"),
    ("Speed of rotation, 64 (1)", 1, "299870"),
    ("Radius, 28.5 feet (54)", 54, "299870"),
    ("Radius, 33.3 feet (46)", 46, "299830"),
    ("Highest temperature, 90° Fahr. (5)", 5, "299910"),
    ("Mean of lowest temperatures, 60° Fahr. (7)", 7, "299800"),
    ("Image, good (46)", 46, "299860"),
    ("Image, fair (39)", 39, "299860"),
    ("Image, poor (15)", 15, "299810"),
    ("Frame, inclined (5)", 5, "299960"),
]
SUMMARY_P139 = {
    "greatest_value": "300070",
    "least_value": "299650",
    "mean_value": "299852",
    "average_difference_from_mean": "60",
    "value_found_for_pi": "3.26",
    "probable_error": "± 5",
}

# Newcomb, Astronomical Papers Vol. II, Part III, p. 202 (read in the scan): velocities of light in vacuo, km/s
NEWCOMB_P202 = [
    ("Michelson, at Naval Academy, in 1879", "299910"),
    ("Michelson, at Cleveland, 1882", "299853"),
    ("Newcomb, at Washington, 1882, using only results supposed to be nearly free from constant errors", "299860"),
    ("Newcomb, including all determinations", "299810"),
    ("Foucault, at Paris, in 1862", "298000"),
    ("Cornu, at Paris, in 1874", "298500"),
    ("Cornu, at Paris, second determination, made in 1878", "300400"),
    ("This last result, as discussed by Listing", "299990"),
    ("Young and Forbes, 1880-'81", "301382"),
    ("Newcomb's most probable result, velocity of light in vacuo", "299860 ± 30"),
]

GUTENBERG = "https://www.gutenberg.org/ebooks/11753.txt.utf-8"
MORLEY = "https://vincentarelbundock.github.io/Rdatasets/csv/datasets/morley.csv"
# The files read on READ_ON and their SHA-256 sums.
SOURCES = {
    GUTENBERG: "5b58495b9c65c6b56c727981552ef12de165dc74d1ffb1e079ff5c4e7099cabc",
    "https://www.gutenberg.org/cache/epub/11753/pg11753-images.html":
        "eb32fda05729adb62903a78506b734ded7abcdc6deb94d16e19e68d06196f7f0",
    "https://archive.org/download/01Astronomicalpap00newcgoog/01-astronomicalpap00newcgoog.pdf":
        "cc00ba80efade0ae3c6eb4388a3a58f9a21b6bf91c19d02b75915149c2df8811",
    "https://archive.org/download/01Astronomicalpap00newcgoog/01-astronomicalpap00newcgoog_djvu.txt":
        "a9944b827f6a80074d4f8f487e21d491d419ce34de939f8da328bb6827dc22ce",
    "https://archive.org/download/02aAstronomicalPapersPreparedForTheUse/02a-Astronomical_Papers_Prepared_for_the_use.pdf":
        "20955cd4c9f881673352259a3059cbaedc99ba7fff1ec169eea138a4c08ab4a6",
    "https://archive.org/download/02aAstronomicalPapersPreparedForTheUse/02a-Astronomical_Papers_Prepared_for_the_use_djvu.txt":
        "c92e3228b1b89ae072e9835b238e9774ab2639644aba75e7e78be5ce021d03f4",
    MORLEY: "a351aa18c2cc85e25c3f8f2496ac4af35e87c7c0b79304422337f3957df110de",
    "https://vincentarelbundock.github.io/Rdatasets/doc/datasets/morley.html":
        "cd5e958a236efaca55bf2669b1ae8b05ea376f5ab2f9c5e103ae5159f9a3001a",
    "https://search.r-project.org/CRAN/refmans/HistData/html/Michelson.html":
        "f18560f17cccbd57fe3469227ff591bac7408207ba378c3669d871c9fc08473e",
    "https://sas.uwaterloo.ca/~rwoldfor/papers/sci-method/paperrev.pdf":
        "6f0153009ae3f2f0ea04daf43c14d7a6940dba5bc5efe311b7eb7c1dd94643e7",
}

MONTH = {"June": 6, "July": 7}
LAST_TWELVE = range(89, 101)
RATIOS = (Decimal(1), Decimal(3) / 4, Decimal(1) / 2, Decimal(3) / 8, Decimal(1) / 4)


def rows():
    out = []
    for i, line in enumerate(TABLE.splitlines(), 1):
        f = line.split("|")
        assert len(f) == 14, i
        mon, day = f[0].split()
        out.append({
            "order": i, "page": 135 + (i - 1) // 25, "date": f"1879-{MONTH[mon]:02d}-{int(day):02d}",
            "date_printed": f[0], "distinctness": int(f[1]), "temperature_F": int(f[2]), "deflected": f[3],
            "slit": f[4], "displacement": f[5], "difference": f[6], "B": f[7], "Cor": f[8], "n": f[9],
            "radius_ft": f[10], "screw_turn": f[11], "V": int(f[12]), "remarks": f[13], "note": NOTES.get(i, ""),
        })
    return out


def v_recomputed(r):
    """V in km/s from the printed displacement, screw value, radius and n, by formulae (3) and (4) of p. 133."""
    log_c1 = 0.51603 if r["order"] in LAST_TWELVE else 0.51607
    tan_phi = 10 ** (log_c1 - 3) * float(r["displacement"]) * float(r["screw_turn"]) / float(r["radius_ft"])
    phi_seconds = math.degrees(math.atan(tan_phi)) * 3600
    return 10 ** 6.49670 * float(r["n"]) / phi_seconds


def recomputed(r):
    n_fork = Decimal("256.070") + Decimal(r["B"]) + Decimal(r["Cor"])
    ratio = Decimal(r["n"]) / n_fork
    nearest = min(RATIOS, key=lambda k: abs(ratio - k))
    v = v_recomputed(r)
    return {
        "V_recomputed": v,
        "V_recomputed_minus_printed": v - r["V"],
        "displacement_from_positions": abs(Decimal(r["deflected"]) - Decimal(r["slit"])),
        "Cor_from_temperature": Decimal("0.012") * (65 - r["temperature_F"]),
        "fork_rate": n_fork,
        "n_over_fork_rate": ratio,
        "nearest_ratio": nearest,
    }


def stats(values):
    n = len(values)
    vs = [Decimal(v) for v in values]
    mean = sum(vs) / n
    ss = sum((v - mean) ** 2 for v in vs)
    sd = (ss / (n - 1)).sqrt()
    return {"n": n, "mean": mean, "sd": sd, "sem": sd / Decimal(n).sqrt(),
            "sd_population": (ss / n).sqrt(), "mean_abs_dev": sum(abs(v - mean) for v in vs) / n,
            "min": min(values), "max": max(values)}


def group_rows(rs):
    """The sets of each group of p. 139 as they can be read from the table, or None where the table does not
    say which sets Michelson took."""
    def where(pred):
        return [r["order"] for r in rs if pred(r)]
    return {
        "Electric light (1 set)": where(lambda r: r["remarks"].startswith("Electric light")),
        "Set micrometer counting oscillations (2)": [25, 26],
        "Readings taken by Lieutenant Nazro (3)": where(lambda r: "Nazro" in r["remarks"]),
        "Readings taken by Mr. Clason (5)": where(lambda r: "Clason" in r["remarks"]),
        "Mirror inverted (8)": where(lambda r: "inverted" in r["remarks"]),
        "Speed of rotation, 192 (7)": where(lambda r: 190 < float(r["n"]) < 200),
        "Speed of rotation, 128 (1)": where(lambda r: 120 < float(r["n"]) < 130),
        "Speed of rotation, 96 (1)": where(lambda r: 90 < float(r["n"]) < 100),
        "Speed of rotation, 64 (1)": where(lambda r: 60 < float(r["n"]) < 70),
        "Radius, 28.5 feet (54)": where(lambda r: float(r["radius_ft"]) < 30),
        "Radius, 33.3 feet (46)": where(lambda r: float(r["radius_ft"]) > 30),
        "Highest temperature, 90° Fahr. (5)": where(lambda r: r["temperature_F"] == 90),
        "Mean of lowest temperatures, 60° Fahr. (7)": None,
        "Image, good (46)": where(lambda r: r["distinctness"] == 3),
        "Image, fair (39)": where(lambda r: r["distinctness"] == 2),
        "Image, poor (15)": where(lambda r: r["distinctness"] == 1),
        "Frame, inclined (5)": where(lambda r: r["date"] == "1879-06-09"),
    }


GROUP_NOTES = {
    "Speed of rotation, 192 (7)": "The seven sets with n near 193 give 299908.57; p. 139 prints 299990.",
    "Mean of lowest temperatures, 60° Fahr. (7)": "",  # filled in by groups_csv
    "Frame, inclined (5)": "The remark 'Frame inclined at various angles' is printed on the ten sets of June 7 "
                           "and June 9; the five sets of June 9 give the printed count and mean.",
}


def lowest_temperature_candidates(rs):
    """The six sets at 58 to 61 F, with each of the three sets at 62 F as the seventh."""
    six = [r for r in rs if r["temperature_F"] <= 61]
    out = []
    for r62 in (r for r in rs if r["temperature_F"] == 62):
        seven = six + [r62]
        out.append((r62["order"], [r["order"] for r in seven], sum(Decimal(r["V"]) for r in seven) / 7))
    return out


def observations_csv():
    f = io.StringIO()
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["order", "page", "date", "date_printed", "distinctness", "temperature_F", "deflected_image",
                "slit", "displacement", "difference_greatest_least", "B", "Cor", "n_rev_per_s", "radius_ft",
                "screw_turn", "V_air_km_s", "remarks", "note"])
    for r in rows():
        w.writerow([r["order"], r["page"], r["date"], r["date_printed"], r["distinctness"], r["temperature_F"],
                    r["deflected"], r["slit"], r["displacement"], r["difference"], r["B"], r["Cor"], r["n"],
                    r["radius_ft"], r["screw_turn"], r["V"], r["remarks"], r["note"]])
    return f.getvalue()


def recomputed_csv():
    f = io.StringIO()
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["order", "V_air_km_s", "V_recomputed", "V_recomputed_minus_printed", "displacement",
                "displacement_from_positions", "Cor", "Cor_from_temperature", "n_rev_per_s", "fork_rate",
                "n_over_fork_rate", "nearest_ratio"])
    for r in rows():
        c = recomputed(r)
        w.writerow([r["order"], r["V"], repr(c["V_recomputed"]), repr(c["V_recomputed_minus_printed"]),
                    r["displacement"], c["displacement_from_positions"], r["Cor"], c["Cor_from_temperature"],
                    r["n"], c["fork_rate"], c["n_over_fork_rate"], c["nearest_ratio"]])
    return f.getvalue()


def corrections_csv():
    f = io.StringIO()
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["number", "quantity", "value_printed", "unit", "page", "what"])
    for i, (q, v, u, p, what) in enumerate(CORRECTIONS, 1):
        w.writerow([i, q, v, u, p, what])
    return f.getvalue()


def groups_csv():
    rs = rows()
    byo = {r["order"]: r for r in rs}
    f = io.StringIO()
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["group_printed", "sets_printed", "V_printed", "sets_here", "orders_here", "mean_here",
                "agrees_to_10_km_s", "note"])
    for label, count, vp in GROUPS:
        orders = group_rows(rs)[label]
        note = GROUP_NOTES.get(label, "")
        if orders is None:
            cands = lowest_temperature_candidates(rs)
            note = ("Michelson does not say which seven sets. The six sets at 58 to 61 F are " +
                    " ".join(str(o) for o in cands[0][1][:6]) + "; with a set at 62 F as the seventh the mean is " +
                    "; ".join(f"{m} (set {o})" for o, _, m in cands) + ".")
            w.writerow([label, count, vp, "", "", "", "", note])
            continue
        mean = sum(Decimal(byo[o]["V"]) for o in orders) / len(orders)
        agrees = len(orders) == count and abs(mean - Decimal(vp)) <= 5
        w.writerow([label, count, vp, len(orders), " ".join(map(str, orders)), mean, "yes" if agrees else "no",
                    note])
    return f.getvalue()


def conditions():
    rs = rows()
    s = stats([r["V"] for r in rs])
    final, limit = Decimal(299944), Decimal(51)
    revised, revised_u = Decimal(299910), Decimal(50)
    d = {
        "source": "A. A. Michelson, Experimental determination of the velocity of light, made at the U.S. Naval "
                  "Academy, Annapolis. Astronomical Papers of the American Ephemeris and Nautical Almanac, Vol. I, "
                  "Part III, pp. 109-145 (1880). Table of the 100 sets: pp. 135-138.",
        "read_on": READ_ON,
        "unit": "km/s; V is the velocity of light in air as printed in the table",
        "dates": "1879-06-05 to 1879-07-02, at the U.S. Naval Academy, Annapolis",
        "computed_here": {
            "n": s["n"],
            "mean_V_air": str(s["mean"]),
            "sample_sd": str(s["sd"]),
            "standard_uncertainty_of_mean": str(s["sem"]),
            "population_sd": str(s["sd_population"]),
            "mean_absolute_deviation": str(s["mean_abs_dev"]),
            "probable_error_of_mean_0.6745_sem": str(Decimal("0.6745") * s["sem"]),
            "min_V": s["min"],
            "max_V": s["max"],
            "sets_where_recomputed_V_differs_from_printed_by_more_than_15_km_s":
                [r["order"] for r in rs if abs(recomputed(r)["V_recomputed_minus_printed"]) > 15],
        },
        "printed_p139": SUMMARY_P139,
        "michelson_final_p141": {
            "mean_value_of_V_from_tables": "299852",
            "correction_for_temperature": "+12",
            "velocity_in_air": "299864",
            "correction_for_vacuo": "80",
            "velocity_in_vacuo": "299944",
            "uncertainty": "51",
            "uncertainty_kind": "limiting value of the error: total constant error in the most unfavorable case "
                                "(.00015) plus the probable error of the result (.00002), = ±.00017 of the result "
                                "(p. 141). Not a standard uncertainty.",
            "final_value_rounded": "299940 kilometers per second, or 186380 miles per second",
        },
        "michelson_revision_1891": {
            "source": "A. A. Michelson, Supplementary measures of the velocities of white and colored light in air, "
                      "water, and carbon disulphide. Astronomical Papers Vol. II, Part IV, pp. 231-258 (1891).",
            "errors_p243": "In the previous work two errors were committed; 1st, in neglecting to make allowance for "
                           "the fact that in measuring r the hypothenuse of a triangle was measured instead of the "
                           "base; 2d, the correction on page 141 for φ should be omitted.",
            "p244": "The correction for these two errors reduces the result by 34 kilometers, making Previous result "
                    "299910 ± 50, Present result 299853 ± 60.",
            "cleveland_1882_p243": "weighted mean 299771 (air), probable error ± 12; reduction to vacuum +82; final "
                                   "result 299853 ± 60 kilometers; the total error is less than 60 kilometers",
            "note": "The 1891 text does not split the 34 km between the two errors. The withdrawn correction for "
                    "φ is the +12 km of Vol. I p. 141, so the hypothenuse error alone would be 22 km "
                    "(computed here, not printed).",
        },
        "newcomb_1891_p202": {
            "source": "S. Newcomb, Measures of the velocity of light made under the direction of the Secretary of the "
                      "Navy during the years 1880-1882. Astronomical Papers Vol. II, Part III, pp. 107-230, p. 202.",
            "text": "Professor Michelson's result at the Naval Academy was given in Vol. I, p. 141, as 299944. But he "
                    "reports (see post) that two errors were committed, which together made the result too great by "
                    "34 kilometers, and that it should have been 299910.",
            "velocities_in_vacuo_km_s": dict(NEWCOMB_P202),
        },
        "modern_value": {"c": str(C_SI), "unit": "km/s", "status": "exact, by the definition of the metre of 1983"},
        "distance_from_c": {
            "final_299944_minus_c": str(final - C_SI),
            "in_units_of_limiting_error_51": str((final - C_SI) / limit),
            "in_units_of_sem": str((final - C_SI) / s["sem"]),
            "revised_299910_minus_c": str(revised - C_SI),
            "revised_in_units_of_50": str((revised - C_SI) / revised_u),
            "revised_in_units_of_sem": str((revised - C_SI) / s["sem"]),
        },
        "air_comparison": {
            "histdata_true_value_in_air": "299734.5",
            "histdata_text": "The \"true\" value is taken to be 734.5, arrived at by taking the \"true\" speed of light "
                             "in a vacuum to be 299,792.5 km/sec, and adjusting for the velocity in air.",
            "mean_minus_734.5": str(s["mean"] - Decimal("299734.5")),
            "in_units_of_sem": str((s["mean"] - Decimal("299734.5")) / s["sem"]),
        },
        "mackay_oldford_2000": {
            "source": "R. J. MacKay and R. W. Oldford, Scientific method, statistical method and the speed of light, "
                      "Working Paper 2000-02, University of Waterloo, pp. 27-28 (published in Statistical Science 15(3), "
                      "doi:10.1214/ss/1009212817; the published version was not read).",
            "ci95_mean_air": "299852.3 ± 15.7",
            "ci95_vacuo": "299944.3 ± 15.7",
            "on_michelson_error": "The error is based on a worse case scenario, combining probable errors based on "
                                  "the estimated standard deviations of replicate determinations and maximal "
                                  "systematic error (p. 27).",
            "on_why_high": "We can find no reason in the paper as to why there is such a relatively large error in "
                           "Michelson's final reported speed. Note that the defined true value is well outside both "
                           "the confidence interval and Michelson's interval of plausible values (p. 28).",
        },
        "why_high": [
            "Michelson himself (Vol. II, pp. 243-244, 1891): r was measured along the hypothenuse instead of the "
            "base, and the temperature correction of p. 141 should be omitted; together these lower the result by "
            "34 km/s to 299910 ± 50. Newcomb repeats this (Vol. II, p. 202).",
            "After the revision 299910 is still 117.542 km/s above c. No source read here names a cause for this "
            "rest. MacKay and Oldford (2000, p. 28) say they find no reason in the paper.",
            "Henrion and Fischhoff (Am. J. Phys. 54 (1986) p. 793) note that the measurements from 1876 to 1902 "
            "overestimated c by about 70 km/s; they do not give a cause for the 1879 value.",
        ],
        "comparison": {
            "R_morley": "morley (R datasets, from Weekes 1986 and Stigler 1977 Table 6) holds Speed = V - 299000 in "
                        "5 experiments of 20 runs; see --compare.",
            "HistData_Michelson": "HistData::Michelson gives the 100 values in time order; MichelsonSets, Stigler's "
                                  "5 sets of 20, starts 850 850 1000 810 960 800 830 830 880 720, which is not the "
                                  "time order of the table. Stigler 1977 Table 6 itself was not read.",
        },
        "source_sha256_as_read": SOURCES,
        "notes": [
            "The table is typed from the Project Gutenberg text and read against the scan set by set; the note column "
            "of observations.csv lists every place where they differ and every printed number that disagrees with "
            "the other columns.",
            "Least value: the table has 299620 (set 47, June 18 A.M.), but p. 139 prints least value 299650, which "
            "is set 14.",
            "Speed of rotation 192: the seven sets with n near 193 average 299908.57, but p. 139 prints 299990.",
            "Average difference from mean: the table gives 61.24 about the mean 299852.4; p. 139 prints 60.",
            "Value found for π, 3.26 (p. 139): Michelson does not say how he found it, so it is not recomputed.",
            "Sets 25 and 26 measured the speed of rotation with the micrometer fixed, so their printed n is not the "
            "fork rate times a simple ratio, and V recomputed from the printed columns does not give their printed V.",
            "The last twelve observations (sets 89 to 100) use log c′ = .51603 and tan alpha = 0.015.",
        ],
    }
    return json.dumps(d, indent=1, ensure_ascii=False, default=str) + "\n"


def contents():
    return {"observations.csv": observations_csv(), "recomputed.csv": recomputed_csv(),
            "corrections.csv": corrections_csv(), "groups.csv": groups_csv(), "conditions.json": conditions()}


def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def checks():
    rs = rows()
    assert len(rs) == 100
    assert [r["page"] for r in rs].count(135) == 25 and rs[-1]["page"] == 138
    assert [r["date"] for r in rs] == sorted(r["date"] for r in rs)
    s = stats([r["V"] for r in rs])
    assert round(s["mean"]) == int(SUMMARY_P139["mean_value"])
    assert s["max"] == int(SUMMARY_P139["greatest_value"])
    assert s["min"] == 299620 and int(SUMMARY_P139["least_value"]) == 299650  # the printed least value differs
    assert s["mean_abs_dev"] == Decimal("61.24")  # p. 139 prints 60
    assert round(Decimal("0.6745") * s["sem"]) == 5  # the printed probable error ± 5
    # the printed mean and corrections add up
    assert 299852 + 12 == 299864 and 299864 + 80 == 299944 and 299944 - 34 == 299910
    total = Decimal("1985.082") + Decimal(".70") + Decimal(".33") + Decimal(".12")
    assert total == Decimal("1986.232") and round(total, 2) == Decimal("1986.23")
    assert Decimal("1986.23") * 2 == Decimal("3972.46")
    assert Decimal("256.094") - Decimal(".026") == Decimal("256.068")
    assert (Decimal("256.072") + Decimal("256.068")) / 2 == Decimal("256.070")
    # recomputation: all but the sets in the notes agree with the printed columns
    odd_disp, odd_cor, odd_ratio, big_v = [], [], [], []
    for r in rs:
        c = recomputed(r)
        if abs(c["displacement_from_positions"] - Decimal(r["displacement"])) > Decimal("0.0151"):
            odd_disp.append(r["order"])
        if c["Cor_from_temperature"] != Decimal(r["Cor"]):
            odd_cor.append(r["order"])
        if abs(c["n_over_fork_rate"] - c["nearest_ratio"]) > Decimal("0.0003"):
            odd_ratio.append(r["order"])
        if abs(c["V_recomputed_minus_printed"]) > 40:
            big_v.append(r["order"])
    assert odd_disp == [9, 99], odd_disp
    assert odd_cor == [51], odd_cor
    assert odd_ratio == [6, 25, 26], odd_ratio
    assert big_v == [2, 6, 25, 26, 76, 95, 99], big_v
    # the groups of p. 139 whose sets can be read from the table
    gr = group_rows(rs)
    byo = {r["order"]: r for r in rs}
    for label, count, vp in GROUPS:
        orders = gr[label]
        if orders is None:
            continue
        mean = sum(Decimal(byo[o]["V"]) for o in orders) / len(orders)
        ok = len(orders) == count and abs(mean - Decimal(vp)) <= 5
        assert ok == (label != "Speed of rotation, 192 (7)"), (label, len(orders), mean)
    cands = lowest_temperature_candidates(rs)
    assert sum(abs(m - 299800) <= 5 for _, _, m in cands) == 1
    for name, text in contents().items():
        assert "\u2014" not in text and "\u2013" not in text and "\u2026" not in text, name


def write():
    checks()
    os.makedirs(OUT, exist_ok=True)
    for name, text in contents().items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf-8", newline="\n") as f:
        for name in FILES:
            f.write(f"{sha(os.path.join(OUT, name))}  extract/{name}\n")
    print(groups_csv(), end="")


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
            assert f.read() == text[name], f"{name}: differs from the table in fetch.py"
    print("ok: the extract matches SHA256SUMS and the table")


def download(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        raw = r.read()
    time.sleep(2)
    return raw


def compare():
    rs = rows()
    bad = 0
    raw = download(GUTENBERG)
    print("same" if hashlib.sha256(raw).hexdigest() == SOURCES[GUTENBERG] else "changed", "sha256", GUTENBERG)
    lines = [ln.strip() for ln in raw.decode("utf-8").splitlines()
             if ln.startswith(("   June", "   July")) and ln.count("|") >= 13]
    ok = len(lines) == 100
    bad += not ok
    print("ok  " if ok else "DIFF", "Gutenberg table has", len(lines), "sets")
    for r, ln in zip(rs, lines):
        g = [x.strip() for x in ln.split("|")]
        mine = [r["date_printed"], str(r["distinctness"]), str(r["temperature_F"]), r["deflected"], r["slit"],
                r["displacement"], r["difference"], r["B"], r["Cor"], r["n"], r["radius_ft"], r["screw_turn"],
                str(r["V"]), r["remarks"]]
        g[0] = " ".join(g[0].split())
        diff = [(m, x) for m, x in zip(mine, g) if m.rstrip(".") != x.rstrip(".") and m.lstrip("+") != x]
        if diff:
            known = bool(r["note"]) and ("Gutenberg" in r["note"] or r["order"] == 51)
            bad += not known
            print("note" if known else "DIFF", r["order"], diff)
    raw = download(MORLEY)
    print("same" if hashlib.sha256(raw).hexdigest() == SOURCES[MORLEY] else "changed", "sha256", MORLEY)
    morley = list(csv.DictReader(io.StringIO(raw.decode("utf-8"))))
    speeds = [int(m["Speed"]) for m in morley]
    order = [(int(m["Expt"]), int(m["Run"])) for m in morley]
    ok = order == [(e, k) for e in range(1, 6) for k in range(1, 21)]
    bad += not ok
    print("ok  " if ok else "DIFF", "morley is 5 experiments of 20 runs in order")
    ok = speeds == [r["V"] - 299000 for r in rs]
    bad += not ok
    print("ok  " if ok else "DIFF", "morley Speed + 299000 equals V of the table, set by set in time order")
    if not ok:
        for r, sp in zip(rs, speeds):
            if sp != r["V"] - 299000:
                print("     set", r["order"], "table", r["V"], "morley", sp + 299000)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    elif "--compare" in sys.argv:
        compare()
    else:
        write()
