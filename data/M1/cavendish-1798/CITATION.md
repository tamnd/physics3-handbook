# How to cite the data

Henry Cavendish, "Experiments to determine the density of the Earth", Philosophical Transactions of the Royal Society of London 88, 469-526 (1798). doi:10.1098/rstl.1798.0022. The values are also printed in Stephen M. Stigler, "Do robust estimators work with real data?", The Annals of Statistics 5 (6), 1055-1098 (1977), doi:10.1214/aos/1176343997.

The extract is the table of results of the paper: 29 values of the mean density of the Earth relative to water, in the order of the measurements. After the sixth, Cavendish changed the wire of the balance for a stiffer one. The values were typed from the table; `fetch.py` holds them and writes the extract.

The uncertainty. The paper gives no uncertainty for each value, and the extract has no uncertainty column. Of the 23 values made with the second wire, whose mean is 5.48, Cavendish writes that "the extreme results do not differ from the mean by more than 0.38, or 1/14 of the whole" (page 521), and that "it seems very unlikely that the density of the earth should differ from 5.48 by so much as 1/14 of the whole" (page 522). Both are quoted from C. Merkatas, B. Toman, A. Possolo and S. Schlamminger, "Shades of dark uncertainty and consensus value for the Newtonian constant of gravitation", arXiv:1905.09551 (2019). They read the 0.38 as an expanded uncertainty for about 95 percent coverage, since the standard deviation of the 23 values is 0.19. The values are printed to two decimals, so each has a rounding error of at most 0.005. Section 11.6 takes its uncertainty from the scatter of all 29 values: a standard deviation of 0.22, and 0.041 for the mean.

In the book: `refs/cavendish1798.yaml` and `refs/stigler1977.yaml`.
