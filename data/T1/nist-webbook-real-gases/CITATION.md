# How to cite the data

E. W. Lemmon, I. H. Bell, M. L. Huber and M. O. McLinden, "Thermophysical Properties of Fluid Systems", in NIST Chemistry WebBook, NIST Standard Reference Database Number 69, edited by P. J. Linstrom and W. G. Mallard, National Institute of Standards and Technology, Gaithersburg, MD, https://webbook.nist.gov/chemistry/fluid/. Read on 23 December 2026.

The WebBook computes the values from the reference equation of state of each fluid; for carbon dioxide it is the equation of R. Span and W. Wagner, Journal of Physical and Chemical Reference Data 25, 1509-1596 (1996). The second virial coefficients of `extract/second-virial.csv` do not stand in the WebBook. `fetch.py` works them out from three densities at low pressure.

In the book: `refs/lemmon2026.yaml`. Used in T1, Chapter 13 (the compressibility factor, the virial coefficient, the critical constants, the coexistence curves and the cooling in a throttle).
