# hrdiagram

The colour-magnitude diagram of the stars within 100 pc from Gaia DR3. For each star the program turns the apparent magnitude G and the parallax into the absolute magnitude, M_G = G + 5 log10(parallax in mas) - 10, with the first-order error (5/ln 10) sigma_parallax/parallax. It keeps the stars whose parallax is known to the fraction `-cut` (10 percent by default) and that have G and a colour BP-RP, and sorts them into three groups by the borders of `figs/A1/a1-08-opening.py`: a white dwarf if M_G > 10 + 2.5 (BP-RP), a giant if M_G < 2.5 and BP-RP > 0.8, and the main sequence otherwise. It is the simulation `hrdiagram` of A1, Chapter 8, for the lab of that chapter (sec:hrd-gaia-lab).

The data are `data/A1/gaia-dr3-100pc/extract/sample-100pc.csv`, the stars of the archive query of `data/A1/gaia-dr3-100pc` with random_index below 40 000 000 (2.21 percent of the stars within 100 pc), and the 515 members of the Hyades in `data/A1/gaia-dr3-hyades`. The Sun is the G2 V star of Pecaut and Mamajek (2013): BP-RP = 0.823 and M_G = 4.635.

The model is in the package `model/`, with its tests; `main.go` is the command.

## Run

```sh
cd sims
go run ./A1/hrdiagram -out A1/hrdiagram/out
```

Flags: `-sample` and `-hyades` (the two extracts, from the folder `sims`), `-cut` (the largest relative error of the parallax, above 0 and at most 1; default 0.1) and `-out` (the output folder). With no `-out`, the program prints the summary.

## Output

- `points.csv`: the stars kept by the cut, with BP-RP, M_G, the error of M_G, the relative error of the parallax and the group (MS, WD or G).
- `hyades.csv`: the same columns for the members of the Hyades.
- `cuts.csv`: for the cuts 0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.5 and 1, the number of stars kept, the three groups, the median and the largest error of M_G, and the median G.
- `summary.json`: all the numbers below.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the command above:

- The sample has 12665 sources: 1654 with no colour and 27 with no G. The cut of 10 percent keeps 7765 stars: 6523 on the main sequence, 1218 white dwarfs and 24 giants.
- The median error of M_G is 0.0084 mag, and the largest is 0.2171 mag, (5/ln 10) times 0.1.
- At the colour of the Sun (BP-RP within 0.05 of 0.823) the main sequence has 146 stars, with M_G from 3.99 to 4.94 (the 16th and 84th percentiles) and the median 4.63. The Sun, at 4.635, lies on it.
- The cuts keep 4382, 5381, 6019, 6515, 7765, 10479 and 11011 stars (the last for 0.5 and 1, every star with G and a colour). The white dwarfs grow from 169 at 1 percent to 392 at 5 percent, 1218 at 10 percent and 3209 at 20 percent, while the main sequence grows from 5192 to 7246. Most of the extra "white dwarfs" of the looser cuts are faint sources with poor parallaxes that fill the gap between the white dwarfs and the main sequence.
- The Hyades: 510 of the 515 members have G and a colour, all with the parallax known to better than 3 percent; 9 white dwarfs and 2 giants, and the largest error of M_G is 0.055 mag.

## Tests

- M_G at 10 pc is G, and at 100 pc G - 5, to 1e-12; M_G back to the parallax gives the parallax again. A synthetic Sun read from CSV lands on 4.635 on the main sequence, and its error at 1 percent is 0.0217147.
- The exact range of M_G for the parallax minus and plus one error has the half-width (5/ln 10) atanh(r), r the relative error, to 1e-12; the first order is low by less than r^2/(3(1 - r^2)), 0.3 percent at r = 0.1. The bright side of the range is longer than the faint side, and a parallax within one error of zero has no bright end.
- 200000 random parallaxes with an error of 1 percent spread M_G by the first-order error, within 1 percent.
- The cut and the groups of eight synthetic stars, with a white dwarf at M_G = 13.505149978.
- The extract has 12665 rows, 1654 with no colour, 27 with no G, 8270 with the parallax better than 10 percent, and 7765 kept by the cut.
- The main sequence at the colour of the Sun holds at least 100 stars, its band holds 4.635, its median is within 0.1 of it, and its median grows fainter from BP-RP 0.2 to 2.5.
- The number kept and the median error grow with the cut, and the largest error is at most (5/ln 10) times the cut.
- The Hyades: 515 members, 510 kept at 10 percent and also at 3 percent.
- The command writes the four files with the numbers above and refuses the cuts 0 and 2 and a missing file.
