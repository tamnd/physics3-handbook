# Licence of the data

## The Webb images (crab-*.csv, ring-*.csv)

The two images come from esawebb.org, the ESA site of the James Webb Space Telescope. Each image page links to the page "Usage of ESA/Hubble/Webb Images and Videos" (<https://esawebb.org/copyright/>, read on 2026-12-22), which says:

> Unless explicitly stated otherwise, all the images and videos on ESAWebb.org are available for use without prior permission and without charge.

> ESA/Webb images, videos and web texts are released under the Creative Commons Attribution 4.0 International license and may on a non-exclusive basis be reproduced without fee provided they are clearly and visibly credited.

> If images or visuals are changed significantly from the original work (apart from resizing, cropping), we suggest that the changes are mentioned after the credit line.

The licence is CC BY 4.0, <https://creativecommons.org/licenses/by/4.0/>. The credit lines must be printed as they stand, without changes:

- weic2326a, the Crab Nebula: "NASA, ESA, CSA, STScI, T. Temim (Princeton University)".
- weic2320b, the Ring Nebula: "ESA/Webb, NASA, CSA, M. Barlow, N. Cox, R. Wesson".

The credit of the Crab image is not an "ESA/Webb" credit. The image is still offered on esawebb.org, with the same note on the page ("Crediting this image with the full credit line, in a visible way is MANDATORY, if you want to use it without paying a fee") and the same link to the usage page. Nothing on the page states other terms for it.
## The Betelgeuse panels (betelgeuse-*.csv)

The image eso2109a comes from ESO. The ESO copyright page (<https://www.eso.org/public/outreach/copyright/>, read on 2026-12-22) says that the images on the public ESO website, unless noted otherwise, "are licensed under a Creative Commons Attribution 4.0 International License, and may on a non-exclusive basis be reproduced without fee provided the credit is clear and visible." It also says: "The license allows to modify ESO material, provided that you indicate what those modifications are." The credit line, as it stands: "ESO/M. Montargès et al.".

## Changes made

All of these changes must be stated after the credit line when a figure is made from these files. `fetch.py` makes them:

- The colour images are made grey (the luma of pillow, 0.299 R + 0.587 G + 0.114 B). For the Crab, the red, green and blue channels are also kept, each one on its own.
- The pixels are averaged in square blocks (16 x 16 or 32 x 32 for the Webb images, 3 x 3 for the Betelgeuse panels). The pixels left over at the right and bottom edges are dropped.
- The ESO collage is cut into its four panels, without the grey frame lines.

A suitable line for the book is, for example: "Credit: NASA, ESA, CSA, STScI, T. Temim (Princeton University). Made grey and averaged in blocks of 16 x 16 pixels." Use the matching line for each of the other images.

## Gaia DR3 (gaia-targets.csv, and the measurements in images.csv)

The positions and parallaxes of the two target stars come from Gaia DR3 through VizieR (I/355/gaiadr3). The Gaia stars of each field are used to measure the scale and the orientation of the Webb images. The Gaia license page (<https://www.cosmos.esa.int/web/gaia-users/license>, read on 2026-12-22) says: "Gaia data are distributed under the CC BY-NC 3.0 IGO license. For details and guidelines concerning commercial use of the Gaia data, please see the Terms and Conditions for the use of data in the ESA space science archives." So `gaia-targets.csv` is under CC BY-NC 3.0 IGO, not under the licence of the book. ESA asks for this acknowledgement:

> This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement.

## The rest

The scales, angles and positions in `images.csv` were measured by `fetch.py`. They are facts and not under copyright. The repository does not keep the JPEG and TIFF files: `fetch.py` downloads them into a cache, checks their SHA-256 and checks the extract against SHA256SUMS. `fetch.py` is under the code licence of this repository (LICENSE-CODE).
