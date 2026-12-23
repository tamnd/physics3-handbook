# How to cite the data

## The images

- The Crab Nebula, NIRCam and MIRI, image weic2326a, released 30 October 2023 (release weic2326). Credit: NASA, ESA, CSA, STScI, T. Temim (Princeton University). <https://esawebb.org/images/weic2326a/>, file <https://cdn.esawebb.org/archives/images/publicationjpg/weic2326a.jpg> (4000 x 3483 pixels).
- The Ring Nebula M57, NIRCam, image weic2320b, released 21 August 2023 (release weic2320). Credit: ESA/Webb, NASA, CSA, M. Barlow, N. Cox, R. Wesson. <https://esawebb.org/images/weic2320b/>, file <https://cdn.esawebb.org/archives/images/publicationjpg/weic2320b.jpg> (3943 x 4000 pixels).
- Betelgeuse, four SPHERE images from the VLT, image eso2109a, released 16 June 2021 (press release eso2109). Credit: ESO/M. Montargès et al. <https://www.eso.org/public/images/eso2109a/>, file <https://cdn.eso.org/images/original/eso2109a.tif> (1866 x 878 pixels). The images come from M. Montargès, E. Cannon, E. Lagadec et al., "A dusty veil shading Betelgeuse during its Great Dimming", *Nature* 594, 365-368 (2021), doi:[10.1038/s41586-021-03546-8](https://doi.org/10.1038/s41586-021-03546-8), arXiv:[2201.10551](https://arxiv.org/abs/2201.10551).

All three are under CC BY 4.0 (<https://creativecommons.org/licenses/by/4.0/>); see LICENSE.md for the quoted terms and the changes that must be named after the credit line. The pages were read on 2026-12-22.

The positions and parallaxes come from Gaia DR3: Gaia Collaboration, A. Vallenari, A. G. A. Brown, T. Prusti et al., "Gaia Data Release 3: Summary of the content and survey properties", *Astronomy & Astrophysics* 674, A1 (2023), doi:[10.1051/0004-6361/202243940](https://doi.org/10.1051/0004-6361/202243940), through VizieR, table I/355/gaiadr3, queried 2026-12-22.

## The grids

Each grid file starts with a line `#` that gives the credit, the image, the licence, the block size, the grid size and, for the Webb images, the north angle and the scale. Then come the columns:

- `row`: the row of the grid, from 0 at the top.
- `first_col`: the first column given, always 0 here.
- `hex`: two hexadecimal digits per pixel, the grey value 0 to 255, from left to right.

The grey value is the luma of the colour (0.299 R + 0.587 G + 0.114 B), averaged over a block of pixels and rounded. These are pictures colour-mapped for show. The grey value rises with the brightness but is not a calibrated intensity. The core of the Crab pulsar is saturated in the JPEG (255).

| File | Image | Block (pixels) | Grid (w x h) | Arcsec per grid pixel |
|---|---|---|---|---|
| `crab-weic2326a.csv` | weic2326a, grey | 16 x 16 | 250 x 217 | 1.3127 |
| `crab-weic2326a-red.csv`, `-green.csv`, `-blue.csv` | weic2326a, one colour channel each | 32 x 32 | 125 x 108 | 2.6255 |
| `ring-weic2320b.csv` | weic2320b, grey | 16 x 16 | 246 x 250 | 0.5211 |
| `betelgeuse-2019-01.csv` | eso2109a, panel 1 (January 2019) | 3 x 3 | 154 x 247 | not stated |
| `betelgeuse-2019-12.csv` | eso2109a, panel 2 (December 2019) | 3 x 3 | 155 x 247 | not stated |
| `betelgeuse-2020-01.csv` | eso2109a, panel 3 (January 2020) | 3 x 3 | 155 x 247 | not stated |
| `betelgeuse-2020-03.csv` | eso2109a, panel 4 (March 2020) | 3 x 3 | 154 x 247 | not stated |

Grid pixel (x, y), counted from 0 at the top left, has its centre at pixel b x + (b - 1) / 2, b y + (b - 1) / 2 of the source image, where b is the block size. The pixels left over at the right and the bottom are dropped.

## `extract/images.csv`

One row per grid file. The columns:

- `file`, `image_id`, `page`, `source_url`, `source_size` (w x h of the downloaded file).
- `crop_box`: x0 y0 x1 y1 of the part of the source image used, in pixels, x1 and y1 not included.
- `block`, `grid_w`, `grid_h`.
- `credit`, `licence`, `date` (the release date for the Webb images, the month of the panel from the ESO caption for Betelgeuse).
- `arcsec_per_px`: arcsec per grid pixel, from the fit to Gaia DR3 below. `arcsec_per_px_avm`: the same from the coordinates in the file (AVM). `scale_from`: how it was found.
- `north_deg`, `east_deg`: the directions of north and east, in degrees clockwise from the top of the grid. `north_deg_avm`: north from the AVM. `orient_from`: how they were found.
- `target`: the star whose place is given.
- `x`, `y`: the place of the target measured on the image, in grid pixels.
- `x_gaia`, `y_gaia`: the place of the Gaia DR3 position of the target in the fitted map, in grid pixels.
- `offset_arcsec`: the distance between the two.

How the scale and the orientation of the Webb images were found. The JPEG files carry AVM coordinates: a tangent projection with a reference point, a scale and a rotation, given for the full-size image. `fetch.py` takes every Gaia DR3 star with G < 19 in the field, finds it near its AVM place on the JPEG, measures its centroid, and fits an affine map from the sky offsets (arcsec) to the pixels. Stars that do not fit are dropped and the fit is repeated. The fit gives the scale and the angles. The AVM gives the check.

| Image | Gaia stars in the fit | rms (arcsec) | Arcsec per JPEG pixel, fit (AVM) | North, fit (AVM) | East, fit |
|---|---|---|---|---|---|
| weic2326a | 91 of 107 | 0.023 | 0.08205 (0.08205) | 2.17 (2.17) | 272.17 |
| weic2320b | 22 of 22 | 0.051 | 0.03257 (0.03262) | 140.18 (140.20) | 50.14 |

In both images east is 90 degrees anticlockwise from north, so neither image is mirrored. The page of weic2320b says "North is 140.2° right of vertical" and gives a field of view of 2.14 x 2.17 arcminutes. The fit gives 3943 x 0.03257 = 128.4 arcsec and 4000 x 0.03257 = 130.3 arcsec, the same. The Crab JPEG covers 4000 x 0.08205 = 328 arcsec by 3483 x 0.08205 = 286 arcsec.

How the targets were measured. Around the place that Gaia and the fit give, the background is the median of the pixels 10 to 15 JPEG pixels away. The peak is the brightest pixel within 4 pixels. The measured place is the centroid of the connected pixels at least 0.85 of the way from the background to the peak, weighted by how far they are above that level. The core of the pulsar is a flat top of 253 to 255, about 8 pixels across, so a single peak pixel would not do. The Gaia positions are for epoch 2016.0. The proper motions (12 mas per year for the pulsar, 3 for the central star) move the stars by less than 0.1 arcsec by 2022 to 2023, which is left out.

| Target | Gaia DR3 | Measured (grid x, y) | Gaia and fit (grid x, y) | Offset (arcsec) |
|---|---|---|---|---|
| Crab pulsar, in `crab-weic2326a.csv` | 3403818172572314624 | 131.18, 114.58 | 131.21, 114.59 | 0.039 |
| Crab pulsar, in the 32 x 32 colour grids | | 65.34, 57.04 | 65.36, 57.05 | 0.039 |
| M57 central star, in `ring-weic2320b.csv` | 2090486618786534784 | 127.24, 119.32 | 127.17, 119.22 | 0.062 |

In the JPEG pixels these are (2106.41, 1840.86) for the pulsar and (2043.29, 1916.55) for the central star. The AVM alone puts the Gaia positions 2.8 JPEG pixels (0.23 arcsec) from the fitted place for the pulsar, and 4.8 pixels (0.16 arcsec) for the central star.

The Betelgeuse rows. The collage eso2109a has four panels framed by thin grey lines. These are at columns 0 to 1, 464 to 465, 931 to 932, 1399 to 1400 and 1865, and at rows 64 to 65 and 807 to 808. Above and below the frame the image is black, with no labels. Each panel is the inside of its frame:

| Panel | Crop box (x0 y0 x1 y1) | ESO month | Observed (Montargès et al., Methods) | Light centroid (grid x, y) |
|---|---|---|---|---|
| 1 | 2 66 464 807 | January 2019 | 31 December 2018 | 75.55, 119.57 |
| 2 | 466 66 931 807 | December 2019 | 26 December 2019 | 80.56, 118.26 |
| 3 | 933 66 1399 807 | January 2020 | 27 January 2020 | 79.12, 118.90 |
| 4 | 1401 66 1865 807 | March 2020 | 18 and 20 March 2020 | 77.86, 119.16 |

The months are those of the caption on the ESO page: "The image on the far left, taken in January 2019, ..." and "the remaining images, from December 2019, January 2020 and March 2020". The dates are those of the paper (Methods, "VLT/SPHERE-ZIMPOL observations": "on December 31st 2018, December 26th 2019, January 27th 2020, March 18th and 20th 2020"). The light centroid is the centroid of the grey value minus the median of the panel, over the pixels above a tenth of the peak.

The angular scale of the panels is not stated, neither on the ESO page nor in the AVM of the file, which has no coordinates. The paper gives the plate scale of the ZIMPOL detector, "3.628 ± 0.036 mas per pixel" (Methods), but the collage has been resampled, so that number does not apply to it. The paper gives a uniform disk diameter of 42.61 ± 0.05 mas for January 2019 (Methods, "Angular diameter determination"). The orientation of the panels is not stated on the ESO page either. The paper's Fig. 2, of which the collage is a version, says "North is up and East is left", and `images.csv` gives north 0 and east 270 on that ground.

## `extract/gaia-targets.csv`

One row per target, from Gaia DR3 (VizieR I/355/gaiadr3). The columns are `object`, `image_id`, `source_id`, `ra_icrs` and `dec_icrs` (deg, epoch 2016.0), `plx_mas` and `e_plx_mas`, `pmra_mas_yr` and `pmde_mas_yr`, `gmag`, `bp_rp`, `ruwe`, then `inv_plx_pc` (1000 / parallax) and `inv_plx_range_pc` (1000 / (parallax ± error)), and `query`, the VizieR URL that gives the row.

- The Crab pulsar, Gaia DR3 3403818172572314624: parallax 0.5110 ± 0.0788 mas, G = 16.53, RUWE 1.032. <https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=I/355/gaiadr3&-out=Source,RA_ICRS,DE_ICRS,Plx,e_Plx,pmRA,pmDE,Gmag,BP-RP,RUWE&Source=3403818172572314624>
- The central star of M57, Gaia DR3 2090486618786534784: parallax 1.2696 ± 0.0438 mas, G = 15.65, BP - RP = -0.54, RUWE 1.070. <https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=I/355/gaiadr3&-out=Source,RA_ICRS,DE_ICRS,Plx,e_Plx,pmRA,pmDE,Gmag,BP-RP,RUWE&Source=2090486618786534784>

The same query on the CDS mirror is `https://vizier.cds.unistra.fr/viz-bin/asu-tsv?` followed by the same parameters.

A note on 1 / parallax. 1000 / 0.5110 = 1957 pc for the pulsar (1695 to 2314 pc for the parallax ± its error), and 1000 / 1.2696 = 788 pc for the central star (761 to 816 pc). The parallax zero point of Gaia DR3 (Lindegren et al. 2021) is not corrected here. For the pulsar the error is 15 percent of the parallax, so the range is lopsided and 1 / parallax is only a rough distance. For the central star the error is 3.4 percent.

## Distance, size and expansion

Each number below was read in the source named, at the place given. The numbers that could not be tied to a source are listed at the end.

### M57, the Ring Nebula

- Distance from Gaia DR3: 788 pc (761 to 816 pc), as above.
- Distance from the expansion: 720 pc, uncertain by about 30 percent. C. R. O'Dell, G. J. Ferland, W. J. Henney and M. Peimbert, "Studies of NGC 6720 with Calibrated HST/WFC3 Emission-line Filter Images. III. Tangential Motions Using AstroDrizzle Images", *AJ* 145, 170 (2013), doi:[10.1088/0004-6256/145/6/170](https://doi.org/10.1088/0004-6256/145/6/170), arXiv:[1304.5233](https://arxiv.org/abs/1304.5233), abstract and Section 3.3 ("The Distance to NGC 6720"). There D = 179 / E pc, with E the proper motion per arcsec from the star in mas per year per arcsec, and E = 0.25 gives 716 pc, rounded to 720 pc. Section 3.1 gives the E values, for example 0.22 ± 0.04 along the minor axis and 0.27 ± 0.05 along the major axis in [N II]. E = 0.25 is the mean of the major and minor axes in [N II]. The same section compares "the astrometric distance of 700 +450/-200 pc" of Harris et al. (2007). The abstract gives a dynamic age of about 4000 years.
- Size of the Main Ring: "the full major axis ... is only slightly larger than 88" (0.32 pc) in length and the full minor axis ... is 60" (0.22 pc)". C. R. O'Dell, G. J. Ferland, W. J. Henney and M. Peimbert, "Studies of NGC 6720 with Calibrated HST/WFC3 Emission-line Filter Images. I. Structure and Evolution", *AJ* 145, 92 (2013), doi:[10.1088/0004-6256/145/4/92](https://doi.org/10.1088/0004-6256/145/4/92), arXiv:[1301.6636](https://arxiv.org/abs/1301.6636), Section 3.3. The parsecs there are for 740 pc, the distance that paper uses (Section 1). Section 3.1 gives the model's semi-axes, 44" by 30".
- Expansion speed of the Main Ring: 19.0 ± 2 km/s, the mean of [N II] and [S II]; 9 ± 2 km/s in [O III]. The same paper, Section 3.3.

### The Crab Nebula

- Distance: "The unweighted mean of the values found from methods B through L is 1930 ± 110 pc (standard deviation)". V. Trimble, "The Distance to the Crab Nebula and NP 0532", *PASP* 85, 579-585 (1973), doi:[10.1086/129507](https://doi.org/10.1086/129507), p. 585, Section IV (scan: <https://articles.adsabs.harvard.edu/pdf/1973PASP...85..579T>). The Gaia DR3 parallax of the pulsar gives 1957 pc (1695 to 2314 pc), as above.
- Size: 290" x 420" in late 1969, from a deep plate of van den Bergh (1970), as given by Trimble (1973), p. 580, Section I.A. The Webb image covers 328" x 286" (see above).
- Expansion, from the spectra: the largest half dozen radial velocities average 1650 km/s. The proper motions of expansion are 0.175 and 0.253 arcsec per year along the minor and major axes. Trimble (1973), p. 580, Section I.A.
- Expansion, from radio images: the synchrotron nebula grew by 0.134 ± 0.005 percent per year from 1982 to 2012. M. F. Bietenholz and R. L. Nugent, "New expansion rate measurements of the Crab nebula in radio and optical", *MNRAS* 454, 2416-2422 (2015), doi:[10.1093/mnras/stv2112](https://doi.org/10.1093/mnras/stv2112), arXiv:[1509.04687](https://arxiv.org/abs/1509.04687), Section 3 ("Expansion of the synchrotron bubble"). The caption of their Fig. 1 gives the same mean as 0.134 ± 0.015 percent per year and says that "near the outside edge of the nebula, R_exp = 0.135 %/yr corresponds to 2310 km/s (θ = 3', D = 2 kpc)". The 2 kpc there is an assumed distance. The paper dates the start of the expansion to AD 1255 ± 27 from the radio and AD 1091 ± 34 from the optical filaments (abstract).

### What could not be tied to a source

- The distances on the esawebb.org pages, 6500 light years for the Crab and 2500 light years for M57, are given there without a source. They are not used.
- The review of J. J. Hester, "The Crab Nebula: An Astrophysical Chimera", *ARA&A* 46, 127-155 (2008), `refs/hester2008.yaml`, is not open and was not read. No number is taken from it.
- No angular scale for the Betelgeuse panels (see above).

Written by `fetch.py` for Physics 3.0, volume A1, chapter 9.

In the book: `refs/esawebb2023crab.yaml`, `refs/esawebb2023ring.yaml`, `refs/eso2021betelgeuse.yaml`, `refs/montarges2021.yaml`, `refs/vallenari2023.yaml`, `refs/odell2013a.yaml`, `refs/odell2013b.yaml`, `refs/trimble1973.yaml` and `refs/bietenholz2015.yaml`.
