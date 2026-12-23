# How to cite the data

Courtesy of NASA/SDO and the AIA, EVE, and HMI science teams. HMI data from the Joint Science Operations Center, Stanford University, https://jsoc1.stanford.edu/data/hmi/. Read on 23 December 2026:

- https://jsoc1.stanford.edu/data/hmi/GS_intensity/2024/05/08/hmi.Ic_2024.05.08_00:00:00_TAI_4096x4096.gif, the continuum intensity of 8 May 2024 at 0h TAI, with the limb darkening;
- https://jsoc1.stanford.edu/data/hmi/fits/2024/05/08/hmi.M_720s.20240508_000000_TAI.fits, the line-of-sight magnetic field of the same time, in gauss.

The papers on the mission and the instrument:

- W. D. Pesnell, B. J. Thompson and P. C. Chamberlin, "The Solar Dynamics Observatory (SDO)", Solar Physics 275, 3-15 (2012), doi:10.1007/s11207-011-9841-3.
- P. H. Scherrer et al., "The Helioseismic and Magnetic Imager (HMI) Investigation for the Solar Dynamics Observatory (SDO)", Solar Physics 275, 207-227 (2012), doi:10.1007/s11207-011-9834-2.

Both images have the solar north up and the east to the left. The intensity GIF is 4096 x 4096 pixels of 0.507 arcsec. Its grey values have no stated scale, and they fall towards the limb faster than the intensity does, so they show the limb darkening but do not measure it. The magnetogram is 1024 x 1024 pixels of 2.016 arcsec, and gives the component of the field along the line of sight, positive towards the observer.

`extract/ic-disk.csv` is the intensity image as 256 x 256 grey values, the means of 16 x 16 pixels, in the form of ../sdo-hmi: a line starting with `#`, then `row`, `first_col` and `hex`, two hexadecimal digits per pixel from `first_col` on; the pixels not given are 0. Every pixel more than 1.02 disk radii from the centre is 0.

`extract/ic-profile.csv` has the median grey value in 40 rings of width 0.025 disk radius (`r_mid`), divided by the median inside 0.1 radius (`grey_ratio`), and the number of pixels of 4 x 4 means in each ring (`n_px`).

`extract/ic-spot.csv` is the group of spots NOAA 13664 in a box of 320 x 192 arcsec, as 320 x 192 grey values, the means of 2 x 2 pixels of the GIF, in the same form, all rows full.

`extract/m-spot.csv` is the magnetogram over the same box: 96 rows of 160 values in gauss, rounded, the rows from the north down. A line starting with `#` comes first, then the columns `row` and `c0` to `c159`.

`extract/images.csv` gives the centre `x_c_4096`, `y_c_4096` and the radius `r_4096` of the disk in the GIF (pixel (row i, column j) has its centre at x = j, y = i), the angular radius `rsun_obs_arcsec` of the Sun from the FITS header, the scale `arcsec_per_px` of the GIF, the centre, the first row and column and the size of the box in the GIF, and the scale, the first row (counted from the south), the first column and the size of the box in the FITS image.

In the book: `refs/pesnell2012.yaml`, `refs/scherrer2012.yaml` and `refs/jsoc2026.yaml`.
