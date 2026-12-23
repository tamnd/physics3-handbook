# How to cite the data

Particle Data Group, S. Navas et al., "Review of Particle Physics", Physical Review D 110, 030001 (2024), doi:10.1103/PhysRevD.110.030001. The data are the listing "n MEAN LIFE" in the neutron Particle Listings. It was read on 2026-12-23 in the PDF that PDG serves, at https://pdg.lbl.gov/2024/listings/rpp2024-list-n.pdf on the web. The values are on page 3, the footnotes and the ideogram on page 4.

The extract has one table. `measurements.csv` holds the 29 measurements of the free neutron lifetime that the listing prints, in its order. The columns are these:

- `order`, `document_id` and `year`: the place in the listing, the PDG document id (author and two digits of year) and the full year. The listing cuts three names short; the extract gives them in full.
- `reference` and `doi`: the journal as the listing prints it, and the DOI that the PDG API gives (empty for some old papers).
- `value_s`, `stat_s`, `syst_plus_s`, `syst_minus_s`, `single_error_s` and `printed`: the value in seconds and its errors as printed. A row with one error has it in `single_error_s`.
- `footnote`, `tecn` and `comment`: the footnote number, the technique code and the comment of the listing.
- `method` and `method_basis`: bottle, beam, other or not stated, and where that comes from.
- `pdg_used` and `status`: whether PDG uses the row in its average, and else why not.
- `u_plus_s`, `u_minus_s` and `u_s`: statistical and systematic uncertainty in quadrature, on each side, and their mean.
- `pdg_chi2_printed`: the term of the row in the chi-square of the ideogram.
- `primary_check`: what the primary paper prints, where it was read.

A bottle value counts the ultracold neutrons left in a material or magnetic trap after a storage time. A beam value counts the decay protons from a cold neutron beam. WILSON 21 is neither; it uses neutrons that leave the Moon.

`conditions.json` gives what the listing prints: the average 878.4 ± 0.5 s, the scale factor 1.8 and the ideogram. It gives the head text of the listing and its footnotes. It gives the weighted means, chi-squares and Birge ratios of six sets, computed by `fetch.py`. It gives the gap between bottle and beam, the 2025 and 2026 editions, and the SHA-256 sums of the files read.

On the uncertainty: PDG adds the statistical and systematic errors in quadrature, and so does the extract. PDG averages only the eight best bottle values. Their chi-square is 23.3 for 7 degrees of freedom, so PDG multiplies the error by 1.8. The two current beam values, YUE 13 and BYRNE 96, average 887.97(2.04) s. The eight bottle values average 878.39(26) s. The difference, 9.6 s, is 4.7 times its standard uncertainty. The stated errors do not cover it. Gonzalez and colleagues (2021, page 1) name two causes: new physics, or systematic effects not yet found in one method. Two rows have asymmetric errors. `fetch.py` treats them both as PDG does and with a plain mean of the two sides. The PDG way reproduces every printed number.

The primary papers that are open on arXiv agree with the listing: GONZALEZ 21, YUE 13, PATTIE 18, SEREBROV 18 and SEREBROV 05. For EZHOV 18 only the 2014 preprint was read, with a total error 1.9 s. YUE 13 prints its total as 2.3 s in Eq. (4), where the quadrature sum is 2.25 s. The 2026 edition of PDG replaces GONZALEZ 21 by MUSEDINOVIC 25 and gives 878.3 ± 0.4 s. The extract keeps the 2024 edition as the record.

In the book: `refs/navas2024.yaml`, `refs/gonzalez2021.yaml`, `refs/yue2013.yaml`, `refs/pattie2018.yaml`, `refs/serebrov2018.yaml`, `refs/serebrov2005.yaml`, `refs/ezhov2018.yaml`, `refs/czarnecki2018.yaml`, `refs/takahashi2026.yaml`. F2 uses the data in Chapter 12, for the disagreement of bottle and beam. It shows the values grouped by method, and runs the simulation `wmean` on them.
