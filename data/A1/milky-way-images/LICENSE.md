# Licence of the data

## The ESO images (opening-*.csv, sky-visible-eso0932a.csv, barnard68-*.csv)

The four images come from the public ESO website: potw2509a, eso0932a, eso0102a and eso9934a. The ESO copyright page (<https://www.eso.org/public/outreach/copyright/>, read on 2026-12-23) says that the images on that site, unless noted otherwise, "are licensed under a Creative Commons Attribution 4.0 International License, and may on a non-exclusive basis be reproduced without fee provided the credit is clear and visible." It also says: "The license allows to modify ESO material, provided that you indicate what those modifications are."

The licence is CC BY 4.0, <https://creativecommons.org/licenses/by/4.0/>. The credit lines must be printed as they stand. Each one is the credit in the file (AVM, photoshop:Credit), and `fetch.py` checks that it is on the image page:

- potw2509a, "From the stairs to the stars": "F. Millour/ESO".
- eso0932a, "The Milky Way panorama": "ESO/S. Brunier".
- eso0102a, "How to become a star" (Barnard 68, VLT FORS1): "ESO".
- eso9934a, "Looking through the Dark Cloud B68" (NTT SOFI): "ESO".

A note on eso0932a. Its page says: "For copyright reasons, we cannot provide here the full 800-million-pixel original image, which can be requested from Serge Brunier." The image used here is the one on the page, of 6000 x 3000 pixels ("The high resolution image provided here contains 18 million pixels"). It carries the same CC BY 4.0 terms as the other ESO images, and the page states no other terms for it. The original of 800 million pixels is not used.

## The COBE DIRBE map (sky-nir-dirbe-2p2um.csv)

The 2.2 micron map comes from the COBE DIRBE Zodi-Subtracted Mission Average maps on LAMBDA (NASA GSFC), <https://lambda.gsfc.nasa.gov/product/cobe/c_zsma.html>. The LAMBDA pages state no licence. The SkyView survey page (<https://skyview.gsfc.nasa.gov/current/cgi/survey.pl>, section COBEZSMA, read on 2026-12-23) gives "Provenance COBE Team" and "Copyright Public Domain". The NASA page on images and media (<https://www.nasa.gov/nasa-brand-center/images-and-media/>, read on 2026-12-23) says that NASA content "generally are not subject to copyright in the United States." It also says: "You may use this material for educational or informational purposes, including photo collections, textbooks, public exhibits, computer graphical simulations and Internet Web pages." So the map is taken as public domain. No credit is required, but the book credits it as "COBE/DIRBE (NASA)".

## The Bright Star Catalogue (sky-stars.csv, and the fit in images.csv)

The bright stars come from the Bright Star Catalogue, 5th revised edition (Hoffleit and Warren 1991), through VizieR (V/50). The CDS legal page (<https://cds.unistra.fr/legals/>) says: "All Users must comply with the User licence specific to each Dataset." and "Datasets containing only Public Information are distributed under an Open Licence or ODbL (see: https://www.data.gouv.fr/licences) or CC-BY." V/50 states no licence of its own. `sky-stars.csv` keeps only the HR number, V, l and b of each star, together with the places measured on eso0932a.

## Changes made

All of these changes must be stated after the credit line when a figure is made from these files. `fetch.py` makes them:

- The colour images are made grey (the luma of pillow, 0.299 R + 0.587 G + 0.114 B). For potw2509a, the red, green and blue channels are also kept, each one on its own.
- The pixels are averaged in square blocks: 24 x 24 for potw2509a, 20 x 20 for eso0932a, 21 x 21 for eso0102a, and 15 x 15 for eso9934a and for the cut of eso0102a. The pixels left over at the right and bottom edges are dropped.
- `barnard68-visible-cut-eso0102a.csv` is a cut of 3000 x 3000 pixels from eso0102a.
- The DIRBE map is averaged into the cells of the eso0932a grid and put on a log scale of 0 to 255.

A suitable line for the book is, for example: "Credit: ESO/S. Brunier. Made grey and averaged in blocks of 20 x 20 pixels." Use the matching line for each of the other images.

## The rest

The projection of eso0932a, the scales and the shifts in `images.csv` and `sky-axes.csv` were measured or worked out by `fetch.py`. They are facts and not under copyright. The repository does not keep the JPEG and FITS files: `fetch.py` downloads them into a cache, checks their SHA-256 and checks the extract against SHA256SUMS. `fetch.py` is under the code licence of this repository (LICENSE-CODE).
