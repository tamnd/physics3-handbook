# Licence of the data

The data set has two parts under two licences.

## Planck: `extract/planck-mollweide.csv`, `extract/planck-patch.csv`, `extract/planck-colours.csv`

These three files are made from the image "Planck CMB" of ESA, published on 21 March 2013, <https://www.esa.int/ESA_Multimedia/Images/2013/03/Planck_CMB>. The page of the image (read on 2026-12-23) says "Credits ESA and the Planck Collaboration" and "Licence CC BY-SA 3.0 IGO or ESA Standard Licence". The book takes the first: the Creative Commons Attribution-ShareAlike 3.0 IGO licence, <https://creativecommons.org/licenses/by-sa/3.0/igo/>.

The three files keep that licence, and not the licence of the book. You may share and adapt them, also for commercial use, if you credit "ESA and the Planck Collaboration", link the licence, say what you changed, and share your changes under the same licence. What the book changed: it turned each colour of the image into an index, 0 (coldest) to 59 (hottest), along a chain of 60 colours fitted to the image; it took the mean index over cells of 8 x 8 pixels (1.5 degrees on the equator) for the whole sky, and the nearest pixel for a patch of 20 x 20 degrees on a gnomonic projection; it wrote the index as g = round(index x 255 / 59). It also fitted a scale in microkelvin, about T = -185.6 + 1.629 g, to the WMAP map; that scale is the book's, not ESA's, and it is approximate (residual rms 24.6 microkelvin). `fetch.py` gives every step.

The figures of the book that draw these files, `figs/A1/a1-12-opening.py` and `figs/A1/a1-12-maps.py` and the SVG files that they draw (English and Vietnamese), are adaptations, and they are under CC BY-SA 3.0 IGO too. Each carries the credit "ESA and the Planck Collaboration".

## COBE and WMAP: `extract/cobe-mollweide.csv`, `extract/cobe-patch.csv`, `extract/wmap-mollweide.csv`, `extract/wmap-patch.csv`

These files are made from the COBE DMR 4-year sky maps and the WMAP 9-year ILC map of the Legacy Archive for Microwave Background Data Analysis (LAMBDA) of NASA, <https://lambda.gsfc.nasa.gov/product/cobe/dmr_4year_skymaps.html> and <https://lambda.gsfc.nasa.gov/product/wmap/dr5/ilc_map_info.html>. LAMBDA is part of the NASA Goddard Space Flight Center, an agency of the government of the United States. The LAMBDA pages state no licence. The acknowledgement page of LAMBDA (<https://lambda.gsfc.nasa.gov/contact/>, read on 2026-12-23) says: "There is no cost involved in the use of LAMBDA; however, if your research benefits from its use then we request that you include the following acknowledgement in your publications". CITATION.md gives that acknowledgement.

The NASA page on images and media (<https://www.nasa.gov/nasa-brand-center/images-and-media/>, read on 2026-12-23) says that NASA content "generally are not subject to copyright in the United States." It also says: "You may use this material for educational or informational purposes, including photo collections, textbooks, public exhibits, computer graphical simulations and Internet Web pages." The maps are measurements. The four files are under the licence of the book (LICENSE).

## The rest

`extract/images.csv` describes the six grids (sources, coding, resolution, credit, licence); it is under the licence of the book. `fetch.py` and `SHA256SUMS` are under the code licence of this repository (LICENSE-CODE). The raw files (the JPEG of ESA, the FITS files of LAMBDA) are not in the repository: `fetch.py` downloads them, checks their SHA-256 and writes the extract again.
