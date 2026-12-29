# How to cite the data

The IEEE 14-bus test case, from the Power Systems Test Case Archive of the University of Washington, https://labs.ece.uw.edu/pstca/ (file ieee14cdf.txt, entered in the IEEE Common Data Format by Rich Christie in August 1993). The archive describes it as "a portion of the American Electric Power System (in the Midwestern US) as of February, 1962".

The extract was made from the MATPOWER version of the case, data/case14.m of MATPOWER 8.0 (https://github.com/MATPOWER/matpower, tag 8.0), converted from ieee14cdf.txt in 2014. MATPOWER asks users to cite: R. D. Zimmerman, C. E. Murillo-Sánchez and R. J. Thomas, MATPOWER: Steady-State Operations, Planning, and Analysis Tools for Power Systems Research and Education, IEEE Transactions on Power Systems 26, 12 (2011), doi:10.1109/TPWRS.2010.2051168.

The numbers are copied as written in case14.m: powers in MW and Mvar on a base of 100 MVA, impedances in per-unit, voltage sizes in per-unit with three decimals and angles in degrees with two. The archive notes that the data "has not been run through a power flow to check the answers"; the stored AC solution balances the real power at every bus to within 0.4 MW, about the rounding of the printed voltages. The case has no line limits.

In the book: `refs/christie1993.yaml` and `refs/zimmerman2011.yaml`.
