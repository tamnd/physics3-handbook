# Licence of the data

## The Webb image (smacs0723-*.csv)

The image comes from esawebb.org, the ESA site of the James Webb Space Telescope. The image page links to the page "Usage of ESA/Hubble/Webb Images and Videos" (<https://esawebb.org/copyright/>, read on 2026-12-23), which says:

> Unless explicitly stated otherwise, all the images and videos on ESAWebb.org are available for use without prior permission and without charge.

> ESA/Webb images, videos and web texts are released under the Creative Commons Attribution 4.0 International license and may on a non-exclusive basis be reproduced without fee provided they are clearly and visibly credited.

> If images or visuals are changed significantly from the original work (apart from resizing, cropping), we suggest that the changes are mentioned after the credit line.

The licence is CC BY 4.0, <https://creativecommons.org/licenses/by/4.0/>. The credit line must be printed as it stands, without changes: "NASA, ESA, CSA, and STScI". It is not an "ESA/Webb" credit. The image is still offered on esawebb.org with the same link to the usage page, and nothing on the page states other terms for it.

## Changes made

These changes must be stated after the credit line when a figure is made from these files. `fetch.py` makes the first two, and the figures of the book make the third:

- The colour image is made grey (the luma of pillow, 0.299 R + 0.587 G + 0.114 B).
- The pixels are averaged in square blocks (16 x 16 for the whole image, 2 x 2 for the zoom around the galaxy). The pixels left over at the right and the bottom are dropped.
- The figures draw the grey values as a negative, in a few steps of grey, with dark for bright.

A suitable line for the book is, for example: "Credit: NASA, ESA, CSA, and STScI (CC BY 4.0). Made grey, averaged in blocks of 16 x 16 pixels and shown as a negative."

## Gaia DR3 (used only as a check)

The Gaia DR3 stars of the field are used only to check the coordinates of the image; no Gaia data are kept in `extract/`. The Gaia license page (<https://www.cosmos.esa.int/web/gaia-users/license>) says: "Gaia data are distributed under the CC BY-NC 3.0 IGO license." ESA asks for this acknowledgement:

> This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement.

## The rest

The scale, the angles and the place of the galaxy in `images.csv` were measured by `fetch.py`, and the redshift and the place of the galaxy come from Carnall et al. (2023). They are facts and not under copyright. The repository does not keep the JPEG: `fetch.py` downloads it into a cache, checks its SHA-256 and checks the extract against SHA256SUMS. `fetch.py` is under the code licence of this repository (LICENSE-CODE).
