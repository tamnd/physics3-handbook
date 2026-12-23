# How to cite the data

## The image

Webb's First Deep Field, the galaxy cluster SMACS 0723, NIRCam, image weic2209a, released 12 July 2022 (release weic2209). Credit: NASA, ESA, CSA, and STScI. <https://esawebb.org/images/weic2209a/>, file <https://cdn.esawebb.org/archives/images/publicationjpg/weic2209a.jpg> (3920 x 4000 pixels). It is under CC BY 4.0 (<https://creativecommons.org/licenses/by/4.0/>); see LICENSE.md for the quoted terms and the changes that must be named after the credit line. The pages were read on 2026-12-23.

## The galaxy

The circled galaxy is number 4590 of A. C. Carnall, R. Begley, D. J. McLeod et al., "A first look at the SMACS0723 JWST ERO: spectroscopic redshifts, stellar masses, and star-formation histories", *Monthly Notices of the Royal Astronomical Society: Letters* 518, L45-L50 (2023), doi:[10.1093/mnrasl/slac136](https://doi.org/10.1093/mnrasl/slac136), arXiv:[2207.08778](https://arxiv.org/abs/2207.08778). Table 2 (page 5 of arXiv:2207.08778v2) gives its spectroscopic redshift z = 8.498, its place RA 110.85933 deg, Dec -73.44916 deg, and a lensing magnification of 10.09. The redshift comes from the NIRSpec spectrum of the same programme.

The check of the image coordinates uses Gaia DR3: Gaia Collaboration, A. Vallenari, A. G. A. Brown, T. Prusti et al., "Gaia Data Release 3: Summary of the content and survey properties", *Astronomy & Astrophysics* 674, A1 (2023), doi:[10.1051/0004-6361/202243940](https://doi.org/10.1051/0004-6361/202243940), through VizieR, table I/355/gaiadr3, queried 2026-12-23.

## The grids

Each grid file starts with a line `#` that gives the credit, the image, the licence, the crop box, the block size, the grid size, the north angle and the scale. Then come the columns `row` (from 0 at the top), `first_col` (always 0) and `hex` (two hexadecimal digits per pixel, the grey value 0 to 255, from left to right), as in data/A1/jwst-images.

The grey value is the luma of the colour (0.299 R + 0.587 G + 0.114 B), averaged over a block of pixels and rounded. The image is colour-mapped for show, so the grey value rises with the brightness but is not a calibrated intensity.

| File | Part of the JPEG | Block (pixels) | Grid (w x h) | Arcsec per grid pixel |
|---|---|---|---|---|
| `smacs0723-weic2209a.csv` | the whole image | 16 x 16 | 245 x 250 | 0.5554 |
| `smacs0723-weic2209a-zoom.csv` | 200 x 200 pixels around galaxy 4590 (crop box 814 2032 1014 2232) | 2 x 2 | 100 x 100 | 0.0694 |

Grid pixel (x, y), counted from 0 at the top left, has its centre at pixel x0 + b x + (b - 1) / 2, y0 + b y + (b - 1) / 2 of the JPEG, where b is the block size and (x0, y0) the top left corner of the crop box.

## `extract/images.csv`

One row per grid file, with the columns `file`, `image_id`, `page`, `source_url`, `source_size`, `crop_box`, `block`, `grid_w`, `grid_h`, `credit`, `licence`, `date`, `arcsec_per_px` (per grid pixel), `north_deg` and `east_deg` (the directions of north and east in degrees clockwise from the top), `scale_from`, `target`, `target_z`, `target_ra`, `target_dec`, and `x`, `y` (the place of the galaxy in grid pixels).

How the place was found. The JPEG carries AVM coordinates for the full-size image (4537 x 4630): a tangent projection with a reference point, a scale and a rotation. `fetch.py` scales them to the JPEG and places the galaxy from them: JPEG pixel (914.32, 2131.91). The scale is 0.03471 arcsec per JPEG pixel, and north is 325.03 degrees clockwise from the top. East is 90 degrees anticlockwise from north, so the image is not mirrored. Two checks:

- The galaxy is a small red spot in the JPEG. The centroid of the red channel within 4 pixels of the AVM place lies 0.027 arcsec from it, with a red peak of 193 over a median of 27.
- What the Gaia check covers. There are 16 Gaia DR3 stars of G < 19 in the search circle. Most are saturated or fall outside the frame, and only 3 of them have a core at least 60 grey levels above the background near their AVM place. For these 3 the median offset between the measured and the AVM place is 2.20 JPEG pixels (0.076 arcsec). So the check confirms the zero point of the coordinates to about 0.1 arcsec, but 3 stars are too few to fit the scale and the rotation, as data/A1/jwst-images does; these come from the AVM numbers of the file. The Gaia positions are for epoch 2016.0, and their proper motions are left out.
