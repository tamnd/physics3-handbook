# Citation

T. Andrews, "The Bakerian Lecture: On the Continuity of the Gaseous and Liquid States of Matter", *Philosophical Transactions of the Royal Society of London* **159**, 575-590 (1869), doi:10.1098/rstl.1869.0021. Tables I to VI are on pages 581 to 586. The scan is at the Internet Archive, record `philtrans03983400`.

The book reference is `andrews1869` in `refs/andrews1869.yaml`.

- `extract/isotherms.csv` holds the six tables: carbon dioxide at 13.1, 21.5, 31.1, 32.5, 35.5 and 48.1 °C, 67 states in all.

The uncertainty. The paper gives none, and the extract has no uncertainty column. Andrews calls `air_ratio` the approximate pressure in atmospheres, since he takes the air in his gauge as an ideal gas. The temperature moves a little inside one table: by 0.4 °C in table IV and by at most 0.3 °C in the others. The printed digits set the precision of the ratios, three or four figures in each. Four of the 67 rows miss the relation between the last columns by up to 0.05 in `l`, more than rounding allows.

Transcribed by hand from the scan for Physics 3.0, volume T1, chapter 13, and checked by `fetch.py` against the last column of the tables, which follows from two others.
