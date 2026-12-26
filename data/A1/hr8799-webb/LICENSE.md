# Licence of the data

The image comes from esawebb.org, the ESA site of the James Webb Space Telescope. Its page links to the page "Usage of ESA/Hubble/Webb Images and Videos" (<https://esawebb.org/copyright/>), which says (as quoted for data/A1/jwst-images, read there on 2026-12-22):

> Unless explicitly stated otherwise, all the images and videos on ESAWebb.org are available for use without prior permission and without charge.

> ESA/Webb images, videos and web texts are released under the Creative Commons Attribution 4.0 International license and may on a non-exclusive basis be reproduced without fee provided they are clearly and visibly credited.

> If images or visuals are changed significantly from the original work (apart from resizing, cropping), we suggest that the changes are mentioned after the credit line.

The image page (read on 2026-12-24) adds: "Crediting this image with the full credit line, in a visible way is MANDATORY, if you want to use it without paying a fee." The licence is CC BY 4.0, <https://creativecommons.org/licenses/by/4.0/>. The credit line must be printed as it stands:

"NASA, ESA, CSA, STScI, W. Balmer (JHU), L. Pueyo (STScI), M. Perrin (STScI)".

The credit is not an "ESA/Webb" credit; the image is offered on esawebb.org with the note above and the link to the usage page, and nothing on the page states other terms for it.

## Changes made

`fetch.py` makes the colour image grey (the luma of pillow, 0.299 R + 0.587 G + 0.114 B) and averages the pixels in blocks of 3 x 3; the pixel left over at the right and the bottom edges is dropped. A figure made from the file must state these changes after the credit line, for example: "Credit: NASA, ESA, CSA, STScI, W. Balmer (JHU), L. Pueyo (STScI), M. Perrin (STScI); CC BY 4.0. Made grey and averaged in blocks of 3 x 3 pixels."

The figure `a1-13-hr8799` also paints out the labels that are part of the image (b, c, d, e and HR 8799, with their lines) and sets them again as text. Its caption states this as well: "Made grey and averaged in blocks of 3 x 3 pixels; labels replaced."

The extract is under CC BY 4.0 with that credit, not under the licence of the book. The repository does not keep the TIFF file: `fetch.py` downloads it into a cache, checks its SHA-256 and checks the extract against SHA256SUMS. `fetch.py` is under the code licence of this repository (LICENSE-CODE).
