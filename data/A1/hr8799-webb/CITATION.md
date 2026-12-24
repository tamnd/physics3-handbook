# How to cite the data

HR 8799 System (NIRCam image), ESA/Webb image weic2504a, released 17 March 2025 (release weic2504). Credit: NASA, ESA, CSA, STScI, W. Balmer (JHU), L. Pueyo (STScI), M. Perrin (STScI). <https://esawebb.org/images/weic2504a/>, file <https://esawebb.org/media/archives/images/original/weic2504a.tif> (718 x 718 pixels, 266 994 bytes, SHA-256 5dbd9a616b13f15c101ffe8f2858f4a6ca0ac873dfacd985cb61bcc7335275f8). It is under CC BY 4.0 (<https://creativecommons.org/licenses/by/4.0/>); see LICENSE.md for the quoted terms and the changes that must be named after the credit line. The pages were read on 2026-12-24.

The page says that the colours stand for the light of NIRCam at 4.1 micrometres (blue), 4.3 (green) and 4.6 (red), that a coronagraph blocks the light of the star, and that a star symbol marks its place. The image carries the labels b, c, d and e of the four planets and the name of the star.

The science behind the image: W. O. Balmer et al., "JWST-TST High Contrast: Living on the Wedge, or, NIRCam Bar Coronagraphy Reveals CO2 in the HR 8799 and 51 Eri Exoplanets' Atmospheres", The Astronomical Journal 169, 209 (2025), doi:10.3847/1538-3881/adb1c6. The planets were found by C. Marois et al., Science 322, 1348 (2008) and Nature 468, 1080 (2010) (`refs/marois2008.yaml`, `refs/marois2010.yaml`).

## The file of extract/

`hr8799-weic2504a.csv`: the image made grey and averaged in blocks of 3 x 3 pixels, 239 x 239 grid pixels. The first line is a comment with the credit, the second the header row,first_col,hex, then one line for each row of the grid, from the top, with two hex digits (0 to 255) for each pixel. Grid pixel (I, J) has its centre at the pixel x = 3 J + 1, y = 3 I + 1 of the image, from the top left. The grey is a brightness made for show, not a calibrated intensity.

Used in A1, Chapter 13 (fig:exo-hr8799, `figs/A1/a1-13-hr8799.py`).
