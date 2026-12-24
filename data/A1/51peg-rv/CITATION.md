# How to cite the data

D. A. Fischer, G. W. Marcy and J. F. P. Spronck, "The Twenty-five Year Lick Planet Search", Astrophysical Journal Supplement Series 210, 5 (2014), doi:10.1088/0067-0049/210/1/5. Table 2, the radial velocities of 383 stars, as the CDS gives it in its VizieR catalogue J/ApJS/210/5 (doi:10.26093/cds/vizier.22100005), read at the mirror of the CfA, <https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/ApJS/210/5/table2&Name=217014>, on 24 December 2026.

The velocities were measured with the Hamilton spectrograph of Lick Observatory through a cell of iodine.

## The file of extract/

`51peg-lick.csv` has one row for each of the 354 spectra of 51 Pegasi (HD 217014), in the order of the table, from 1995 October to 2011 October. The columns are:

- `jd`: the Julian date of the spectrum (the column JD of VizieR plus 2400000).
- `rv_ms`: the radial velocity in m/s (RVel). Its zero is arbitrary: only the changes count.
- `rv_err_ms`: its error, m/s (e_RVel).
- `snr`: the signal-to-noise ratio of the spectrum (SNR).
- `dewar`: the dewar of the camera, 13 (1995 to 1997, 180 spectra), 6 (1998 to 2001, 45 spectra) or 8 (2002 to 2011, 129 spectra) (CCD). Each dewar has its own zero of the velocities.

A sine with one zero for each dewar, fitted by weighted least squares (`fetch.py`), has the best period 4.23080 days and the semi-amplitude $K = 55.6$ m/s. The residuals scatter by 7.6 m/s, more than the errors of the table, so $\chi^2$ is 2445 for 349 degrees of freedom. The extra scatter is the noise of the star and of the instrument, which the errors leave out.

In the book: `refs/fischer2014.yaml`. Used in A1, Chapter 13 (fig:exo-51peg, `figs/A1/a1-13-51peg.py`).
