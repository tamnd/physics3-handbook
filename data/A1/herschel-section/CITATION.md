# Citation

William Herschel, "On the Construction of the Heavens", Philosophical Transactions of the Royal Society of London 75, 213 to 266 (1785), doi:10.1098/rstl.1785.0012. Fig. 4 of Plate VIII is the section of the Galaxy.

The scan is the Internet Archive item `paper-doi-10_1098_rstl_1785_0012`, <https://archive.org/details/paper-doi-10_1098_rstl_1785_0012>, with 58 page images at 600 pixels an inch. The plate is leaf 57: <https://archive.org/download/paper-doi-10_1098_rstl_1785_0012/page/n57.jpg>, 9617 x 5017 pixels, SHA-256 `0fc05016cd9fe3dba2d78ca1b7b0ee5bab46329a604fe4184d06498aa5037d2c`. The scan in the item `jstor-106755`, which `refs/herschel1785.yaml` links to, has the text pages but not the plate.

What Herschel says about the figure (pp. 253 to 254):

- The section passes through the poles of the system and is at right angles to the "branches" that he calls its length.
- "the ftars at the borders which are larger than the reft are thofe pointed out by the gages". The smaller stars between them only fill in the space.
- The Sun is "the large ftar near the middle, reprefenting our fituation in the nebula".
- The scale: "the diftance of Sirius is no more than the 80th part of an inch". The OCR of the item reads this as "the Both part of an inch".

## The files of extract/

- `section-ink.csv`: the ink of the box of Fig. 4 (x 2460 to 9179 and y 1300 to 3219 of the plate image), in means of 10 x 10 pixels, 672 x 192. The format is that of data/A1/jwst-images: a comment line, then `row,first_col,hex`, with two hex digits a pixel and 255 for full ink.
- `section-mask.csv`: the outline of the section, as runs of the cells inside it, with the columns `row`, `first_col` and `last_col` on the grid of `section-ink.csv`.
- `section.csv`: the columns `quantity`, `value` and `unit`. It holds the grid, the place of the Sun (on the scan and on the grid), the ends of the outline, and the length of the section and its thickness on the column of the Sun. These are given in scan pixels, in inches at 600 ppi, and in distances of Sirius at 1/80 inch.

Measured values:

- The Sun is at (6383, 2231) on the plate image, 0.585 of the length from the left end.
- The length is 6640 pixels, or 11.07 inches at 600 ppi, which is 885 distances of Sirius.
- The thickness on the column of the Sun is 1500 pixels, or 2.50 inches, which is 200 distances of Sirius.

The scan is said to be at 600 pixels an inch, but this has not been checked against the printed plate. So the sizes in distances of Sirius depend on that figure. The outline is a little wider than the field of dots, by up to the half-width of the smoothing square (3 cells, 30 pixels).

In the book: `refs/herschel1785.yaml`.
