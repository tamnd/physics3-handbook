---
title: "Data: the counts of 1913"
---

@eq:orb-rutherford fixes the shape of the count against the angle completely. At one energy and with one foil, only the overall scale is free: $N(\Theta) = A/\sin^4(\Theta/2)$. A test of the shape therefore needs one number fitted to the data, not two. This section fits that one number to the counts that Geiger and Marsden published in 1913, looks at what is left over, and asks what the fit says about the size of the nucleus.

## The counts

Geiger and Marsden put a source of alpha particles, a thin foil and a screen of zinc sulphide in a box that they pumped out (@fig:orb-opening a). The screen turned round the foil. An observer at the microscope counted the flashes, one by one, at angles from $5^\circ$ to $150^\circ$ [@geiger1913]. They took away the flashes seen with no foil and scaled every count to the same strength of the source, which decayed during a run.

Their Table II gives the counts per minute for a gold foil and a silver foil at eleven angles. The thicknesses are given in centimetres of air: the layer of air that slows the alphas as much as the foil. The gold foil was \qty{0.3}{cm} of air and the silver foil \qty{0.45}{cm}. The table is in the data set `geiger-marsden1913`, which Q1 also uses, in the file `data/Q1/geiger-marsden1913/extract/table2-angle.csv`.

| $\Theta$ | $150^\circ$ | $135^\circ$ | $120^\circ$ | $105^\circ$ | $75^\circ$ | $60^\circ$ | $45^\circ$ | $37.5^\circ$ | $30^\circ$ | $22.5^\circ$ | $15^\circ$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gold | 33.1 | 43.0 | 51.9 | 69.5 | 211 | 477 | 1435 | 3300 | 7800 | 27300 | 132000 |
| silver | 22.2 | 27.4 | 33.0 | 47.3 | 136 | 320 | 989 | 1760 | 5260 | 20300 | 105400 |

The counts fall by a factor of 4000 from $15^\circ$ to $150^\circ$. A straight-line fit of the logarithm of the count against the logarithm of $1/\sin(\Theta/2)$ tests the power 4 in @eq:orb-rutherford, and Q1 does that. Here the power is fixed at 4, and the question is whether one scale $A$ fits every angle.

## The fit and its residuals

The paper does not give the number of flashes behind each count, so the uncertainty of each count is not known. Take the same fractional uncertainty for every count. Then fit in the logarithm, where each point has the same weight:

$$ \ln N_i = \ln A - 4\ln\sin\frac{\Theta_i}{2} + r_i , \qquad \ln A = \frac1m\sum_{i=1}^m \ln\left(N_i\sin^4\frac{\Theta_i}{2}\right) . $$ {#eq:orb-fit}

Least squares with one free number gives the mean, and the residuals $r_i$ sum to zero (math3:P2, Chapter 10). Their scatter $s$ estimates the uncertainty of one point, and the scale has the standard error $s/\sqrt{m}$.

::: lab lab:orb-gm1913 (Fit the counts of 1913 with one number) {kind=data data=geiger-marsden1913}
*Goal.* Fit $N = A/\sin^4(\Theta/2)$ to the counts of Table II of Geiger and Marsden, with $A$ as the only free number. Find where the fit holds, and compare silver with gold.

*Data.* The file `data/Q1/geiger-marsden1913/extract/table2-angle.csv`, first series, as in the table above [@geiger1913].

*Analysis.*

1. Compute $1/\sin^4(\Theta/2)$ for each angle yourself. The paper prints rounded values, and some differ from the true ones: 1.38 for 1.373 at $135^\circ$, 7.25 for 7.281 at $75^\circ$.
2. Fit $\ln A$ by @eq:orb-fit to the seven gold points from $45^\circ$ to $150^\circ$. Find $A$, the scatter $s$ of the residuals with $m - 1 = 6$ in the bottom, and the standard error of $A$.
3. Compute the residuals of all eleven points, as percentages $100(e^{r_i} - 1)$ and in units of $s$.
4. Do the same for silver.
5. The ratio $A_\mathrm{Ag}/A_\mathrm{Au}$ is $(Z_\mathrm{Ag}/Z_\mathrm{Au})^2$ times the ratio of the numbers of atoms per unit area of the two foils. By a rule of the time, an atom slows alphas in proportion to $\sqrt{M}$, where $M$ is its atomic mass. So a foil of air thickness $t$ holds atoms in proportion to $t/\sqrt{M}$. Find $Z_\mathrm{Ag}/Z_\mathrm{Au}$ from the counts, with $M = 107.87$ and $196.97$.

*Results.* For gold, $A = 29.5 \pm 0.5$ counts per minute and $s = 0.043$: the seven points scatter by 4.3 percent about the curve, and the largest residuals are $-6.6$ and $+6.3$ percent (@fig:orb-gm-fit). Silver gives $A = 19.5 \pm 0.4$ with $s = 0.049$. A scatter of 4.3 percent is what about 540 flashes per point would give by chance, since $1/\sqrt{540} = 0.043$. Below $45^\circ$ the counts lie above the curve: by 20, 19, 34 and 30 percent for gold at $37.5^\circ$, $30^\circ$, $22.5^\circ$ and $15^\circ$, four to seven times $s$. The ratio of the scales is $A_\mathrm{Ag}/A_\mathrm{Au} = 0.661 \pm 0.016$, and

$$ \frac{Z_\mathrm{Ag}}{Z_\mathrm{Au}} = \left(0.661\times\frac{0.3}{0.45}\times\sqrt{\frac{107.87}{196.97}}\right)^{1/2} = 0.571 \pm 0.007 , $$

against $47/79 = 0.595$ by the atomic numbers.

*Doubts.* The rise at small angles is not chance. There the pencil of alphas is not narrow compared with the angle, and the authors corrected the counts by up to 20 percent for its width. A wide pencil mixes angles, and where the curve is steep that mixing raises the count. The rise is of the size of that correction, which is itself uncertain. The ratio of the charges rests on the rule for the slowing by an atom and on thicknesses given to one or two figures, so a gap of 4 percent from $47/79$ is no surprise. The fit says nothing about the power 4 by itself: a power of 4.04, the best one from $45^\circ$, fits these seven points about as well.

::: safety
This is a lab with published data, not a home lab. The sources were radium emanation and its products, a radioactive gas sealed in glass. Sources like theirs held tens of millicuries. They give off gamma rays as well as alphas, and a leak of the gas is breathed in. Their use needs a licence, shielding and a monitored laboratory. Never open a smoke detector to get its americium source.
:::
:::

::: figure fig:orb-gm-fit {fig=m3-05-gm-fit width=1}
The counts of Table II of Geiger and Marsden (1913), first series [@geiger1913]. (a) The counts per minute against the angle, on a logarithmic scale, for gold (dots) and silver (circles). The curves are $A/\sin^4(\Theta/2)$, with $A$ fitted to the seven points from $45^\circ$ to $150^\circ$ (shaded). (b) The residuals in percent. The band is the scatter $\pm s$ of the gold points; below $45^\circ$ most counts lie well above the curve.
:::

## The size of the nucleus

The formula of Rutherford treats the nucleus as a point. It holds as long as the alpha never reaches the nucleus, and the fit shows that it holds out to $150^\circ$, the largest angle of the table. The source gave alphas of several energies; the fastest, those of radium C, had \qty{7.7}{MeV}. By @eq:orb-rmin-coulomb with the $d = \qty{30.15}{fm}$ of @ex:orb-closest, an alpha turned through $150^\circ$ came to

$$ r_\mathrm{min} = \frac{\qty{30.15}{fm}}{2}\left(1 + \frac{1}{\sin 75^\circ}\right) = \qty{30.7}{fm} $$

from the centre of the gold nucleus, and felt the push of a point charge there. So the radius of the nucleus is less than about \qty{30}{fm}. The slowing in the foil lowers the energy a little and raises the bound a little. The atom of gold is about \qty{0.14}{nm} in radius, more than 4000 times more.

The bound is an upper one. The alphas of 1913 did not have the energy to reach the nucleus, so the counts cannot say how much smaller it is. Later experiments with faster particles, and with electrons, put the radius of gold near \qty{7}{fm}. The size first showed when alphas on light nuclei, which they can reach, stopped following @eq:orb-rutherford at large angles.

::: check chk:orb-gm1913
1. Why is it enough to fit one number to test the shape of the Rutherford formula?
2. The count at $150^\circ$ is 33.1 per minute. If an observer counted for 15 minutes, what is the fractional uncertainty from chance?
3. A silver foil of the same air thickness as the gold foil would give what ratio $A_\mathrm{Ag}/A_\mathrm{Au}$, with the true charges and the rule of step 5?
:::
