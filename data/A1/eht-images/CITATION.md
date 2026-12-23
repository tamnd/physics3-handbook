# How to cite the data

## The images

- M87*, the first image of a black hole, image eso1907a, released 10 April 2019 (press release eso1907). Observed in April 2017. Credit: EHT Collaboration. <https://www.eso.org/public/images/eso1907a/>, file <https://cdn.eso.org/images/publicationjpg/eso1907a.jpg> (4000 x 2330 pixels).
- Sagittarius A*, the black hole at the centre of the Milky Way, image eso2208-eht-mwa, released 12 May 2022 (press release eso2208-eht-mw). Observed in April 2017. Credit: EHT Collaboration. <https://www.eso.org/public/images/eso2208-eht-mwa/>, file <https://cdn.eso.org/images/publicationjpg/eso2208-eht-mwa.jpg> (4000 x 4000 pixels).

Both are under CC BY 4.0; see LICENSE.md for the quoted terms and the changes that must be named after the credit line. The pages were read on 2026-12-23.

The papers:

- Event Horizon Telescope Collaboration, "First M87 Event Horizon Telescope Results. I. The Shadow of the Supermassive Black Hole", *The Astrophysical Journal Letters* 875, L1 (2019), doi:[10.3847/2041-8213/ab0ec7](https://doi.org/10.3847/2041-8213/ab0ec7). The abstract gives the ring diameter 42 +- 3 microarcseconds.
- Event Horizon Telescope Collaboration, "First Sagittarius A* Event Horizon Telescope Results. I. The Shadow of the Supermassive Black Hole in the Center of the Milky Way", *The Astrophysical Journal Letters* 930, L12 (2022), doi:[10.3847/2041-8213/ac6674](https://doi.org/10.3847/2041-8213/ac6674). The abstract gives the ring diameter 51.8 +- 2.3 microarcseconds.

## The grids

Each grid file starts with a line `#` that gives the credit, the image, the block size, the field and the licence. Then come the columns:

- `row`: the row of the grid, from 0 at the top.
- `first_col`: the first column given, always 0 here.
- `hex`: two hexadecimal digits per pixel, the grey value 0 to 255, from left to right.

The grey value is the luma of the colour, averaged over a block of pixels and rounded. The ESO pictures are colour-mapped for show (orange for M87*). The grey value rises with the brightness but is not a calibrated intensity. North is up and east is to the left.

| File | Image | Block (pixels) | Grid (w x h) | Microarcseconds per grid pixel |
|---|---|---|---|---|
| `m87-eso1907a.csv` | eso1907a, grey | 11 x 11 | 114 x 114 | 0.8727 |
| `sgra-eso2208-eht-mwa.csv` | eso2208-eht-mwa, grey | 24 x 24 | 119 x 119 | 0.8381 |

Grid pixel (x, y), counted from 0 at the top left, has its centre at pixel x0 + b x + (b - 1) / 2, y0 + b y + (b - 1) / 2 of the source image, where b is the block size and x0, y0 the corner of the crop box.

## `extract/images.csv`

One row per grid file. The columns:

- `file`, `image_id`, `page`, `source_url`, `source_size` (w x h of the downloaded file).
- `crop_box`: x0 y0 x1 y1 of the part of the source image used, in pixels, x1 and y1 not included.
- `block`, `grid_w`, `grid_h`, `credit`, `licence`, `date`.
- `ring_diameter_uas`, `ring_diameter_err_uas`, `ring_from`: the published diameter of the ring and where it comes from.
- `ring_x`, `ring_y`, `ring_diameter_px`, `ring_fit`: the centre and the diameter of the ring fitted on the picture, in grid pixels, and how the fit went.
- `uas_per_px`: microarcseconds per grid pixel, the published diameter over the fitted one. `uas_per_px_avm`: the same from the AVM tags of the file. `scale_from`: how the scale was found.
- `north_deg`, `east_deg`, `rotation_avm`: north and east in degrees clockwise from the top of the grid, and the AVM rotation.

How the ring was measured. The JPEG is averaged in blocks of 8 x 8 pixels. Along 72 rays from the centre, 5 degrees apart, the brightest point is found, and a circle is fitted to these points by least squares; points far from the circle are dropped and the fit is repeated.

| Image | Rays kept | rms (JPEG pixels) | Ring diameter (JPEG pixels) | Microarcsec per JPEG pixel, ring (AVM) |
|---|---|---|---|---|
| eso1907a | 48 of 72 | 2.8 | 529.4 | 0.07934 (0.06992) |
| eso2208-eht-mwa | 72 of 72 | 43 | 1483.4 | 0.03492 (0.03500) |

For M87* the ring of the picture is thick and much brighter in the south, and 24 rays have their brightest point far from the fitted circle; they are dropped. For Sgr A* the ring has three bright knots, so the scatter of the peaks is larger, but no ray is dropped. The AVM scale of eso2208-eht-mwa agrees with the ring scale to 0.2 percent. The AVM scale of eso1907a is 12 percent smaller: with it the ring would be 37 microarcseconds across, against 42 +- 3 published. The ring scale is used, because the book quotes the published diameters. The scale is uncertain by about the error of the published diameter (7 percent for M87*, 4 percent for Sgr A*).

In the book: `refs/eht2019.yaml`, `refs/eht2022.yaml`, and the ESO image records `refs/eso2019m87.yaml` and `refs/eso2022sgra.yaml`.
