# How to cite the data

The TESS light curve of HD 209458 (TIC 420814525), sector 56, 2-minute cadence, made by the TESS Science Processing Operations Center (SPOC) and obtained from MAST: the file `tess2022244194134-s0056-0000000420814525-0243-s_lc.fits`, <https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:TESS/product/tess2022244194134-s0056-0000000420814525-0243-s_lc.fits>, 2 039 040 bytes, SHA-256 `1b76b4a4b73e24954fa6e29a7e28a174685113ecdbad1bf10ef0e7b766ce99e9`. Downloaded on 23 December 2026.

The mission: G. R. Ricker and others, "Transiting Exoplanet Survey Satellite", Journal of Astronomical Telescopes, Instruments, and Systems 1, 014003 (2015), doi:10.1117/1.JATIS.1.1.014003.

The acknowledgement that MAST asks for (<https://archive.stsci.edu/publishing/mission-acknowledgements>, read on 2026-12-24): "This paper includes data collected with the TESS mission, obtained from the MAST data archive at the Space Telescope Science Institute (STScI). Funding for US Institutions for the TESS mission is provided by the NASA Explorer Program."

## The file of extract/

`hd209458-s56.csv` has one row for each of the 18 792 times of the file with a finite time and flux, in the order of the file. 18 791 of them have the flag 0. The times run from BTJD 2825.2626 to 2853.1426, 27.88 days, every 2 minutes. They have one gap of 1.14 days, from BTJD 2834.61, and three gaps of about 5 hours. The columns are:

- `time_btjd`: the time at the middle of the exposure, as the barycentric Julian date less 2457000 (the column TIME), to 7 decimals (0.01 s).
- `pdcsap_flux`: the flux in electrons per second after the corrections of the pipeline for the drifts of the telescope and for light from other stars in the aperture (PDCSAP_FLUX), to 3 decimals.
- `pdcsap_flux_err`: its error, one standard deviation (PDCSAP_FLUX_ERR), to 3 decimals.
- `quality`: the flags of the pipeline (QUALITY), 0 for good data.

The median flux of the good rows is 225 077 e/s, and the median error is 52.5 e/s, 2.3 parts in 10 000. The light curve holds eight transits of HD 209458 b.

In the book: `refs/ricker2015.yaml`. Used in A1, Chapter 13 (lab:exo-tess-transit, `figs/A1/a1-13-opening.py`, `figs/A1/a1-13-lab-fold.py`) and by `sims/A1/transit`.
