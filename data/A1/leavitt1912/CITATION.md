# How to cite the data

Henrietta S. Leavitt and Edward C. Pickering, "Periods of 25 variable stars in the Small Magellanic Cloud", Harvard College Observatory Circular 173, 1-3 (1912), bibcode 1912HarCi.173....1L. The circular says that the statement "has been prepared by Miss Leavitt"; it is signed by Edward C. Pickering and dated March 3, 1912. The scan is in the NASA Astrophysics Data System: <https://articles.adsabs.harvard.edu/pdf/1912HarCi.173....1L>.

## A transcription

No machine-readable copy of Table I was found (VizieR has no catalogue of it; searched on 2026-12-23). The 25 rows of `extract/leavitt1912.csv` were typed by hand from the scan of page 2 and read a second time, row by row, against the scan at 600 dpi. `fetch.py` holds the typed table, downloads the scan, checks its SHA-256 and writes the extract. It also checks that the rows are in the order of the period, as the circular says they are, and that each maximum is brighter than its minimum.

Three things in the print:

- The residual of the minimum of H 1742 is printed "+C.2". It is read as +0.2.
- The epochs of H 824 and H 821 are printed "4." and "97.", with no decimal digit. They are kept so.
- Nine Harvard numbers are in italics (1413, 1460, 1422, 1492, 1355, 1610, 1365, 1351 and 822), which marks a period "not published hitherto" (page 1). The text of page 2 speaks of "the periods of 8 additional variables". Page 1 says that the periods of seventeen stars were published before, in H.A. 60, No. 4, Table VI, and 17 + 8 = 25. So one of the nine italic numbers does not fit the count of the text. The extract keeps the italics as printed.

## Columns

- `harvard`: the Harvard number of the variable (H.).
- `new`: 1 if the number is in italics (a period new in 1912), else 0.
- `mag_max`, `mag_min`: the photographic magnitude at maximum and at minimum, "as read from the light curve", on the provisional scale of magnitudes of the time.
- `epoch_d`: the epoch of a maximum in days after JD 2,410,000.
- `period_d`: the period in days.
- `res_max`, `res_min`: the residuals of the maximum and of the minimum from the two straight lines of Leavitt's Figure 2 (magnitude against the logarithm of the period), in magnitudes.

The text of page 2 gives the slope of those lines: "The logarithm of the period increases by about 0.48 for each increase of one magnitude in brightness."

In the book: `refs/leavitt1912.yaml`.
