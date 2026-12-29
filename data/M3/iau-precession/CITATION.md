# How to cite the data

G. Petit and B. Luzum (eds.), IERS Conventions (2010), IERS Technical Note No. 36, Verlag des Bundesamts für Kartographie und Geodäsie, Frankfurt am Main (2010), Chapter 5, Tables 5.2a and 5.2b: the X and Y coordinates of the CIP in the GCRS, from the IAU 2006 precession and the IAU 2000A_R06 nutation. The tables are files tab5.2a.txt and tab5.2b.txt of Chapter 5. The site of the IERS Conventions Centre, https://iers-conventions.obspm.fr (chapter 5), did not answer on 29 December 2026; we read the same files from the mirror of the BIPM, ftp://tai.bipm.org/iers/conv2010/chapter5/ (files dated 31 October 2013). Accessed 29 December 2026. `fetch.py` pins their SHA-256 sums.

The precession: N. Capitaine, P. T. Wallace and J. Chapront, Expressions for IAU 2000 precession quantities, Astronomy and Astrophysics 412 (2003) 567-586, doi 10.1051/0004-6361:20031539 (the P03 model, adopted as the IAU 2006 precession).

The fundamental arguments l, l', F, D, Om are those of the IERS Conventions 2003 (Chapter 5 of the 2010 Conventions gives the same), from J. L. Simon, P. Bretagnon, J. Chapront, M. Chapront-Touzé, G. Francou and J. Laskar, Astronomy and Astrophysics 282 (1994) 663-683. `fetch.py` holds them. The node of the Moon, Om, turns back once in 6798.38 days, 18.613 years.

## Files

- `extract/fit.json`: the polynomials of X and Y (µas, t in Julian centuries from J2000.0); the rate of X, 2004.191898" a century, and the precession in longitude it gives, that rate over sin(eps0) with eps0 = 84381.406": 5038.4815" a century, 50.3848" a year, one turn in 25 722 years (and, for comparison, the general precession p_A = 5028.796195" a century of P03, one turn in 25 772 years); the periods of the five arguments; the ten largest luni-solar terms of j = 0 of X and of Y, with their multipliers, coefficients and periods; the axes of the ellipse (the Om terms) and the half-year (2F-2D+2Om) and two-week (2F+2Om) terms.
- `extract/nutation_5day.csv`: `mjd` (TT), `year` = 2000 + (MJD - 51544.5)/365.25, `x_nut_arcsec`, `y_nut_arcsec`: the sum of the 650 (X) and 536 (Y) luni-solar terms of j = 0, every 5 days from 2000.0 to 2040.0. It leaves out the polynomial (the precession), the planetary terms (the largest is 0.0003", all of them together under 0.002") and the terms in t^j (j >= 1), which mix the precession with the nutation; the largest of these, 0.206" t cos Om in X and 0.153" t sin Om in Y, reach 0.04" and 0.03" by 2018.6 and 0.08" and 0.06" by 2040. So the series is the nutation of the Moon and Sun alone. The largest terms are X = -6.844318" sin Om and Y = 9.205236" cos Om.

## The uncertainty

The tables are a model, not a measurement, and give no errors. They are cut off at 0.1 µas. How far the true pole is from the model is shown by the celestial pole offsets dX, dY of the IERS, in data/M3/iers-eop (`celestial.json`): 0.2 to 0.3 mas rms since 1984. The 5-day series samples the terms of periods under 10 days too sparsely to follow them; they are below 0.02" in X and Y.

In the book: `refs/petit2010.yaml` and `refs/capitaine2003.yaml`.
