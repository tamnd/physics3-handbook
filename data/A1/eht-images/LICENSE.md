# Licence of the data

## The images (m87-eso1907a.csv, sgra-eso2208-eht-mwa.csv)

The two pictures come from ESO, which published them for the Event Horizon Telescope Collaboration: eso1907a (M87*, release of 10 April 2019) and eso2208-eht-mwa (Sagittarius A*, release of 12 May 2022). The ESO copyright page (<https://www.eso.org/public/outreach/copyright/>, read on 2026-12-23) says that the images on the public ESO website, unless noted otherwise, "are licensed under a Creative Commons Attribution 4.0 International License, and may on a non-exclusive basis be reproduced without fee provided the credit is clear and visible." It also says: "The license allows to modify ESO material, provided that you indicate what those modifications are." `fetch.py` checks that both sentences are on the page.

The licence is CC BY 4.0, <https://creativecommons.org/licenses/by/4.0/>. The credit line of both images, as it stands on the image pages and in the XMP of the files: "EHT Collaboration". `fetch.py` checks that "Credit: EHT Collaboration" is on each image page.

## Changes made

These changes must be stated after the credit line when a figure is made from these files. `fetch.py` makes them:

- The colour images are made grey (the luma of pillow, 0.299 R + 0.587 G + 0.114 B).
- A square of 100 microarcseconds around the centre of the ring is cut out of each image (pixels 1364 to 2617 across and 449 to 1702 down of eso1907a; 573 to 3428 across and 633 to 3488 down of eso2208-eht-mwa).
- The pixels are averaged in square blocks, 11 x 11 for eso1907a and 24 x 24 for eso2208-eht-mwa. The pixels left over at the right and bottom edges are dropped.

The figure of the book prints the grey values as a negative (dark where the picture is bright). A suitable line for the book: "Credit: EHT Collaboration (ESO images eso1907a and eso2208-eht-mwa), CC BY 4.0. Made grey, cut to 100 microarcseconds, averaged in blocks and shown as a negative."

## The rest

The ring diameters, centres and scales in `images.csv` were measured by `fetch.py` or taken from the abstracts of the two papers. They are facts and not under copyright. The repository does not keep the JPEG files: `fetch.py` downloads them into a cache, checks their SHA-256 and checks the extract against SHA256SUMS. `fetch.py` is under the code licence of this repository (LICENSE-CODE).
