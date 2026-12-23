"""Write the extract of measured and recommended values of the speed of light, 1849 to 1983, and check it.

Sources, each read on 2026-12-23 (SOURCES keeps the SHA-256 sum of each file as read):
  H. Fizeau, Comptes rendus 29 (1849) pp. 90-92, the value on p. 92.
  L. Foucault, Comptes rendus 55 (1862) pp. 501-503, the value on p. 502.
  S. Newcomb, Astronomical Papers Vol. II, Part III (1891), p. 202: the list of published values in vacuo.
  A. A. Michelson, Astronomical Papers Vol. I, Part III (1880), p. 141, and Vol. II, Part IV (1891), pp. 243-244.
  R. T. Birge, Reports on Progress in Physics 8 (1941) pp. 90-134, Table 1 "Velocity of light". The table was
      read as the image reprinted in A. Bokulich and F. Bocchi, "Kuhn's '5th Law of Thermodynamics':
      Measurement, Data, and Anomalies", preprint, Figure 2, p. 11. Birge 1941 itself was not read.
  Bokulich and Bocchi, Figure 1, p. 7: the values discussed in Birge 1929; their p. 10: Birge's 1929 and 1941
      values and his weighted mean of the five older results.
  C. I. Aslakson, "The Velocity of Light", International Hydrographic Review 41 (1) (1964): Tables I to X and
      the text. Pages are the pages of the pdf (15 pages); the printed page numbers are not in the file.
  NBS Technical News Bulletin 47 (10) (October 1963), "New values for the physical constants recommended by
      NAS-NRC", pp. 175-177: Table 2 on p. 176, the meaning of the error limits on p. 175.
  E. R. Cohen and B. N. Taylor, J. Phys. Chem. Ref. Data 2 (4) (1973) pp. 663-734: eqs (3.6) to (3.10) on
      p. 671, Table 33.1 on p. 717, the note on the uncertainties on p. 719.
  J. W. M. DuMond and E. R. Cohen, Rev. Mod. Phys. 25 (1953) pp. 691-708: the output values of November 1952
      on p. 706. E. R. Cohen, J. W. M. DuMond, T. W. Layton and J. S. Rollett, Rev. Mod. Phys. 27 (1955)
      pp. 363-380: Table XII on p. 377 and the text on p. 379. Both were read in the archive.org scans of the
      volumes (the page images, and the OCR text beside them).
  17th CGPM (1983), Resolution 1, as given by the BIPM web site.
  M. Henrion and B. Fischhoff, Am. J. Phys. 54 (9) (1986) pp. 791-798: the conversion of probable errors and
      the Birge ratios, used in conditions.json only.

The values below were typed from these sources as printed, with the printed form kept beside the number in
km/s. Each value keeps its source, its place in the source and the kind of uncertainty the source states.

Run: python fetch.py             writes extract/*.csv and extract/conditions.json, then SHA256SUMS
     python fetch.py --check     checks the extract against SHA256SUMS and the tables, and writes nothing
     python fetch.py --compare   downloads the sources again where possible, compares the SHA-256 sums and
                                 finds each typed value in the texts that can be read without a pdf parser;
                                 the two volume scans of over 100 MB are fetched only with --compare --all
The script needs only the Python standard library.
"""
import hashlib
import json
import math
import os
import re
import sys
import time
import urllib.request
from decimal import Decimal, getcontext

getcontext().prec = 40
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("measurements.csv", "recommended.csv", "conditions.json")
READ_ON = "2026-12-23"
C_SI = Decimal("299792.458")  # km/s, exact since 1983 (refs/cgpm1983.yaml)
PE_TO_SD = Decimal("1.48")  # Henrion and Fischhoff 1986, Fig. 1 caption (p. 793) and note 21 (p. 797)

# Measured values. Columns:
# id | year | epoch as printed | authors | method | value as printed | unit as printed | uncertainty as printed |
# value in km/s | uncertainty in km/s | kind of uncertainty | source key | place in the source | main series | note
# "main series" is 1 for one row per experiment (the row to plot), 0 for the same experiment in another source.
MEASURED = """\
fizeau1849|1849||H. Fizeau|toothed wheel|70948|lieues de 25 au degré||315324.4444444444444444444444444444444444||none|fizeau1849|Comptes rendus 29, p. 92|1|Mean of 28 observations in air, Suresnes to Montmartre, about 8633 m, wheel of 720 teeth (p. 92). The km/s value is computed here with a degree of 10000/90 km; it is not printed.
foucault1862|1862||L. Foucault|rotating mirror|298 millions|m/s|500 000 mètres|298000|500|maximum correction|foucault1862|Comptes rendus 55, p. 502|1|"en nombre rond, 298 millions"; the corrections "ne devront pas s'élever au delà de 500 000 mètres" (p. 502).
newcomb-foucault1862|1862||Foucault|rotating mirror|298000|km/s||298000||none|newcomb1891|Astronomical Papers 2, p. 202|0|Newcomb's list of velocities in vacuo, "for reference".
newcomb-cornu1874|1874||Cornu|toothed wheel|298500|km/s||298500||none|newcomb1891|Astronomical Papers 2, p. 202|0|Newcomb's list. Birge 1941 uses Helmert's reduction of the same work, 299990.
newcomb-cornu1878|1878||Cornu, second determination|toothed wheel|300400|km/s||300400||none|newcomb1891|Astronomical Papers 2, p. 202|1|Newcomb's list. "This last result, as discussed by Listing" is 299990 (next row).
newcomb-listing1878|1878||Cornu, as discussed by Listing|toothed wheel|299990|km/s||299990||none|newcomb1891|Astronomical Papers 2, p. 202|0|Newcomb's list.
michelson1879-p141|1879||A. A. Michelson|rotating mirror|299944|km/s|51|299944|51|limiting error|michelson1880|Astronomical Papers 1, p. 141|0|In vacuo. The "limiting value of the error" adds the constant errors to the probable error (p. 141). See the michelson-1879 data set.
michelson1879-1891|1879||A. A. Michelson, revised 1891|rotating mirror|299910|km/s|50|299910|50|not stated|michelson1891|Astronomical Papers 2, p. 244|0|"Previous result 299910 ± 50", after two errors of 1879 were corrected (pp. 243-244).
newcomb-michelson1879|1879||Michelson|rotating mirror|299910|km/s||299910||none|newcomb1891|Astronomical Papers 2, p. 202|0|Newcomb's list.
youngforbes1881|1881|1880-'81|Young and Forbes|toothed wheel|301382|km/s||301382||none|newcomb1891|Astronomical Papers 2, p. 202|1|Newcomb's list. The year is printed as 1880-'81. The method is not printed on p. 202.
michelson1882-1891|1882||A. A. Michelson, Cleveland|rotating mirror|299853|km/s|60|299853|60|total error bound|michelson1891|Astronomical Papers 2, p. 243|0|"the total error is less than 60 kilometers" (p. 243).
newcomb-michelson1882|1882||Michelson, Cleveland|rotating mirror|299853|km/s||299853||none|newcomb1891|Astronomical Papers 2, p. 202|0|Newcomb's list.
newcomb1882|1882||S. Newcomb|rotating mirror|299860|km/s|30|299860|30|liberal allowance for probable error|newcomb1891|Astronomical Papers 2, p. 202|0|"Making a liberal allowance for probable error ... 299860 ± 30 k. m." (p. 202). Only results supposed free from constant errors.
newcomb1882-all|1882||S. Newcomb, all determinations|rotating mirror|299810|km/s||299810||none|newcomb1891|Astronomical Papers 2, p. 202|0|"The probable error might then be estimated at 40 or 50 kilometers" (p. 202); no single value is given.
birge-cornu|1874.8|1874.8|Cornu-Helmert|toothed wheel (TW)|299990|km/s|200|299990|200|probable error|birge1941|Table 1 (Bokulich and Bocchi, Figure 2, p. 11)|1|Original published result 299990; adopted weight 0.0025.
birge-michelson1879|1879.5|1879.5|Michelson|rotating mirror (RM)|299910|km/s|50|299910|50|probable error|birge1941|Table 1 (Bokulich and Bocchi, Figure 2, p. 11)|1|Original published result 299910; adopted weight 0.0400.
birge-newcomb|1882.7|1882.7|Newcomb|rotating mirror (RM)|299860|km/s|30|299860|30|probable error|birge1941|Table 1 (Bokulich and Bocchi, Figure 2, p. 11)|1|Original published result 299860; adopted weight 0.1111.
birge-michelson1882|1882.8|1882.8|Michelson|rotating mirror (RM)|299853|km/s|60|299853|60|probable error|birge1941|Table 1 (Bokulich and Bocchi, Figure 2, p. 11)|1|Original published result 299853; adopted weight 0.0278.
birge-perrotin|1902.4|1902.4|Perrotin|toothed wheel (TW)|299901|km/s|84|299901|84|probable error|birge1941|Table 1 (Bokulich and Bocchi, Figure 2, p. 11)|1|Original published result 299901; adopted weight 0.0142.
birge-rosadorsey|1906.0|1906.0|Rosa-Dorsey|electric units (EU)|299784|km/s|10|299784|10|probable error|birge1941|Table 1 (Bokulich and Bocchi, Figure 2, p. 11)|1|Original published result 299710; adopted weight 1.000.
birge-mercier|1923.0|1923.0|Mercier|waves on wires (WW)|299782|km/s|30|299782|30|probable error|birge1941|Table 1 (Bokulich and Bocchi, Figure 2, p. 11)|1|Original published result 299700; adopted weight 0.111.
birge-michelson1926|1926.5|1926.5|Michelson|rotating mirror (RM)|299798|km/s|15|299798|15|probable error|birge1941|Table 1 (Bokulich and Bocchi, Figure 2, p. 11)|1|Original published result 299796; adopted weight 0.444. Birge added 2 km/s for the group index (Aslakson, p. 9).
birge-mittelstaedt|1928.0|1928.0|Mittelstaedt|Kerr cell (KC)|299786|km/s|10|299786|10|probable error|birge1941|Table 1 (Bokulich and Bocchi, Figure 2, p. 11)|1|Original published result 299778; adopted weight 1.000.
birge-mpp|1932.5|1932.5|Michelson, Pease and Pearson|rotating mirror (RM)|299774|km/s|4|299774|4|probable error|birge1941|Table 1 (Bokulich and Bocchi, Figure 2, p. 11)|1|Original published result 299774; adopted weight 6.250.
birge-anderson1936|1936.8|1936.8|Anderson|Kerr cell (KC)|299771|km/s|10|299771|10|probable error|birge1941|Table 1 (Bokulich and Bocchi, Figure 2, p. 11)|1|Original published result 299764; adopted weight 1.000.
birge-huttel|1937.0|1937.0|Hüttel|Kerr cell (KC)|299771|km/s|10|299771|10|probable error|birge1941|Table 1 (Bokulich and Bocchi, Figure 2, p. 11)|1|Original published result 299768; adopted weight 1.000.
birge-anderson1940|1940.0|1940.0|Anderson|Kerr cell (KC)|299776|km/s|6|299776|6|probable error|birge1941|Table 1 (Bokulich and Bocchi, Figure 2, p. 11)|1|Original published result 299776; adopted weight 2.778.
bokulich-rosadorsey|1907||Rosa & Dorsey, reported|electric units|299,710|km/sec|± 30|299710|30|maximum uncertainty|bokulich2022|Figure 1, p. 7 (values of Birge 1929)|0|Birge changed "their maximum uncertainty value of ± 30 km down to a probable error value of ±10 km" (p. 7).
bokulich-rosadorsey-birge|1907||Rosa & Dorsey, Birge corrected|electric units|299,790|km/sec|± 10|299790|10|probable error|bokulich2022|Figure 1, p. 7 (values of Birge 1929)|0|Birge 1929's correction (p. 7).
bokulich-mercier|1924||Mercier|waves on wires|299,700|km/sec|± 30|299700|30|not stated|bokulich2022|Figure 1, p. 7 (values of Birge 1929)|0|
bokulich-michelson|1927||Michelson|rotating mirror|299,796|km/sec|±4|299796|4|probable error|bokulich2022|Figure 1, p. 7 (values of Birge 1929)|0|Bokulich and Bocchi compare it as a probable error with that of Rosa and Dorsey (p. 7).
aslakson-t1-michelson1879|1879||Michelson|rotating mirror, 700 m|299 910|km/sec|50|299910|50|not stated|aslakson1964|Table I, pdf p. 8|0|
aslakson-t1-newcomb1882|1882||Newcomb|rotating mirror, 3 700 m|299 860|km/sec|30|299860|30|not stated|aslakson1964|Table I, pdf p. 8|0|
aslakson-t1-michelson1882|1882||Michelson|rotating mirror, 700 m|299 850|km/sec|60|299850|60|not stated|aslakson1964|Table I, pdf p. 8|0|Birge and Michelson print 299853.
aslakson-t1-perrotin1902|1902||Perrotin|toothed wheel, 46 000 m|299 880|km/sec|60|299880|60|not stated|aslakson1964|Table I, pdf p. 8|0|Birge 1941 prints 299901, probable error 84. The OCR text reads the name as "Pehhotin".
aslakson-rosadorsey|1906||Rosa and Dorsey|ratio of electromagnetic and electrostatic units|299 784|km/sec|30|299784|30|not stated|aslakson1964|text, pdf p. 5|0|"The final value of the experiment was 299 784 ± 30 km/sec."
aslakson-mercier|1923||Mercier|waves on wires|299 782|km/sec|30|299782|30|not stated|aslakson1964|text, pdf p. 6|0|The free-space value, quoted from Essen 1952.
aslakson-t2-michelson1924|1924||Michelson|rotating mirror, 35 000 m|299 802|km/sec|30|299802|30|not stated|aslakson1964|Table II, pdf p. 8|1|Not in Birge's Table 1.
aslakson-t2-michelson1926|1926||Michelson|rotating mirror, 35 000 m|299 798|km/sec|4|299798|4|not stated|aslakson1964|Table II, pdf p. 8|0|The original value was 299 796; Birge raised it by 2 km/s for the group index (pdf p. 9).
aslakson-t2-karolus1928|1928||Karolus & Mittelstadt|Kerr cell, 200 m|299 786|km/sec|30|299786|30|not stated|aslakson1964|Table II, pdf p. 8|0|Birge 1941 gives probable error 10.
aslakson-t3-mpp1935|1935||Michelson, Pease & Pearson|rotating mirror, 1 600 m|299 774|km/sec|11|299774|11|not stated|aslakson1964|Table III, pdf p. 9|0|Birge 1941 gives probable error 4.
aslakson-t3-anderson1937|1937||Anderson|Kerr cell, 170 m|299 771|km/sec|15|299771|15|not stated|aslakson1964|Table III, pdf p. 9|0|
aslakson-t3-huttel1940|1940||Hüttel|Kerr cell, 80 m|299 771|km/sec|10|299771|10|not stated|aslakson1964|Table III, pdf p. 9|0|Birge 1941 gives epoch 1937.0.
aslakson-t3-anderson1941|1941||Anderson|Kerr cell, 170 m|299 776|km/sec|14|299776|14|not stated|aslakson1964|Table III, pdf p. 9|0|Birge 1941 gives epoch 1940.0 and probable error 6.
aslakson-essen1947|1947||Essen|not stated|299 793|km/sec|9|299793|9|not stated|aslakson1964|text, pdf p. 10|1|"published a value of 299 793 ± 9 in 1947" (ref. 17, Nature 1947).
aslakson-t6-smith1947|1947||Smith, Franklin & Whiting|G-H radar, 50 mc/s|299 786|km/sec|± 50|299786|50|not stated|aslakson1964|Table VI, pdf p. 10|1|
aslakson-t6-jones1947|1947||Jones & Cornford|Oboe radar, 3 000 mc/s|299 782|km/sec|± 25|299782|25|not stated|aslakson1964|Table VI, pdf p. 10|1|
aslakson-t6-essen1948|1948||Essen|cavity resonator, 3 000 mc/s|299 792|km/sec|± 3|299792|3|not stated|aslakson1964|Table VI, pdf p. 10|1|
aslakson-t6-bergstrand1948|1948||Bergstrand|Kerr cell, light|299 796|km/sec|± 2|299796|2|not stated|aslakson1964|Table VI, pdf p. 10|1|
aslakson-t6-aslakson1949|1949||Aslakson|Shoran, 300 mc/s|299 792.4|km/sec|± 2.4|299792.4|2.4|not stated|aslakson1964|Table VI, pdf p. 10|1|
aslakson-essen1950|1950||Essen|cavity resonator, 4 frequencies 5 960 to 10 830 mc/s|299 792.5|km/sec|± 3|299792.5|3|limiting error|aslakson1964|text, pdf p. 6|1|Ref. 6, Proc. Roy. Soc. A 204, 260, 1950. Essen "quoted the limiting error" (pdf p. 7).
aslakson-bol1950|1950||Bol|cavity resonator, near 3 000 mc/s|299 789.3|km/sec|± 0.4|299789.3|0.4|mean square error|aslakson1964|text, pdf p. 6|1|Ref. 7, Phys. Rev. 80, 298, 1950. Bol's error was "the mean square error" of estimated individual errors (pdf p. 7).
aslakson-t7-essen1950|1950||Essen|cavity resonator, 10 000 mc/s|299 792.5|km/sec|± 1|299792.5|1|limiting error|aslakson1964|Table VII, pdf p. 11|1|"his quoted error was the limiting error rather than the mean square error" (pdf p. 11).
aslakson-t7-bergstrand1950|1950||Bergstrand|geodimeter, light|299 792.7|km/sec|± 0.25|299792.7|0.25|not stated|aslakson1964|Table VII, pdf p. 11|1|
aslakson-t7-bergstrand1951|1951||Bergstrand|geodimeter, light|299 793.1|km/sec|± 0.2|299793.1|0.2|not stated|aslakson1964|Table VII, pdf p. 11|1|The method column prints a dash under "Geodimeter".
aslakson-hiran1951|1951||Aslakson|Hiran|299 794.2|km/sec|± 1|299794.2|1|not stated|aslakson1964|text, pdf p. 13|1|Refs. 24 and 25, 1951.
aslakson-t8-froome1952|1952||K. D. Froome|microwave interferometer, 24 005 mc/s|299 792.6|km/sec|± 0.7|299792.6|0.7|not stated|aslakson1964|Table VIII, pdf p. 11|1|
aslakson-t8-froome1953|1953||K. D. Froome|microwave interferometer, 24 005 mc/s|299 793.0|km/sec|± 0.3|299793.0|0.3|not stated|aslakson1964|Table VIII, pdf p. 11|1|
aslakson-t10-ridgeway1953|1953||Ridgeway & Caithness Bases, England|geodimeter on base lines|299 792.3|km/sec|± 0.5|299792.3|0.5|not stated|aslakson1964|Table X, pdf p. 12|1|Ref. 26.
aslakson-t10-australia1954|1954||National Mapping Office, Australia|geodimeter on base lines|299 792.35|km/sec||299792.35||none|aslakson1964|Table X, pdf p. 12|1|Ref. 28. No uncertainty printed.
aslakson-t10-oland1955|1955||Öland Base Line, Sweden|geodimeter on base lines|299 792.4|km/sec|± 0.4|299792.4|0.4|not stated|aslakson1964|Table X, pdf p. 12|1|Ref. 27. The OCR text reads "Oland Bale Line".
aslakson-t8-froome1958|1958||K. D. Froome|microwave interferometer, 76 006 mc/s|299 792.50|km/sec|± 0.10|299792.50|0.10|not stated|aslakson1964|Table VIII, pdf p. 11|1|Table IX (pdf p. 12) gives the mean over horn separations 299 792.501 ± 0.059.
aslakson-t10-velichko1958|1958||Velichko, Vasilyev, Khomaza & Bol'shakova, U.S.S.R.|geodimeter on base lines|299 792.7|km/sec|± 0.3|299792.7|0.3|not stated|aslakson1964|Table X, pdf p. 12|1|Ref. 29. The row carries a mark (*).
cohen-froome1957|1957||K. D. Froome|microwave interferometry|299792500(100)|m/s|100|299792.500|0.100|one standard deviation|cohen1973|eq (3.10), p. 671|0|"the previously accepted value [0.1] obtained by Froome in 1957"; ref. 3.10 is Froome 1958.
cohen-evenson1972|1972||K. M. Evenson et al.|frequency and wavelength of the methane-stabilized He-Ne laser|(299792456.2 ± 1.1)|m/s|1.1|299792.4562|0.0011|one standard deviation|cohen1973|eq (3.7), p. 671|1|Ref. 3.6, Phys. Rev. Lett. 29, 1346 (1972). Used in the 1973 adjustment.
cohen-baird1972|1972||K. M. Baird, H. D. Riccius and K. J. Siemsen|wavelengths of CO2 laser lines with measured frequencies|299792460(6)|m/s|6|299792.460|0.006|one standard deviation|cohen1973|eq (3.8), p. 671|1|Ref. 3.7, Optics Commun. 6, 91 (1972). The OCR text spells the third name "Seimsen".
cohen-bay1972|1972||Z. Bay, G. G. Luther and J. A. White|laser frequency and wavelength|299792462(18)|m/s|18|299792.462|0.018|one standard deviation|cohen1973|eq (3.9), p. 671|1|Ref. 3.9, Phys. Rev. Lett. 29, 189 (1972).
"""

# Recommended values. Columns:
# id | year | body | value as printed | unit | uncertainty as printed | value in km/s | uncertainty in km/s | kind |
# source key | place in the source | note
RECOMMENDED = """\
birge1929|1929|R. T. Birge|299 796 ± 4|km/sec|4|299796|4|probable error|birge1929|Aslakson Table V, pdf p. 10; Bokulich and Bocchi p. 10|Birge adopted Michelson's 1927 value (Bokulich and Bocchi p. 7).
birge1934|1934|R. T. Birge|299 776 ± 4|km/sec|4|299776|4|not stated|aslakson1964|Aslakson Table V, pdf p. 10|Ref. 11, Nature 134, 771, 1934. Birge 1934 was not read.
birge1941|1941|R. T. Birge|299 776 ± 4|km/sec|4|299776|4|probable error|birge1941|Aslakson Table V, pdf p. 10; Bokulich and Bocchi p. 10|The weighted mean of eight results with weights 1/r^2 (Bokulich and Bocchi p. 10).
dorsey1944|1944|N. E. Dorsey|299 773 ± 14|km/sec|14|299773|14|not stated|aslakson1964|Aslakson Table V, pdf p. 10|Ref. 13, Trans. Am. Phil. Soc. 34. Dorsey 1944 was not read.
dumond1953|1953|J. W. M. DuMond and E. R. Cohen|299792.9±0.8|km sec^-1|0.8|299792.9|0.8|standard error|dumond1953|II. Least-squares adjusted output values (November, 1952), p. 706|"The quantity following each ± sign is the standard error by external consistency" (p. 706). The values are as of November 1952.
cohen1955|1955|E. R. Cohen, J. W. M. DuMond, T. W. Layton and J. S. Rollett|299793.0±0.3|km sec^-1|0.3|299793.0|0.3|standard error|cohen1955|Table XII (auxiliary constants), p. 377; text p. 379|Fixed, not adjusted: "We have adopted the value and its standard error given by K. D. Froome" (p. 379), Proc. Roy. Soc. A 1954.
iugg-helsinki||XIIth General Assembly of the IUGG, Helsinki|299 792.5 ± 0.4|km/sec|0.4|299792.5|0.4|not stated|aslakson1964|text, pdf p. 1|The year of the assembly is not printed in the source read.
nasnrc1963|1963|NAS-NRC (adjustment of DuMond and Cohen)|2.997925, est. error limit 3, x 10^8 m s^-1|m s^-1|3 in the last digit|299792.5|0.3|three standard errors|nbs1963|Table 2, p. 176; text p. 175|"The uncertainties assigned represent established limits of error; namely, three standard errors" (p. 175).
tpl1969|1969|Taylor, Parker and Langenberg (as cited)|299792500(100)|m/s|100|299792.500|0.100|one standard deviation|cohen1973|eq (3.10), p. 671|Cohen and Taylor call Froome's 1957 value "the previously accepted value [0.1]"; ref. 0.1 is Rev. Mod. Phys. 41, 375 (1969).
ccdm1973|1973|CCDM of the CIPM, June 1973|(299792458 ± 1.2)|m/s|1.2|299792.458|0.0012|one standard deviation|cohen1973|eq (3.6), p. 671|The 1.2 m/s arises "from the uncertainty in the definition of the metre" (p. 671).
codata1973|1973|E. R. Cohen and B. N. Taylor (CODATA Task Group)|299792458(1.2)|m/s|1.2|299792.458|0.0012|one standard deviation|cohen1973|Table 33.1, p. 717; note p. 719|"the numbers in parentheses are the one standard-deviation uncertainties in the last digits" (p. 719).
cgpm1975|1975|15th CGPM, Resolution 2|299 792 458|m/s||299792.458||none|cgpm1983|17th CGPM Resolution 1, considering clauses|Cited as "the value of the speed of light recommended in 1975 by the 15th CGPM in its Resolution 2".
cgpm1983|1983|17th CGPM, Resolution 1|1/299 792 458 of a second|m/s|0|299792.458|0|exact by definition|cgpm1983|Resolution 1|"The metre is the length of the path travelled by light in vacuum during a time interval of 1/299 792 458 of a second."
"""

MEASURED_FIELDS = ("id", "year", "epoch_printed", "authors", "method", "value_printed", "unit_printed",
                   "uncertainty_printed", "value_km_s", "uncertainty_km_s", "uncertainty_kind", "source",
                   "location", "main_series", "note")
RECOMMENDED_FIELDS = ("id", "year", "body", "value_printed", "unit_printed", "uncertainty_printed", "value_km_s",
                      "uncertainty_km_s", "uncertainty_kind", "source", "location", "note")

# Birge 1941 Table 1, adopted weight 100/r^2 as printed, by row id
BIRGE_WEIGHT = {"birge-cornu": "0.0025", "birge-michelson1879": "0.0400", "birge-newcomb": "0.1111",
                "birge-michelson1882": "0.0278", "birge-perrotin": "0.0142", "birge-rosadorsey": "1.000",
                "birge-mercier": "0.111", "birge-michelson1926": "0.444", "birge-mittelstaedt": "1.000",
                "birge-mpp": "6.250", "birge-anderson1936": "1.000", "birge-huttel": "1.000",
                "birge-anderson1940": "2.778"}
BIRGE_ORIGINAL = {"birge-cornu": "299990", "birge-michelson1879": "299910", "birge-newcomb": "299860",
                  "birge-michelson1882": "299853", "birge-perrotin": "299901", "birge-rosadorsey": "299710",
                  "birge-mercier": "299700", "birge-michelson1926": "299796", "birge-mittelstaedt": "299778",
                  "birge-mpp": "299774", "birge-anderson1936": "299764", "birge-huttel": "299768",
                  "birge-anderson1940": "299776"}

# Aslakson's group means as printed: Tables I to III (Mean row) and Table IV, km/s
ASLAKSON_MEANS = {"Table I": ("299 875 ± 55", "aslakson-t1-"), "Table II": ("299 795 ± 18", "aslakson-t2-"),
                  "Table III": ("299 773 ± 12.5", "aslakson-t3-")}
ASLAKSON_T4 = [("1879-1902", "299 875", "55", 2, 3, 4), ("1924-1928", "299 795", "18", 2, 2, 3),
               ("1935-1941", "299 773", "12.5", 2, 3, 3)]

HENRION = {
    "source": "M. Henrion and B. Fischhoff, Assessing uncertainty in physical constants, Am. J. Phys. 54 (1986) "
              "791-798.",
    "probable_error_to_sd": "s.e. = 1.48 x probable error (Fig. 1 caption, p. 793; note 21, p. 797).",
    "overestimate_1876_1902": "about 70 km/s (p. 793)",
    "underestimate_1905_1950": "about 15 km/s on the average (p. 793)",
    "birge_ratio_c_1875_1941": "1.47, N = 13 (Table I, p. 794)",
    "birge_ratio_c_1947_1958": "1.32, N = 14 (Table I, p. 794)",
    "birge_ratio_c_1875_1958": "1.42, N = 27 (Table I, p. 794)",
    "birge_ratio_recommended_1928_1973": "7.42, N = 40 (Table I, p. 794)",
    "birge_1941_own_ratio": "Birge's 1941 analysis gave a Birge ratio of 0.544 (p. 794).",
    "recommended_values_figure": "Fig. 2 (p. 793) plots the recommended values of 1929-1973; it gives no table.",
}

FIZEAU_KM = Decimal(70948) * Decimal(10000) / Decimal(90) / Decimal(25)

B = "https://archive.org/download/"
CR1849 = "comptes-rendus-hebdomadaires-academie-des-sciences_1849-07-23_29_4"
CR1862 = "comptes-rendus-hebdomadaires-academie-des-sciences_1862-09-22_55_12"
AP2 = B + "02aAstronomicalPapersPreparedForTheUse/02a-Astronomical_Papers_Prepared_for_the_use"
RMP53 = (B + "zrxf_reviews-of-modern-physics-vol.-25-ed.-by-s.-a.-goudsmit-j.-w.-buchta-1953-americ/"
         "Reviews%20of%20Modern%20Physics%20Vol.%2025%20%20Ed.%20by%20S.%20A.%20Goudsmit%2C%20J.%20W.%20Buchta"
         "%201953%20-%20American%20Instittute%20of%20Physics.pdf")
RMP55 = (B + "ybfp_reviews-of-modern-physics-vol.-27-ed.-by-j.-w-buchta-r.-c-rehman-r.-f-chirsty-j./"
         "Reviews%20of%20Modern%20Physics%20Vol.%2027%20Ed.%20by%20J.%20W%20Buchta%2C%20R.C%20Rehman%2C%20R.%20F"
         "%20Chirsty%2C%20J.%20W.%20M.%20Dumond%201955%20-%20American%20Instittute%20of%20Physica.pdf")
LARGE = (RMP53, RMP55)  # volume scans of over 100 MB, fetched again only with --compare --all
URL = {
    "cr1849_txt": f"{B}{CR1849}/{CR1849}_djvu.txt",
    "cr1849_pdf": f"{B}{CR1849}/{CR1849}.pdf",
    "cr1862_txt": f"{B}{CR1862}/{CR1862}_djvu.txt",
    "cr1862_pdf": f"{B}{CR1862}/{CR1862}.pdf",
    "ap2_txt": AP2 + "_djvu.txt",
    "ap2_pdf": AP2 + ".pdf",
    "ap1_pdf": B + "01Astronomicalpap00newcgoog/01-astronomicalpap00newcgoog.pdf",
    "aslakson": "https://journals.lib.unb.ca/index.php/ihr/article/download/24143/27928/0",
    "aslakson_page": "https://journals.lib.unb.ca/index.php/ihr/article/view/24143",
    "bokulich": "https://bokulich.org/wp-content/uploads/2022/11/kuhns-5th-law-thermo-preprint.pdf",
    "nbs_txt": B + "technicalnewsbul4710nati/technicalnewsbul4710nati_djvu.txt",
    "nbs_pdf": B + "technicalnewsbul4710nati/technicalnewsbul4710nati.pdf",
    "cohen": "https://srd.nist.gov/jpcrdreprint/1.3253130.pdf",
    "cgpm": "https://www.bipm.org/en/committees/cg/cgpm/17-1983/resolution-1",
    "henrion": "https://gwern.net/doc/statistics/bias/1986-henrion.pdf",
    "rmp1953_pdf": RMP53,
    "rmp1953_txt": RMP53[:-4] + "_djvu.txt",
    "rmp1955_pdf": RMP55,
    "rmp1955_txt": RMP55[:-4] + "_djvu.txt",
}
# The files read on READ_ON and their SHA-256 sums.
SOURCES = {
    URL["cr1849_txt"]: "8771916e9e658fe648c8c299f4f972a7823cf143fdab120813255357d74503b3",
    URL["cr1849_pdf"]: "1edcdd41984f31930994047bc2a6d2b02d5a4fd4238ef563753e7f9c736dec8b",
    URL["cr1862_txt"]: "b4e8f09629dedaa6adef778d1e5e8424c3bc737b3f42461b94a17ebee86dd691",
    URL["cr1862_pdf"]: "184dd4e2c986838adffd6fa86e05f1e33f8389fc8db0bbee857150feefde327a",
    URL["ap2_txt"]: "c92e3228b1b89ae072e9835b238e9774ab2639644aba75e7e78be5ce021d03f4",
    URL["ap2_pdf"]: "20955cd4c9f881673352259a3059cbaedc99ba7fff1ec169eea138a4c08ab4a6",
    URL["ap1_pdf"]: "cc00ba80efade0ae3c6eb4388a3a58f9a21b6bf91c19d02b75915149c2df8811",
    URL["aslakson"]: "870a90263efd70743c3b6c932dfeb7462e01c55ba3fea6652b6ef39f4fb57d2f",
    URL["aslakson_page"]: "4b51f3b4e19e28ba7ba8f97c09039a868b200c2763ddd46d4992599935bfe45f",
    URL["bokulich"]: "e9a9713fc43daee72a5e50ae832cc6a248d8ce06208b7f216011495abd950e04",
    URL["nbs_txt"]: "6628cc26df831c45600b7cfcb449b6d4c127fc579610a83a43251af5d03dbe3d",
    URL["nbs_pdf"]: "562e1030b36d9aa311800c3b5e6aaff713e5acead688c14b74038f922dfc86fc",
    URL["cohen"]: "6020927598f583377b94866adad159990922fdba928b95adb15fbc73d0e5360c",
    URL["cgpm"]: "c433a8a57082180919c33452858eaada5d7e44ec4ded00e6156958aca3361da9",
    URL["henrion"]: "82c493a6a3e396ac7b47fd7343f2bfcbb75fe7d021329f69be06a2146cac07d6",
    URL["rmp1953_pdf"]: "d90e7de65a1d55a53b90f9aa61c78b9f3c3dc39c8bdf26045f342154a3762932",
    URL["rmp1953_txt"]: "bea111ddc57b572c2313853e6fb2e33ee3410269a258e9c6722dd5a935fae1a2",
    URL["rmp1955_pdf"]: "40bff9d18e323807a885da12ffe993f26519e9d3ffd57760b4a29ce6d6f12f4e",
    URL["rmp1955_txt"]: "48faf2d934442fb198399a2ee87c5d46ce904ad56f88fa81d75d45b9f788ccea",
}
# Strings that --compare looks for in the texts it can read (spaces are collapsed first).
NEEDLES = {
    URL["cr1849_txt"]: ["70948 lieues de 25 au degré", "8633 mètres", "vingt-huit observations",
                        "sept cent vingt dents"],
    URL["cr1862_txt"]: ["nombre rond, 298 millions", "de 500 000 mètres"],
    URL["ap2_txt"]: ["299860 ± 30 k. m.", "299810", "298000", "298500", "300400", "299990", "301382",
                     "299910", "299853", "liberal allowance for probable error"],
    URL["nbs_txt"]: ["three standard errors", "Speed of light in vacuum"],
    URL["cgpm"]: ["1/299 792 458 of a second", "299 792 458 m/s", "Resolution 2"],
    URL["rmp1953_txt"]: ["c=299792.9+0.8 km sec", "standard error by external consistency"],
    URL["rmp1955_txt"]: ["299793.0-+0.3 km sec", "We have adopted the value and its standard error"],
}


def parse(block, fields):
    out = []
    for line in block.strip("\n").split("\n"):
        parts = line.split("|")
        assert len(parts) == len(fields), (len(parts), line[:60])
        out.append(dict(zip(fields, parts)))
    return out


def measured():
    return parse(MEASURED, MEASURED_FIELDS)


def recommended():
    return parse(RECOMMENDED, RECOMMENDED_FIELDS)


def z_of(r):
    if r["uncertainty_km_s"] in ("", "0"):
        return None
    return (Decimal(r["value_km_s"]) - C_SI) / Decimal(r["uncertainty_km_s"])


def z_standard(r):
    """z with the uncertainty turned into one standard deviation, where the source says how."""
    z = z_of(r)
    if z is None:
        return None
    kind = r["uncertainty_kind"]
    if kind == "probable error":
        return z / PE_TO_SD
    if kind == "three standard errors":
        return z * 3
    if kind in ("one standard deviation", "standard error"):
        return z
    return None


def fmt(d):
    return "" if d is None else format(d, "f")


def csv_text(rows, fields, extra):
    def q(s):
        s = str(s)
        return '"' + s.replace('"', '""') + '"' if any(c in s for c in ',"\n') else s
    lines = [",".join(fields + tuple(extra))]
    for r in rows:
        lines.append(",".join([q(r[f]) for f in fields] + [q(f(r)) for f in extra.values()]))
    return "\n".join(lines) + "\n"


def measured_csv():
    extra = {"original_published_km_s": lambda r: BIRGE_ORIGINAL.get(r["id"], ""),
             "birge_weight_printed": lambda r: BIRGE_WEIGHT.get(r["id"], ""),
             "z": lambda r: fmt(z_of(r)),
             "misses_c": lambda r: "" if z_of(r) is None else int(abs(z_of(r)) > 1)}
    return csv_text(measured(), MEASURED_FIELDS, extra)


def recommended_csv():
    extra = {"z": lambda r: fmt(z_of(r)),
             "misses_c": lambda r: "" if z_of(r) is None else int(abs(z_of(r)) > 1)}
    return csv_text(recommended(), RECOMMENDED_FIELDS, extra)


def counts(rows):
    with_u = [r for r in rows if z_of(r) is not None]
    miss = [r for r in with_u if abs(z_of(r)) > 1]
    miss2 = [r for r in with_u if abs(z_of(r)) > 2]
    std = [r for r in with_u if z_standard(r) is not None]
    miss_std = [r for r in std if abs(z_standard(r)) > 1]
    return {"rows": len(rows), "with_uncertainty": len(with_u), "interval_misses_c": len(miss),
            "misses_by_more_than_2_stated": len(miss2),
            "missing_ids": [r["id"] for r in miss],
            "with_standard_uncertainty": len(std), "one_sd_interval_misses_c": len(miss_std),
            "one_sd_missing_ids": [r["id"] for r in miss_std]}


def birge_means():
    rs = {r["id"]: r for r in measured()}
    ids = list(BIRGE_WEIGHT)
    old, new = ids[:5], ids[5:]

    def wmean(group):
        w = [1 / Decimal(rs[i]["uncertainty_km_s"]) ** 2 for i in group]
        x = [Decimal(rs[i]["value_km_s"]) for i in group]
        m = sum(a * b for a, b in zip(w, x)) / sum(w)
        internal = 1 / sum(w).sqrt()
        chi2 = sum(a * (b - m) ** 2 for a, b in zip(w, x))
        return m, internal, chi2, len(group)
    out = {}
    for name, group in (("five_older_1874_1902", old), ("eight_later_1906_1940", new)):
        m, internal, chi2, n = wmean(group)
        out[name] = {"ids": group, "weighted_mean": str(m), "internal_probable_error": str(internal),
                     "sqrt_chi2_over_n_minus_1_with_probable_errors": str((chi2 / (n - 1)).sqrt()),
                     "ratio_of_external_to_internal_probable_error": str(Decimal("0.6745") * (chi2 / (n - 1)).sqrt())}
    out["note"] = ("Henrion and Fischhoff (p. 794) give 0.544 for the Birge ratio of Birge's 1941 analysis. The "
                   "eight later results give 0.6745 x sqrt(chi2/(n - 1)) = 0.544 with the probable errors as "
                   "weights, so 0.544 is the ratio of the external to the internal probable error.")
    out["printed"] = {"five_older": "299,873 (Birge 1941 p. 100, quoted by Bokulich and Bocchi p. 10)",
                      "eight_later": "299,776 ± 4 (Bokulich and Bocchi p. 10; Aslakson Table V)"}
    return out


def recommended_shifts():
    rs = [r for r in recommended() if r["year"] and r["uncertainty_km_s"] not in ("", "0")]
    out = []
    for a, b in zip(rs, rs[1:]):
        d = Decimal(b["value_km_s"]) - Decimal(a["value_km_s"])
        out.append({"from": a["id"], "to": b["id"], "shift_km_s": fmt(d),
                    "in_units_of_earlier_uncertainty": fmt(d / Decimal(a["uncertainty_km_s"]))})
    return out


def conditions():
    ms, rc = measured(), recommended()
    main = [r for r in ms if r["main_series"] == "1"]
    by_source, by_kind = {}, {}
    for r in ms:
        by_source.setdefault(r["source"], []).append(r)
        by_kind.setdefault(r["uncertainty_kind"], []).append(r)
    rs = {r["id"]: r for r in ms}
    means = {}
    for table, (printed, prefix) in ASLAKSON_MEANS.items():
        vals = [Decimal(r["value_km_s"]) for r in ms if r["id"].startswith(prefix)]
        means[table] = {"printed": printed, "plain_mean_of_rows": str(sum(vals) / len(vals)), "n": len(vals)}
    data = {
        "c_si_km_s": str(C_SI),
        "c_si_status": "exact since the 17th CGPM of 1983, Resolution 1 (refs/cgpm1983.yaml)",
        "z_definition": "z = (value_km_s - 299792.458) / uncertainty_km_s, with the uncertainty as the source states "
                        "it. An interval misses c when |z| > 1. Rows with no stated uncertainty have no z.",
        "z_standard_definition": "The same z with the uncertainty turned into one standard deviation where the "
                                 "source says how: probable error x 1.48 (Henrion and Fischhoff p. 793), NAS-NRC "
                                 "1963 limits / 3 (p. 175), Cohen and Taylor and the DuMond and Cohen standard errors "
                                 "as printed. Kinds 'not stated', 'limiting error', 'maximum correction' and the "
                                 "others are not converted.",
        "fizeau_1849": {"printed": "70948 lieues de 25 au degré (p. 92)",
                        "km_s_computed_here": str(FIZEAU_KM),
                        "assumption": "1 lieue = 1/25 of a degree of meridian, a degree = 10000/90 km. "
                                      "Not printed in the source."},
        "measured": {
            "all_rows": counts(ms),
            "main_series": counts(main),
            "main_series_ids": [r["id"] for r in main],
            "by_source": {k: counts(v) for k, v in by_source.items()},
            "by_uncertainty_kind": {k: counts(v) for k, v in by_kind.items()},
        },
        "recommended": {
            "all_rows": counts(rc),
            "values": [{"id": r["id"], "year": r["year"], "value_km_s": r["value_km_s"],
                        "uncertainty_km_s": r["uncertainty_km_s"], "kind": r["uncertainty_kind"],
                        "z": fmt(z_of(r)), "z_standard": fmt(z_standard(r))} for r in rc],
            "shifts_between_successive_values": recommended_shifts(),
        },
        "z_each_measured": [{"id": r["id"], "year": r["year"], "value_km_s": r["value_km_s"],
                             "uncertainty_km_s": r["uncertainty_km_s"], "kind": r["uncertainty_kind"],
                             "z": fmt(z_of(r)), "z_standard": fmt(z_standard(r)), "main": r["main_series"]}
                            for r in ms],
        "birge_1941_table_1": birge_means(),
        "aslakson_group_means": {"tables_I_to_III": means,
                                 "table_IV": [{"dates": d, "mean": m, "error": e, "methods": a, "observers": b,
                                               "observations": c} for d, m, e, a, b, c in ASLAKSON_T4]},
        "henrion_fischhoff_1986": HENRION,
        "not_found": [
            "The recommended value of Cohen, Crowe and DuMond 1957 was not found in any source read. The 1963 "
            "value is the NAS-NRC one, from the adjustment of DuMond and Cohen (NBS Technical News Bulletin "
            "p. 175).",
            "The page of eq. (7) in Cohen and others 1955 was not fixed; the same value is in Table XII, p. 377.",
            "Fizeau 1849 states no uncertainty. Several rows of Newcomb's list have none.",
            "The year of the IUGG resolution quoted by Aslakson is not printed there.",
            "Aslakson does not say what kind of error his tables give, except for Essen (limiting) and Bol "
            "(mean square).",
            "Birge 1941 and Birge 1929 were not read; Table 1 of Birge 1941 was read in the reprint of Bokulich "
            "and Bocchi.",
        ],
        "sources_read": {"date": READ_ON, "sha256": SOURCES},
    }
    return json.dumps(data, ensure_ascii=False, indent=1) + "\n"


def contents():
    return {"measurements.csv": measured_csv(), "recommended.csv": recommended_csv(), "conditions.json": conditions()}


def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def number(text):
    return Decimal(re.sub(r"[ ,]", "", text))


def checks():
    ms, rc = measured(), recommended()
    assert len({r["id"] for r in ms + rc}) == len(ms) + len(rc)
    for r in ms + rc:
        unit, vp, up = r["unit_printed"], r["value_printed"], r["uncertainty_printed"]
        v = Decimal(r["value_km_s"])
        if unit in ("km/s", "km/sec", "km sec^-1"):
            assert number(vp.split("±")[0]) == v, r["id"]
            if r["uncertainty_km_s"]:
                assert number(up.lstrip("± ")) == Decimal(r["uncertainty_km_s"]), r["id"]
        elif unit == "m/s" and "(" in vp and r["id"] not in ("cgpm1983",):
            m = re.fullmatch(r"\(?(\d+(?:\.\d+)?)(?:\((\d+(?:\.\d+)?)\)| ± (\d+(?:\.\d+)?)\))", vp)
            assert m, r["id"]
            assert Decimal(m.group(1)) / 1000 == v, r["id"]
            assert Decimal(m.group(2) or m.group(3)) / 1000 == Decimal(r["uncertainty_km_s"]), r["id"]
        assert r["uncertainty_km_s"] == "" or r["uncertainty_kind"] != "none", r["id"]
        assert (r["uncertainty_km_s"] == "") == (r["uncertainty_kind"] == "none"), r["id"]
    byid = {r["id"]: r for r in ms}
    assert Decimal(byid["fizeau1849"]["value_km_s"]) == FIZEAU_KM.quantize(Decimal("1e-34"))
    assert Decimal(byid["foucault1862"]["value_km_s"]) == 298000
    # Birge 1941 Table 1: the weights are 100/r^2, and the weighted means agree with what Birge prints
    for i, w in BIRGE_WEIGHT.items():
        r = Decimal(byid[i]["uncertainty_km_s"])
        assert abs(100 / r ** 2 - Decimal(w)) <= Decimal("0.00051"), i
    bm = birge_means()
    # Birge prints 299873; the weights of his table give 299873.9 (see conditions.json)
    assert 0 < Decimal(bm["five_older_1874_1902"]["weighted_mean"]) - 299873 < 1
    assert round(Decimal(bm["eight_later_1906_1940"]["weighted_mean"])) == 299776
    assert round(Decimal(bm["eight_later_1906_1940"]["ratio_of_external_to_internal_probable_error"]), 3) == \
        Decimal("0.544")
    # Aslakson's mean rows are plain means of the table rows
    for printed, prefix in ASLAKSON_MEANS.values():
        vals = [Decimal(r["value_km_s"]) for r in ms if r["id"].startswith(prefix)]
        assert round(sum(vals) / len(vals)) == number(printed.split("±")[0]), prefix
    # the 1983 definition and the 1975 value are the same number
    rr = {r["id"]: r for r in rc}
    assert Decimal(rr["cgpm1975"]["value_km_s"]) == C_SI == Decimal(rr["cgpm1983"]["value_km_s"])
    assert Decimal(rr["nasnrc1963"]["uncertainty_km_s"]) == Decimal("0.000003") * 100000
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
    d = json.loads(conditions())
    print(json.dumps({k: d["measured"][k] for k in ("all_rows", "main_series")}, indent=1))
    print(json.dumps(d["recommended"]["all_rows"], indent=1))
    print(json.dumps(d["birge_1941_table_1"], indent=1))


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
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
    with urllib.request.urlopen(req, timeout=120) as r:
        raw = r.read()
    time.sleep(2)
    return raw


def compare():
    bad = 0
    for url, want in SOURCES.items():
        if url in LARGE and "--all" not in sys.argv:
            print("skipped (over 100 MB; use --all)", url)
            continue
        try:
            raw = download(url)
        except Exception as e:  # noqa: BLE001
            print("FAIL", url, type(e).__name__)
            bad += 1
            continue
        print("same" if hashlib.sha256(raw).hexdigest() == want else "changed", "sha256", url)
        if url in NEEDLES:
            text = raw.decode("utf-8", errors="replace")
            if url == URL["cgpm"]:  # strip the tags of the web page only; OCR text can hold stray "<"
                text = re.sub(r"<[^>]+>", " ", text)
            text = " ".join(text.split())
            for n in NEEDLES[url]:
                ok = n in text
                bad += not ok
                print("  ok  " if ok else "  MISS", n)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    elif "--compare" in sys.argv:
        compare()
    else:
        write()
