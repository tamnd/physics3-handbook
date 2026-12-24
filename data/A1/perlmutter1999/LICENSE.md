# Licence of the data

The numbers come from Tables 1 and 2 of Perlmutter and others, Astrophysical Journal 517, 565 (1999), as the LaTeX source of the paper on arXiv gives them (astro-ph/9812133). The journal holds the copyright of the article. The arXiv page of the paper (read on 2026-12-23) shows the licence "assumed-1991-2003", the non-exclusive licence to distribute that arXiv assumes for papers sent in before 2004; it grants no rights to others.

The extract does not copy the text, the figures or the layout of the tables. It keeps the measured values of the 60 supernovae (redshifts, magnitudes, extinctions, K-corrections and their errors) and the notes of column 11, which name the fits that leave a supernova out. These are measurements, and facts are not under copyright in the United States (Feist v. Rural, 1991) and in many other countries. The book relies on that.

Doubt, for the editors: in the European Union a database can carry a separate right of its maker. Sixty rows from one published table are a small part of the paper and are quoted with full citation, as scientific practice allows; if an editor prefers, the redshifts and the magnitudes m_B^eff with their errors (columns 2, 9 and 10) are all that the figure needs.

The CSV file of `extract/` is under the licence of the book (LICENSE). `fetch.py` and `SHA256SUMS` are under the code licence of this repository (LICENSE-CODE). The source archive is not in the repository: `fetch.py` downloads it from arXiv, checks its SHA-256 and writes the extract again.
