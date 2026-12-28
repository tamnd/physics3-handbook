---
title: Michelson and Morley
---

In the 19th century light was a wave, and a wave seemed to need something to wave in. Physicists called this medium the ether, and they took it to fill space and to be at rest. The Earth moves round the Sun at \qty{29.8}{km/s}, so it should move through the ether, and the ether should stream past the Earth. Light sent along this stream and back should then take a little longer than light sent across it. In 1887 Albert Michelson and Edward Morley looked for this delay with an interferometer [@michelson1887]. This section reads their experiment as a measurement of a length, and asks what their readings allow.

## The expected shift

Let the apparatus move through the ether at the speed $v$, and let one arm of length $L$ point along the motion. Light in this arm goes against the stream on the way out and with it on the way back. The other arm, of the same length, lies across the motion.

::: derivation der:ifr-mm-times (The times in the two arms)
In the frame of the apparatus the ether streams past at the speed $v$. Light in the arm along the motion moves at $c - v$ on the way out and at $c + v$ on the way back. So the round trip takes
$$ t_\parallel = \frac{L}{c - v} + \frac{L}{c + v} = \frac{2L}{c}\,\frac{1}{1 - \beta^2} , \qquad \beta = \frac{v}{c} . $$
Light in the other arm must aim a little upstream, so that the stream does not carry it off the mirror. Its speed along the arm is then $\sqrt{c^2 - v^2}$ both ways, and
$$ t_\perp = \frac{2L}{c}\,\frac{1}{\sqrt{1 - \beta^2}} . $$
Since $\beta$ is small, $1/(1 - \beta^2) \approx 1 + \beta^2$ and $1/\sqrt{1 - \beta^2} \approx 1 + \beta^2/2$. The path difference is therefore
$$ c\,(t_\parallel - t_\perp) \approx L\beta^2 . $$
:::

The path difference $L\beta^2$ is fixed while the apparatus stands still, so it only moves the fringes by a fixed amount. But turn the apparatus by $90^\circ$, and the two arms change places. The path difference becomes $-L\beta^2$, and the fringes shift by
$$ N = \frac{2L\beta^2}{\lambda} $$ {#eq:ifr-mm-shift}
fringes. At an angle $\varphi$ between the arm and the motion, the same steps give the path difference $L\beta^2\cos 2\varphi$. So as the apparatus turns, the fringes should swing to and fro twice in each turn, with the amplitude $L\beta^2/\lambda$ (@fig:ifr-mm-layout (b)).

::: figure fig:ifr-mm-layout {fig=e3-07-mm-layout width=1}
The apparatus of Michelson and Morley. (a) The plan of the stone, not to scale. Light from the lamp splits at the plate b. Mirrors at the corners of the stone send each beam to and fro across the stone before it returns. A compensator plate sits in one beam, and the telescope receives both beams. (b) The expected fringe shift against the angle $\varphi$ of the turn, for $L = \qty{11}{m}$, $v = \qty{29.8}{km/s}$ and $\lambda = \qty{550}{nm}$. It swings by 0.4 fringe, twice in each turn.
:::

::: example ex:ifr-mm-expected (The shift that Michelson and Morley expected)
Michelson and Morley folded each arm with mirrors to the length $L = \qty{11}{m}$, about $2 \times 10^7$ wavelengths of yellow light. They took $v$ to be the speed of the Earth in its orbit, so that $\beta = 10^{-4}$. Find the expected shift of the fringes for a turn of $90^\circ$, and the path difference that it means.

*Estimate.* Here $\beta^2 = 10^{-8}$, and $10^{-8}$ of $2 \times 10^7$ wavelengths is 0.2 of a wavelength. Turning the apparatus doubles this.

*Solution.* The wavelength is $\lambda = \qty{11}{m}/(2 \times 10^7) = \qty{550}{nm}$. @eq:ifr-mm-shift gives
$$ N = \frac{2 \times \qty{11}{m} \times 10^{-8}}{\qty{550e-9}{m}} = 0.40 . $$
The path difference in each position is $L\beta^2 = \qty{110}{nm}$, a fifth of a wavelength.

*Check.* With $v = \qty{29.8}{km/s}$, $\beta = 0.994 \times 10^{-4}$ and $N = 0.395$, the same to two figures. In his first apparatus of 1881 Michelson had arms of 2 million wavelengths, and the shift would have been only 0.04 fringe.
:::

## The interferometer on stone

A shift of 0.4 fringe is easy to see. But the apparatus had to turn without bending, and the smallest strain or tremor upsets the fringes. Michelson and Morley mounted the optics on a block of sandstone about \qty{1.5}{m} square and \qty{0.3}{m} thick [@michelson1887]. The stone sat on a ring of wood that floated on mercury in an iron trough. A gentle push now and then kept it turning slowly. Four mirrors at each corner folded the light to and fro, so that each arm was \qty{11}{m} long on a stone of \qty{1.5}{m} (@fig:ifr-mm-layout (a)). A wooden cover kept off draughts.

The stone turned once in six minutes. Sixteen marks stood round the trough. As each mark passed, an observer set the cross wire of a micrometer on a fringe and read the screw. Each set of readings covered six turns, and the tables give the mean of the six readings at each mark. The width of a fringe was about 50 divisions of the screw, so one division meant 0.02 of a wavelength.

## The 1887 readings

The tables of 1887 give six sets. Three are near noon, on 8, 9 and 11 July, and three near six in the evening, on 8, 9 and 12 July. @fig:ifr-mm-data plots the readings of each set as fringe shifts against the mark. Two things stand out. Within each set the readings creep steadily up or down, by up to 0.65 fringe in one turn. And no swing of 0.4 fringe, twice in each turn, appears in any set.

::: figure fig:ifr-mm-data {fig=e3-07-mm-data width=1}
The readings of Michelson and Morley (1887), converted to fringes, against the mark of the turn. (a) The six sets as printed, near noon and in the evening, each with its own slow creep. (b) The noon and evening means after removing the straight-line creep. The expected curve has the amplitude 0.20 fringe, and the fitted curves have the amplitudes 0.008 and 0.012 fringe. The error bars are the scatter about the fit, about 0.018 fringe.
:::

The creep is not the ether. It runs in one direction through a whole turn, while the ether would give a swing that repeats every half turn. It comes from slow changes of temperature in the stone and the air, which change the lengths of the arms. A change of 1 part in $10^8$ in the length of one arm already moves the fringes by 0.4. This is as much as the whole effect that they sought. So we fit each set with a straight line for the creep plus a swing $A\cos 2(\varphi - \varphi_0)$, and we read off the amplitude $A$.

| Set | Noon, 8 July | Noon, 9 July | Noon, 11 July | Evening, 8 July | Evening, 9 July | Evening, 12 July |
| --- | --- | --- | --- | --- | --- | --- |
| Creep in one turn (fringe) | $-0.65$ | $+0.34$ | $-0.36$ | $+0.20$ | $+0.37$ | $-0.25$ |
| Amplitude $A$ (fringe) | 0.011 | 0.010 | 0.017 | 0.009 | 0.009 | 0.031 |
| Error of $A$ (fringe) | 0.008 | 0.010 | 0.009 | 0.012 | 0.007 | 0.016 |

: The swing twice in each turn in the six sets of 1887, fitted with a straight line for the creep. The error of $A$ comes from the scatter of the readings about the fit. The expected amplitude is 0.20 fringe. {#tbl:ifr-mm-fits}

The means of the three noon sets and of the three evening sets give $A = 0.008 \pm 0.007$ and $A = 0.012 \pm 0.006$ fringe (@tbl:ifr-mm-fits). Noise of the same scatter with no swing at all gives an amplitude of about 0.007 by chance. So the readings show no swing, and they put its amplitude below about 0.02 fringe, a tenth of the 0.20 expected. As a length, 0.01 fringe is \qty{5.5}{nm} of path in arms of \qty{11}{m}, 5 parts in $10^{10}$.

## What the result means

The shift grows as $v^2$, so a tenth of the expected amplitude means a speed less than $\sqrt{0.1} \approx 0.3$ times the orbital speed, or about \qty{9}{km/s}. Michelson and Morley read their curves more strictly. They wrote that the shift was certainly less than a twentieth of 0.4 fringe and probably less than a fortieth. The speed of the Earth through the ether was then probably less than a sixth of its orbital speed and certainly less than a quarter [@michelson1887].

Could the Earth be at rest in the ether by chance on those days? Its velocity in orbit turns through a full circle each year, so in some season it must move through the ether at \qty{30}{km/s} or more. Michelson and Morley planned to repeat the readings at intervals of three months for this reason. Many later experiments, with lasers in place of lamps, found no swing either.

The ether had become hard to keep. George FitzGerald and Hendrik Lorentz proposed that an arm moving along its length shrinks by the factor $\sqrt{1 - \beta^2}$, which makes the two times equal. In 1905 Albert Einstein took a bolder step [@einstein1905d]. He dropped the ether and took the speed of light to be the same for every observer who moves steadily. The experiment then needs no explanation: the light takes the same time in both arms, however the apparatus turns. R1 builds special relativity on this principle and reads the experiment again.

::: check chk:ifr-mm
1. Find the shift of @eq:ifr-mm-shift for arms of \qty{1.2}{m}, $\beta = 10^{-4}$ and $\lambda = \qty{590}{nm}$.
2. Why do Michelson and Morley look for a swing that repeats twice in each turn, and not once?
3. A fit gives a swing with the amplitude 0.005 fringe, against the 0.20 expected for $v = \qty{30}{km/s}$. Find the largest speed through the ether that this allows.
:::
