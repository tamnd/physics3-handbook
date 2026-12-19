# Citation

H. Kamerlingh Onnes, "Further experiments with liquid helium. D. On the change of electrical resistance of pure metals at very low temperatures, etc. V. The disappearance of the resistance of mercury", *Proceedings of the Section of Sciences, Koninklijke Akademie van Wetenschappen te Amsterdam* **14 I**, 113-115 (1911). Communication 122b from the Physical Laboratory at Leiden.

H. Kamerlingh Onnes, "Further experiments with liquid helium. G. On the electrical resistance of pure metals, etc. VI. On the sudden change in the rate at which the resistance of mercury disappears", *Proceedings of the Section of Sciences, Koninklijke Akademie van Wetenschappen te Amsterdam* **14 II**, 818-821 (1912). Communication 124c.

The book references are `kamerlinghonnes1911` and `kamerlinghonnes1912` in `refs/`. Both papers are in the Digital Library of the Royal Netherlands Academy of Arts and Sciences (KNAW).

- `extract/comm122b.csv` holds the values that the text of Communication 122b gives (page 114): the resistance of the mercury thread at 0 °C, liquid and solid, and at 4.3 K, just above 4.2 K, 3 K and 1.5 K. The kind `upper` marks an upper limit.
- `extract/comm124c.csv` holds the six points of the figure of Communication 124c (page 820), the resistance of a mercury thread against the temperature. They were read from a scan at 300 dots per inch. The reading errors are about 0.003 K and 0.001 Ω. The kind `below_1e-5` marks the three points that the figure puts below $10^{-5}$ Ω.

The two papers used two different threads of mercury, so the resistances of the two files do not compare directly. A footnote of Communication 124c gives about 60 Ω for its thread at 0 °C (solid, extrapolated).

Read and transcribed for Physics 3.0, volume E1, chapter 6, and checked by `fetch.py`.
