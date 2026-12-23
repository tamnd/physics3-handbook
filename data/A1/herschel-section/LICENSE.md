# Licence of the data

The source is a scan of William Herschel, "On the Construction of the Heavens", Philosophical Transactions of the Royal Society of London 75, 213 to 266 (1785), on the Internet Archive: the item `paper-doi-10_1098_rstl_1785_0012`, <https://archive.org/details/paper-doi-10_1098_rstl_1785_0012>. The extract uses leaf 57, the image of Plate VIII.

The paper and its plate were printed in 1785, so they are out of copyright. The metadata of the item (<https://archive.org/metadata/paper-doi-10_1098_rstl_1785_0012>, read on 2026-12-23) gives the licence URL <https://creativecommons.org/publicdomain/mark/1.0/>, the Creative Commons Public Domain Mark 1.0. Its description says: "This paper is in the public domain in USA." `fetch.py` checks the licence URL.

So the scan and the extract are in the public domain. No credit is required. The book cites the paper as `refs/herschel1785.yaml`.

## Changes made

`fetch.py` makes these changes:

- The plate is cut to the box of Fig. 4, and the corner of Fig. 3 that falls inside the box is set to white.
- The grey values are turned into ink (255 minus grey) and averaged in blocks of 10 x 10 pixels.
- The outline of the section is found by smoothing and a cut, as `fetch.py` describes.
- The place of the large star that stands for the Sun is measured.
