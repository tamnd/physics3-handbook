# How to cite the data

B. J. Fulton, E. A. Petigura, A. W. Howard and others, "The California-Kepler Survey. III. A Gap in the Radius Distribution of Small Planets", Astronomical Journal 154, 109 (2017), doi:10.3847/1538-3881/aa80eb. Table 2, the planets of the filtered sample with their detection statistics, as the CDS gives it in its VizieR catalogue J/AJ/154/109, read at the mirror of the CfA, <https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/AJ/154/109/table2&-out=KOI,Per,Rad,E_Rad,e_Rad,DProb,TProb,Weight&-out.max=unlimited>, on 24 December 2026. The main site of the CDS gave 404 that day. The answer was 60 075 bytes, with SHA-256 f8aeffd3586bd863dd9ef2adf636c65dcb714b379f8c2b5e54626d0b2ba1008f; its header holds the date of the query, so a new answer has another checksum, but the same rows.

The radii come from the spectra of the stars taken by the California-Kepler Survey at the Keck telescope, with the depths of the transits from Kepler. The sample keeps planets with periods under 100 days, around stars brighter than 14.2 in the band of Kepler, with an impact parameter under 0.7, as the paper explains.

## The file of extract/

`cks-radii.csv` has one row for each of the 900 planets of the table, in its order. The columns are:

- `koi`: the number of the Kepler object of interest (KOI).
- `period_d`: the period of the orbit, days (Per).
- `radius_re`, `radius_hi_re`, `radius_lo_re`: the radius of the planet and its upper and lower errors, Earth radii (Rad, E_Rad, e_Rad).
- `p_det`: the chance that the search detects such a planet (DProb).
- `p_transit`: the chance that its orbit is seen to transit (TProb).
- `weight`: the weight of the planet in counts of occurrence, one over its search completeness (Weight).

The numbers are those of the table. In bins of 0.06 in the logarithm of the radius, the bin from 1.73 to 1.99 Earth radii holds 49 planets, against 82 and 90 in the bins on either side (`fetch.py`).

In the book: `refs/fulton2017.yaml`. Used in A1, Chapter 13 (fig:exo-valley, `figs/A1/a1-13-valley.py`).
