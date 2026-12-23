# How to cite the data

## The images

- The Milky Way over Paranal, "From the stairs to the stars", ESO Picture of the Week potw2509a, released 3 March 2025. Credit: F. Millour/ESO. <https://www.eso.org/public/images/potw2509a/>, file <https://cdn.eso.org/images/large/potw2509a.jpg> (6000 x 3934 pixels). A person stands on the platform at the top of the staircase to the Auxiliary Telescopes of the VLT, near the middle of the picture. The yellow beams are the laser guide stars of the VLT.
- The whole sky in visible light, "The Milky Way panorama", image eso0932a, released 14 September 2009 (release eso0932). Credit: ESO/S. Brunier. <https://www.eso.org/public/images/eso0932a/>, file <https://cdn.eso.org/images/large/eso0932a.jpg> (6000 x 3000 pixels).
- Barnard 68 in visible light, "How to become a star", image eso0102a, released 10 January 2001 (release eso0102). Credit: ESO. <https://www.eso.org/public/images/eso0102a/>, file <https://cdn.eso.org/images/large/eso0102a.jpg> (4193 x 4193 pixels). The page says: "It was obtained with the 8.2-m VLT ANTU telescope and the multimode FORS1 instrument in March 1999." The bands are B (440 nm), V (557 nm) and I (768 nm). The field of view is "6.83 x 6.83 arcminutes", and "North is 0.1° right of vertical".
- Barnard 68 in the near infrared, "Looking through the Dark Cloud B68", image eso9934a, released 2 July 1999 (release eso9934). Credit: ESO. <https://www.eso.org/public/images/eso9934a/>, file <https://cdn.eso.org/images/large/eso9934a.jpg> (3000 x 3008 pixels). The image was "obtained on March 8-9, 1999, with the SOFI instrument at the ESO 3.5-m New Technology Telescope (NTT) at La Silla", in J (1.25 microns), H (1.65 microns) and Ks (2.16 microns). The field of view is "4.87 x 4.89 arcminutes", and "North is 0.1° left of vertical". The caption says: "North is up and East is left."

All four are under CC BY 4.0. See LICENSE.md for the quoted terms and for the changes that must be named after the credit line. The pages were read on 2026-12-23.

The infrared map of the sky is from COBE DIRBE: the Zodi-Subtracted Mission Average (ZSMA) map of band 2A, at 2.2 microns, version Pass 3B. It is the cryogenic mission of 11 December 1989 to 21 September 1990 with the modelled zodiacal light taken away. The file is <https://lambda.gsfc.nasa.gov/data/cobe/dirbe/zsma/DIRBE_BAND2A_ZSMA.FITS>, and the galactic coordinates of its pixels come from <https://lambda.gsfc.nasa.gov/data/cobe/dirbe/ancil/skyinfo/DIRBE_SKYMAP_INFO.FITS>, both on LAMBDA, NASA GSFC. The reference given in the file is the "COBE/DIRBE Explanatory Supplement, ed. M.G. Hauser, T. Kelsall, D. Leisawitz, and J. Weiland, COBE Ref. Pub. No. 97-A (Greenbelt,MD: NASA/GSFC)". The intensities are in MJy/sr, "quoted at the nominal wavelength for a source with nu*I(nu) = constant" (the FITS header). The DIRBE pixels are 0.32 degrees, and SkyView gives the resolution as "ca. .75 deg".

The bright stars come from the Bright Star Catalogue, 5th revised edition: D. Hoffleit and W. H. Warren Jr. (1991), VizieR V/50, queried 2026-12-23 with `-source=V/50/catalog&-out=HR,GLON,GLAT,Vmag&Vmag=%3C3&-out.max=1000&-sort=Vmag`.

## The grids

Each grid file starts with a line `#` that gives the credit, the image, the licence, the block size, the grid size and the scale. Then come the columns:

- `row`: the row of the grid, from 0 at the top.
- `first_col`: the first column given, always 0 here.
- `hex`: two hexadecimal digits per pixel, the value 0 to 255, from left to right.

For the ESO images the value is the luma of the colour (0.299 R + 0.587 G + 0.114 B), or one colour channel, averaged over a block of pixels and rounded half up. These are pictures made for show. The value rises with the brightness, but it is not a calibrated intensity.

| File | Image | Block (pixels) | Grid (w x h) | Scale of a grid pixel |
|---|---|---|---|---|
| `opening-potw2509a.csv` | potw2509a, grey | 24 x 24 | 250 x 163 | none (a photograph) |
| `opening-potw2509a-red.csv`, `-green.csv`, `-blue.csv` | potw2509a, one colour channel each | 24 x 24 | 250 x 163 | none |
| `sky-visible-eso0932a.csv` | eso0932a, grey | 20 x 20 | 300 x 150 | 1.1993 deg in l, 1.2001 deg in b |
| `sky-nir-dirbe-2p2um.csv` | COBE DIRBE 2.2 microns, log intensity | the cells of the eso0932a grid | 300 x 150 | the same |
| `barnard68-visible-eso0102a.csv` | eso0102a, grey, the whole field | 21 x 21 | 199 x 199 | 2.0538 arcsec |
| `barnard68-visible-cut-eso0102a.csv` | eso0102a, grey, cut to the field of eso9934a | 15 x 15 | 200 x 200 | 1.4670 arcsec |
| `barnard68-infrared-eso9934a.csv` | eso9934a, grey | 15 x 15 | 200 x 200 | 1.4621 arcsec |

Grid pixel (x, y), counted from 0 at the top left, has its centre at pixel b x + (b - 1) / 2, b y + (b - 1) / 2 of the source image (or of the cut), where b is the block size. The pixels left over at the right and the bottom are dropped.

### The sky maps

The page of eso0932a says the panorama puts "the Galactic Plane running horizontally through the image", but it gives no coordinates. `fetch.py` measures them. It filters the grey image (the mean of 5 x 5 pixels minus the mean of 25 x 25), and looks for the 168 BSC stars with V < 3 and |b| < 80. A shift of (54, -34) pixels from a plate carree map with l = 0 at the middle puts the most light under them. Each star is then taken at the brightest filtered pixel within 15 pixels. An affine fit from (l', b) to the pixel (x, y), with l' = l in (-180, 180], keeps all 168 stars:

x = 3053.38 - 16.6763 l' - 0.0065 b,  y = 1466.65 - 0.0042 l' - 16.6652 b  (JPEG pixels, centres at integers, from the top left)

The rms of the residuals is 11.1 JPEG pixels, or 0.66 degrees. By band of |b| it is 0.60 deg (0 to 20, 93 stars), 0.75 (20 to 40, 36 stars), 0.75 (40 to 60, 26 stars) and 0.67 (60 to 80, 13 stars). The panorama is a mosaic, so it bends a little against an exact plate carree, by about half a grid pixel. The scale is 16.68 pixels per degree in l and 16.67 in b: a plate carree in galactic coordinates, with l growing to the left and b upwards. The centre of the image is at l = 3.23, b = -1.97. The left edge is at l = 183.13 and the right edge at l = 183.33, a gap of 0.2 degrees. The top edge is at b = 88.04 and the bottom edge at b = -91.98, so the last two rows go past the south pole of the fit. Where x > 5999.5, a place is taken with l' + 360.

`sky-axes.csv` gives `axis` (`col` or `row`), `index` and `value_deg`: the l of each column, on the row of b = 0, and the b of each row, on the column of l = 0, both from the fit. Column 151 is at l = 1.43 and column 152 at l = 0.23, and b = 0 falls on row 72.9.

`sky-stars.csv` gives the stars of the fit: `hr`, `vmag`, `l_deg`, `b_deg`, the measured place `x_grid`, `y_grid` and the place from the fit `x_fit`, `y_fit`, in grid pixels, `offset_deg` and `in_fit` (1 for all 168). The largest offset is Sirius (HR 2491), at 1.06 degrees.

`sky-nir-dirbe-2p2um.csv` is the DIRBE map on the same grid, so the two sky files line up cell by cell. The 393216 DIRBE pixels (none flagged) are mapped with the fit above. The mean intensity of the pixels in each cell is taken, a median of 10 pixels a cell. 357 pixels fall outside the grid: those in the gap at l = 183.1 to 183.3, and those north of b = 88.04, the top edge. 1722 cells, near the poles where the cells are small, get no pixel, and they take the pixel nearest to their centre on the sphere. The cell means run from 0.0311 to 58.67 MJy/sr. The value is g = 255 (log10 I - lo) / (hi - lo), rounded and clipped to 0 to 255, with lo = -1.381 and hi = 1.198, the 1st and 99.9th percentiles of log10 I over the cells. So I = 10^(-1.381 + 2.579 g / 255) MJy/sr. The cells fainter than about 0.042 MJy/sr are 0, and the brightest 0.1 percent, near the Galactic centre, are 255. At high latitude the map is speckled with single bright stars, each a DIRBE pixel. The brightest row of the map (the mean over the row) is row 73, at b = -0.2.

### Barnard 68

The two images point at the same place: RA 17 22 38.23, Dec -23° 49' 34.19" for eso0102a, and RA 17 22 38.21, Dec -23° 49' 34.93" for eso9934a (the ESO pages). The scales are those of the AVM in the files: 0.09780 arcsec per JPEG pixel for eso0102a and 0.09748 for eso9934a. As a check, 4193 x 0.09780 = 410.1 arcsec = 6.83 arcmin and 3000 x 0.09748 = 292.4 arcsec = 4.87 arcmin, as on the pages. For both, north is up to 0.1 degree and east is left.

`barnard68-visible-cut-eso0102a.csv` is the box x 606 to 3605, y 570 to 3569 of eso0102a. It is centred on the place of the centre of the eso9934a grid (RA 260.66396, Dec -23.83199 from the AVM of eso9934a), which falls at pixel (2105.4, 2069.0) of eso0102a. So the cut and `barnard68-infrared-eso9934a.csv` show the same field, 4.89 and 4.87 arcmin across. Their scales differ by 0.3 percent, which is 0.7 grid pixel across the grid. The cross correlation of the two grids (each minus its mean of 9 x 9 pixels) peaks at a shift of (0, 0) grid pixels. In the visible the cloud is black, with no stars in its middle. In the infrared, stars show through it.

## `extract/images.csv`

One row per grid file. The columns:

- `file`, `image_id`, `page`, `source_url`, `source_size` (w x h of the downloaded file, or the number of DIRBE pixels).
- `crop_box`: x0 y0 x1 y1 of the part of the source image used, in pixels, x1 and y1 not included.
- `block`, `grid_w`, `grid_h`.
- `values`: what the numbers 0 to 255 are.
- `credit`, `licence`, `date` (the release date, or for DIRBE the dates of the data, dd/mm/yy).
- `scale_x`, `scale_y`, `scale_unit`: the size of a grid pixel.
- `north_deg`: for Barnard 68, the direction of north in degrees clockwise from the top of the grid, from the ESO page.
- `scale_from`, `note`: how the scale was found, and the fit, edges and checks.

## Where the numbers come from

- The credit lines, release dates, sizes, instruments, bands, fields of view, orientations and positions: the ESO image pages, checked by `fetch.py`.
- The projection of eso0932a: the fit to the BSC above. The ESO page gives none.
- The DIRBE wavelength, the units, the product and the dates: the FITS headers (`WAVE2 = '2.2 microns'`, `PRODUCT = 'B2A_ZSMA'`, `TUNIT2 = 'MJy/sr'`, `DATE-BEG = '11/12/89'`, `DATE-END = '21/09/90'`). The pixel size and the resolution: SkyView, section COBEZSMA ("Scale 0.32 deg/pix", "Resolution ca. .75 deg").

Written by `fetch.py` for Physics 3.0, volume A1, chapter 10.

In the book: `refs/eso2025stairs.yaml`, `refs/eso2009panorama.yaml`, `refs/eso2001b68.yaml`, `refs/eso1999b68.yaml` and `refs/cobe1997dirbe.yaml`.
