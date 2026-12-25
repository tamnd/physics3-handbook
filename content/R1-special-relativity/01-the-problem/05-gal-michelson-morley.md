---
title: The answer of 1887
---

@sec:gal-ether-wind promised a shift of 0.40 fringe when the apparatus turns by $90^\circ$. In July 1887 Albert Michelson and Edward Morley looked for it in Cleveland [@michelson1887]. Their test is now called the **Michelson-Morley experiment**. This section reads their numbers. What did the fringes do, and what does that say about the speed of the Earth through the ether?

## What the apparatus had to show

E3, Chapter 7, describes the instrument, a Michelson interferometer on a block of stone. The stone floats on mercury, so that it can turn slowly and smoothly. Each arm was folded by mirrors to $L = \qty{11}{m}$. Light from a lamp ran along both arms, and the two beams met again in a telescope. An observer read the place of a fringe on a screw as the stone turned. Sixteen marks round the trough told the angle of the turn.

Let $\varphi$ be the angle between one arm and the ether wind. At $\varphi = 0$ that arm lies along the wind and the other across it. By @eq:gal-difference the light along the wind lags by the path $c(t_\parallel - t_\perp) = L\beta^2$. At $\varphi = 90^\circ$ the arms change places and the lag changes sign. Between these, an arm at the angle $\varphi$ to the wind takes the round trip $(2L/c)\,[1 + \tfrac12\beta^2(1 + \cos^2\varphi)]$, to the order $\beta^2$. At $\varphi = 0$ and $90^\circ$ this gives $t_\parallel$ and $t_\perp$ of @sec:gal-ether-wind. The other arm has $\sin^2\varphi$ in place of $\cos^2\varphi$. Since $\cos^2\varphi - \sin^2\varphi = \cos 2\varphi$, the lag between the arms is $L\beta^2\cos 2\varphi$. In units of the wavelength $\lambda$, the fringes should move by

$$
N(\varphi) = \frac{L\beta^2}{\lambda}\cos 2\varphi .
$$ {#eq:gal-swing}

The fringes should swing to and fro twice in each turn, with the amplitude $A = L\beta^2/\lambda$. For $L = \qty{11}{m}$, $\beta = 10^{-4}$ and $\lambda = \qty{550}{nm}$ the amplitude is 0.20 fringe. From one end of the swing to the other is 0.40 fringe, the shift of @ex:gal-ether-size. The swing twice in each turn is the mark of the ether. Heat, strain and a slow drift of the light do not repeat every half turn.

## The readings of 1887

Michelson and Morley turned the stone for six turns at a time and read the screw as each mark passed. Each set of readings is the mean of six turns at each mark. They made three sets near noon, on 8, 9 and 11 July, and three near six in the evening, on 8, 9 and 12 July. The six sets are kept in the book as a data set, with the table of page 340 of their paper.

Each set creeps steadily up or down through the turn, by up to 0.65 fringe. The creep comes from slow changes of temperature in the stone and the air. It runs one way through a whole turn, so it is no swing twice in each turn. E3, Chapter 7, takes the creep away with a straight line and fits a swing to what is left. For the mean of the noon sets the fitted amplitude is 0.008 fringe, and for the evening sets 0.012 fringe. The readings scatter about the fit by about 0.018 fringe.

@fig:gal-mm-swing puts the two means next to the swing that the orbit of the Earth predicts. The predicted curve rises to 0.20 fringe and falls to $-0.20$ twice in each turn. The readings stay within a few hundredths of zero, and they show no swing of that kind.

::: figure fig:gal-mm-swing {fig=r1-01-mm-swing width=1 interactive=gal-swing}
The readings of Michelson and Morley of July 1887 against the mark of the turn, with the straight creep of each set taken away [@michelson1887]. The dots are the mean of the three noon sets and the circles the mean of the three evening sets, in fringes. The dashed curve is the swing of @eq:gal-swing for a speed of \qty{29.8}{km/s} through the ether, with the amplitude 0.20 fringe. The solid curve is the swing for \qty{9.4}{km/s}, with the amplitude 0.02 fringe. In the moving figure, set the speed through the ether and compare its swing with the readings.
:::

## How fast through the ether?

The readings put an upper bound on the swing. A swing of 0.02 fringe would stand out of the scatter in the means of three sets, and none is there. So the amplitude is below about 0.02 fringe, a tenth of the 0.20 expected. The amplitude grows as the square of the speed, and that turns the bound on the swing into a bound on the speed.

::: example ex:gal-mm-bound (The speed through the ether that the readings allow)
*Problem.* The swing of 1887 is below 0.02 fringe. At \qty{29.8}{km/s} through the ether it would be 0.20 fringe. Find the largest speed through the ether that the readings allow.

*Solution.* By @eq:gal-swing the amplitude is proportional to $\beta^2$, and so to $v^2$. A tenth of the amplitude means a speed smaller by $\sqrt{0.1}$:

$$
v < \qty{29.8}{km/s} \times \sqrt{\frac{0.02}{0.20}} = \qty{9.4}{km/s} .
$$

*Check.* At \qty{9.4}{km/s}, $\beta = 3.1 \times 10^{-5}$ and $\beta^2 = 9.8 \times 10^{-10}$. Then $L\beta^2/\lambda = \qty{11}{m} \times 9.8 \times 10^{-10}/\qty{550e-9}{m} = 0.020$ fringe, as required.
:::

@fig:gal-mm-bound draws the same reasoning. Michelson and Morley read their curves more strictly. They wrote that the speed of the Earth through the ether was probably less than a sixth of its speed in orbit. It was certainly less than a quarter [@michelson1887]. Either way, the ether wind of @sec:gal-ether-wind was not there.

::: figure fig:gal-mm-bound {fig=r1-01-mm-bound width=0.8}
The amplitude of the swing of @eq:gal-swing against the speed through the ether, for arms of \qty{11}{m} and light of \qty{550}{nm}. The curve rises as the square of the speed, to 0.20 fringe at the orbital speed of the Earth, \qty{29.8}{km/s}. The readings of 1887 put the amplitude below 0.02 fringe, the shaded band. So the speed through the ether is below \qty{9.4}{km/s}.
:::

## The seasons and the later tests

Could the Earth have been at rest in the ether in July 1887 by chance? Its velocity in orbit turns through a full circle each year. Half a year later it points the other way, and it differs by $2 \times \qty{29.8}{km/s} = \qty{59.6}{km/s}$. So in some season the Earth must move through the ether at \qty{29.8}{km/s} or more, whatever the ether does. Michelson and Morley meant to repeat the readings every three months for this reason. Others later turned their apparatus in other seasons and places, and found no swing either.

The tests grew far finer. Modern versions use lasers locked to optical cavities, blocks of glass with mirrors at the ends. They turn on a table and compare the frequencies of two cavities at right angles. In 1887 the bound on the difference of the two round trips was about one part in $10^9$. In 2009 a turning pair of cavities found no difference at the level of one part in $10^{17}$ [@herrmann2009]. In 2015 the bound reached one part in $10^{18}$ [@nagel2015]. The speed of light comes out the same along and across, at any time of year, to eighteen digits.

::: check chk:gal-michelson-morley
1. Why does the ether give a swing twice in each turn, and not once?
2. A creep of 0.65 fringe in one turn is larger than the swing they sought. Why does it not hide the swing?
3. Arms of \qty{1.2}{m}, as in Michelson's apparatus of 1881, and light of \qty{550}{nm}. Find the amplitude of the swing for $\beta = 10^{-4}$.
4. A later apparatus puts the swing below 0.005 fringe, against 0.20 expected. Find the largest speed through the ether that it allows.
:::
