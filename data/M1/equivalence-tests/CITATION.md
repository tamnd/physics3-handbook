# How to cite the data

The extract `tests.csv` collects eight tests of the equivalence principle, from Newton to MICROSCOPE. Cite each result by its paper:

- I. Newton, Philosophiae Naturalis Principia Mathematica (1687), Book III, Proposition VI. In the book: `refs/newton1687.yaml`.
- R. v. Eötvös, D. Pekár and E. Fekete, "Beiträge zum Gesetze der Proportionalität von Trägheit und Gravität", Annalen der Physik 373 (1922) 11-66, doi:10.1002/andp.19223730903. In the book: `refs/eotvos1922.yaml`.
- P. G. Roll, R. Krotkov and R. H. Dicke, "The equivalence of inertial and passive gravitational mass", Annals of Physics 26 (1964) 442-517, doi:10.1016/0003-4916(64)90259-3. In the book: `refs/roll1964.yaml`.
- V. B. Braginsky and V. I. Panov, "Verification of the equivalence of inertial and gravitational mass", Soviet Physics JETP 34 (1972) 463-466. In the book: `refs/braginsky1972.yaml`.
- S. Schlamminger, K.-Y. Choi, T. A. Wagner, J. H. Gundlach and E. G. Adelberger, "Test of the equivalence principle using a rotating torsion balance", Physical Review Letters 100 (2008) 041101, doi:10.1103/PhysRevLett.100.041101, arXiv:0712.0607. In the book: `refs/schlamminger2008.yaml`.
- J. G. Williams, S. G. Turyshev and D. H. Boggs, "Lunar laser ranging tests of the equivalence principle", Classical and Quantum Gravity 29 (2012) 184004, doi:10.1088/0264-9381/29/18/184004, arXiv:1203.2150. In the book: `refs/williams2012.yaml`.
- P. Touboul et al., "MICROSCOPE mission: first results of a space test of the equivalence principle", Physical Review Letters 119 (2017) 231101, doi:10.1103/PhysRevLett.119.231101, arXiv:1712.01176. In the book: `refs/touboul2017.yaml`.
- P. Touboul et al., "MICROSCOPE mission: final results of the test of the equivalence principle", Physical Review Letters 129 (2022) 121102, doi:10.1103/PhysRevLett.129.121102, arXiv:2209.15487. In the book: `refs/touboul2022.yaml`.

The four modern values are read from the arXiv abstracts by `fetch.py` (accessed 18 December 2026). The four older values are typed from the papers, as the docstring of `fetch.py` says. The bound for Eötvös and his colleagues is an order of magnitude, the level that the review of C. M. Will (Living Reviews in Relativity 17 (2014) 4, Figure 1; `refs/will2014.yaml`) shows for this test.

The column `eta` is the measured Eötvös parameter and `sigma` its standard uncertainty (1σ, statistical and systematic parts added in quadrature). The column `bound` is an upper bound on |η| for a test that gives only a bound.
