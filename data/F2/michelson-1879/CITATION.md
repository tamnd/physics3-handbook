# How to cite the data

A. A. Michelson, "Experimental Determination of the Velocity of Light, Made at the U.S. Naval Academy, Annapolis", Astronomical Papers Prepared for the Use of the American Ephemeris and Nautical Almanac, Vol. I, Part III, pp. 109-145 (Washington, 1880). The table of the 100 sets is on pp. 135-138. Read on 2026-12-23 in the Project Gutenberg text (eBook 11753). Every set was then read against the page scans of Vol. I at the Internet Archive (item 01Astronomicalpap00newcgoog). Michelson's revision of 1891 is in Astronomical Papers Vol. II, Part IV, pp. 243-244. Newcomb's list of results is in Vol. II, Part III, p. 202.

The extract has four tables and a file of conditions.

`observations.csv` holds the 100 sets of June 5 to July 2, 1879, one row each, in the printed order, which is the order in time. The columns are:

- `order`: 1 to 100.
- `page`: 135 to 138, 25 sets to a page.
- `date`: the date as 1879-MM-DD. `date_printed` is the date as the table prints it.
- `distinctness`: distinctness of the image, 3 good, 2 fair, 1 poor.
- `temperature_F`: temperature in degrees Fahrenheit.
- `deflected_image`, `slit`, `displacement`: position of the deflected image, position of the slit, and displacement of the image, in turns of the micrometer screw.
- `difference_greatest_least`: difference between the greatest and least readings of the set. For sets 25 and 26 it is in seconds.
- `B`: beats per second between the electric fork and the standard fork.
- `Cor`: correction of the standard fork rate for temperature.
- `n_rev_per_s`: revolutions per second of the mirror.
- `radius_ft`: radius of measurement in feet.
- `screw_turn`: value of one turn of the screw.
- `V_air_km_s`: velocity of light in air in km/s, as printed.
- `remarks`: the remarks as printed.
- `note`: where the scan and the Gutenberg text differ, and where printed numbers disagree with each other.

`recomputed.csv` puts each printed value beside the same value recomputed by Michelson's formulae of p. 133. It holds V from the printed displacement, screw value, radius and n. It also holds the displacement from the two positions and Cor as 0.012 × (65 − T). The last columns are the fork rate 256.070 + B + Cor and n over that rate. `corrections.csv` lists Michelson's corrections, constants and error estimates in his order, numbered, with the values as printed and their pages. `groups.csv` gives the groupings of p. 139 beside the same groups recomputed from the table where the table shows the sets.

`conditions.json` gives the count, the mean, the sample standard deviation and the standard uncertainty of the mean, unrounded. It also gives Michelson's final result, his revision of 1891, Newcomb's list and the distance of each value from c = 299792.458 km/s. It ends with what later authors say about the high value, and the SHA-256 sums of the files as read.

The uncertainty. The 100 values in air have mean 299852.4 km/s and sample standard deviation 79.01 km/s. The standard uncertainty of the mean is 7.90 km/s. Michelson's ±51 km/s is not a standard uncertainty. It is a "limiting value of the error". It adds the constant errors, all taken in the same direction, to the probable error of the result (p. 141). His final 299944 ± 51 km/s in vacuo is 151.5 km/s above c. That is 2.97 times his ±51, and 19.2 times the standard uncertainty of the mean. In 1891 Michelson found two errors and lowered the result by 34 km/s to 299910 ± 50 km/s. In 1879 he had measured r along the hypothenuse of a triangle instead of its base. He also withdrew the temperature correction of +12 km/s. No source read here explains the rest of the excess.

In the book: `refs/michelson1880.yaml`, `refs/michelson1891.yaml`, `refs/newcomb1891.yaml`, `refs/mackay2000.yaml`, `refs/henrion1986.yaml`, `refs/stigler1977.yaml`, `refs/cgpm1983.yaml`. F2 uses the data in Chapter 12, section 03. There they give the histogram with the mean, the interval and the modern value, and Michelson's corrections and the one he missed.
