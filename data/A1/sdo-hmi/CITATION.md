# How to cite the data

Courtesy of NASA/SDO and the AIA, EVE, and HMI science teams. The browse images of the SDO website, NASA Goddard Space Flight Center, https://sdo.gsfc.nasa.gov/data/. Read on 22 December 2026 from:

- https://sdo.gsfc.nasa.gov/assets/img/browse/2024/05/04/20240504_003000_1024_HMIIF.jpg (the 0h and 0h15 images of that day are missing);
- the files `20240506_000000_1024_HMIIF.jpg`, `20240508_000000_1024_HMIIF.jpg`, `20240510_000000_1024_HMIIF.jpg` and `20240512_000000_1024_HMIIF.jpg` in the folders of their days;
- https://sdo.gsfc.nasa.gov/assets/img/browse/2024/05/08/20240508_000634_1024_0171.jpg.

The NOAA numbers of the spots come from the Solar Region Summaries of NOAA/SWPC and the USAF, read from https://www.ngdc.noaa.gov/stp/space-weather/swpc-products/daily_reports/solar_region_summaries/2024/05/.

The papers on the mission and its instruments:

- W. D. Pesnell, B. J. Thompson and P. C. Chamberlin, "The Solar Dynamics Observatory (SDO)", Solar Physics 275, 3-15 (2012), doi:10.1007/s11207-011-9841-3.
- P. H. Scherrer et al., "The Helioseismic and Magnetic Imager (HMI) Investigation for the Solar Dynamics Observatory (SDO)", Solar Physics 275, 207-227 (2012), doi:10.1007/s11207-011-9834-2.
- J. R. Lemen et al., "The Atmospheric Imaging Assembly (AIA) on the Solar Dynamics Observatory (SDO)", Solar Physics 275, 17-40 (2012), doi:10.1007/s11207-011-9776-8.

The images are browse products: JPEG files with a colour table, not calibrated intensities. The grey value is the luma of the colour (L = 0.299 R + 0.587 G + 0.114 B). It falls as the intensity falls, but not in proportion to it. The HMI images are "flattened", which means the limb darkening has been taken out. North is up and east is to the left.

`extract/hmi-20240504.csv`, `hmi-20240506.csv`, `hmi-20240508.csv`, `hmi-20240510.csv` and `hmi-20240512.csv` each hold one HMI intensitygram as a 256 x 256 grey image, the mean of each 4 x 4 block of the 1024 x 1024 JPEG. A line starting with `#` comes first. Then each of the 256 rows, from the top (north) down, has three columns:

- `row`: 0-255.
- `first_col`: the column of the first pixel given.
- `hex`: two hexadecimal digits per pixel, the grey value 0-255, for the pixels from `first_col` to the right.

The pixels not given are 0. Every pixel more than 1.02 disk radii from the centre is 0; this removes the label of the image and the JPEG noise off the disk.

`extract/aia171-20240508.csv` holds the AIA 171 angstrom image at 00:06:34 UT on 8 May 2024, in the same form. Every row is given in full (`first_col` 0), with the corona and the label of the image (text at the bottom left).

`extract/images.csv` has one row per image. The columns are:

- `file` and `source_jpeg`.
- `instrument`.
- `time_utc`, and `jd_utc`, the Julian Day of that time.
- `x_c_256`, `y_c_256`, `r_256`: the centre and radius of the disk in the 256 image, in pixels. Pixel (row I, column J) has its centre at x = J, y = I.
- `x_c_1024`, `y_c_1024`, `r_1024`: the same in the 1024 JPEG.
- `limb_rms_1024`: the rms residual of the circle fit to the limb, in pixels.
- `b0_deg`: the heliographic latitude of the disk centre.
- `p_deg`: the position angle of the solar north pole; the images are already turned, so it is not needed.
- `l0_deg`: the Carrington longitude of the disk centre.
- `semidiameter_arcsec`: the angular radius of the Sun as seen from the Earth.
- `arcsec_per_px_256`: the semidiameter over `r_256`.

For HMI the disk is measured: the half-intensity point of the limb on 360 rays, then a least-squares circle. For AIA it is nominal (0.6 arcsec per pixel at 4096 pixels, the Sun at the centre), since the limb of the corona is not a sharp edge. B0, P and L0 come from the formulas of Meeus, Astronomical Algorithms (2nd ed.), chapter 29, as seen from the centre of the Earth.

`extract/spots.csv` has two rows per HMI image: `main`, the largest dark core of NOAA 13664, and `other`, the largest of NOAA 13667, or of 13663 on 4 May, when 13667 was still behind the east limb. The columns are:

- `date`, `time_utc`, `spot`, `noaa`.
- `n_px_1024`: the pixels of the dark core in the 1024 image.
- `x_R`, `y_R`: its centroid, x to the west (right) and y to the north (up), in disk radii from the centre.
- `n_px_256`, `x_R_256`, `y_R_256`: the same measured on the 256 extract. They agree with the 1024 values within 0.02 R.
- `lon_cm_deg`, `lat_deg`: the heliographic longitude from the central meridian (west positive) and the latitude.
- `srs_location`: the location that the NOAA SRS gives for the region at 0h UT.

A dark core is a connected group of pixels inside 0.97 radii that are darker than 0.7 times the median of the disk inside 0.9 radii. This is the umbra together with the darkest penumbra next to it; a cut at 0.6 breaks the umbra of 13664 near the limb on 4 May into pieces.

`extract/rotation-fit.csv` has one row per spot. The columns are:

- `spot`, `noaa`, `n_images`, `mean_lat_deg`.
- `synodic_deg_per_day` and `se_deg_per_day`: the least-squares slope of the central-meridian longitude against time, and its standard error.
- `earth_deg_per_day`: the rate of the Sun's apparent longitude at the middle time.
- `sidereal_deg_per_day`: the synodic rate plus the Earth's rate.
- `sidereal_period_days` and `se_period_days`.

In the book: `refs/sdo2026.yaml`, `refs/pesnell2012.yaml`, `refs/scherrer2012.yaml`, `refs/lemen2012.yaml`, `refs/swpc2026srs.yaml` and `refs/meeus1998.yaml`.
