---
title: Notes
---

## History

::: note {for=history}
The fit of a straight line to counts on log axes is old. Clauset, Shalizi and Newman trace it back to Pareto's work on the spread of wealth at the end of the 19th century [@clauset2009]. They also show that the method can give large systematic errors under common conditions. In 2009 they tested twenty-four data sets that people had claimed to follow power laws. For some of them the data agreed with a power law, and for others they ruled it out [@clauset2009].
:::

::: note {for=history}
Beno Gutenberg and Charles Richter worked at the seismological laboratory of the California Institute of Technology. Their book *Seismicity of the Earth* of 1949 replaced two papers of 1941 and 1945 [@gutenberg1949]. It mapped the belts of earthquakes of the world. It also fitted the yearly number in each tenth of magnitude by least squares, in the form $\log N = a + b\,(8 - M)$. Their $N$ counts each tenth of magnitude, not all larger earthquakes, and their $a$ is the logarithm of $N$ at magnitude 8. So their $a$ is not the $a$ of @eq:pwl-gr.
:::

::: note {for=history}
Lewis Fry Richardson measured the lengths of coasts and land frontiers on maps with dividers of several openings. The length grew as a power of the opening, as the opening got smaller. The data appeared in print in 1961. Benoit Mandelbrot read the exponent as a dimension in a short paper of 1967 [@mandelbrot1967].
:::

## Uses today

Engineers who design buildings and bridges in a region with earthquakes need the rate of strong shaking during the life of the structure. They fit the Gutenberg-Richter law to the catalogue of the region. With it they find the rate of earthquakes larger than any in the catalogue. Seismologists follow the $b$-value in space and in time, and they ask why it differs from one region to another. Outside seismology, scientists fit power laws to the sizes of cities, of floods and of firms. The traps of this chapter apply to all of them.

## Where it goes

Chapter 10 finds power laws in solutions that keep their shape as they grow. In Math 3.0, math3:A1 derives the fit by least squares, and math3:P2 treats the uncertainty of a fit.

## Other books

Clauset, Shalizi and Newman [@clauset2009] explain how to fit a power law to data and how to test it, with many examples. Gutenberg and Richter [@gutenberg1949] give the maps, the tables and the first fits of the law of this chapter. Mandelbrot's paper on the coast of Britain [@mandelbrot1967] is three pages long and needs only this chapter.
