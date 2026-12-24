---
title: Is the size right?
---

A result can have the right unit, pass every limit, and still be a hundred times too large, because of a slip in the arithmetic or a wrong number in the input. The **order-of-magnitude check** compares the result with an estimate made before the calculation, by the methods of Chapters 1 and 2. If the two agree within a factor of a few, go on. If they differ by a factor of ten or more, one of them is wrong, and you must find out which before you believe either.

## An estimate first

Make the estimate before the calculation, not after, so that the result cannot steer it. Round each input to one figure and multiply in your head.

::: example ex:san-car-energy (The energy of a car, checked by its size)
A student finds the kinetic energy of a car of 1500 kg at 100 km/h as $\frac{1}{2} \times 1500 \times 100^{2} = \qty{7.5e6}{J}$. Check the size.

*Estimate.* 100 km/h is about 30 m/s. Then $\frac{1}{2} \times 1500 \times 30^{2} \approx 1000 \times 900 \approx \qty{1e6}{J}$.

*Compare.* The result is about 8 times the estimate. One of the inputs was not in SI units: the student put in 100 km/h as if it were 100 m/s.

*Repair.* $v = 100/3.6 = \qty{27.8}{m/s}$, so $E = \frac{1}{2} \times \qty{1500}{kg} \times (\qty{27.8}{m/s})^{2} = \qty{5.80e5}{J}$, within a factor of 2 of the estimate.
:::

The unit check of @sec:san-units would also have found this error, if the units had been written. The size check finds it even when they were not. The two checks see different things, and each finds errors that the other misses.

When the result and the estimate differ, ask how surprised to be. An estimate of Chapter 1 has a factor of uncertainty, often 3 to 10. A result outside that factor is a surprise, and a result outside it by a factor of a thousand is a large one. A large surprise is far more often an error than a discovery. Look for the error first.

## Neutrinos faster than light

In September 2011 the OPERA experiment reported that neutrinos travel faster than light [@opera2011]. A beam of muon neutrinos left CERN, near Geneva, and passed through the rock of the Earth to the OPERA detector under the Gran Sasso mountain in Italy. The path ran in a straight line, under the surface, for $\qty{730534.61}{m}$ (@fig:san-opera). The neutrinos arrived $(60.7 \pm 6.9 \pm 7.4)$ ns earlier than light would have taken over the same distance [@opera2011]. The first uncertainty is from the count of events, and the second from the timing system.

::: figure fig:san-opera {fig=f1-12-opera width=1}
The path of the neutrinos of OPERA from CERN to the Gran Sasso laboratory, a straight line 730.5 km long through the Earth, from @opera2012. The curve is the surface of the Earth, drawn to scale along the path and stretched 10 times in height. At the middle the path lies 10.5 km below the surface.
:::

::: example ex:san-opera-size (How far above $c$?)
Find $(v - c)/c$ from 60.7 ns early over 730.5 km.

*The time of light.* $t_c = L/c = \qty{730534.61}{m}/\const{c} = \qty{2.4368}{ms}$.

*The ratio.* The neutrinos took $t_c - \delta t$. Their speed was $v = L/(t_c - \delta t)$, so
$$ \frac{v - c}{c} = \frac{\delta t}{t_c - \delta t} \approx \frac{\delta t}{t_c} = \frac{\qty{60.7e-9}{s}}{\qty{2.4368e-3}{s}} = 2.5 \times 10^{-5} . $$ {#eq:san-opera-ratio}

*Check.* $\delta t$ is 25 parts in a million of $t_c$, so the approximation changes the result by 25 parts in a million of itself. The paper gives $(2.48 \pm 0.28 \pm 0.30) \times 10^{-5}$ [@opera2011].
:::

The result was 6 times its uncertainty, and the paper called it an anomaly [@opera2011]. Was its size a surprise? Relativity, tested in many ways for a century, says that nothing with mass goes faster than light. That by itself made the claim a large surprise. But there was also a check of a different kind, from a star.

## A check from a supernova

On 23 February 1987 a star exploded in the Large Magellanic Cloud, a small galaxy near our own. Two detectors in mines, Kamiokande II in Japan and IMB in the United States, caught a burst of neutrinos from it. Kamiokande II saw 11 events within 13 s, at 7:35:35 UT [@hirata1987], and IMB saw 8 events within 6 s at the same time [@bionta1987]. The light of the explosion was seen later. The earliest photographs that show it in the first report of the supernova were taken at Siding Spring in Australia on 23.443 February UT [@kunkel1987], or 10:38 UT. That is about 3.0 h after the neutrinos. The Large Magellanic Cloud is $49.59$ kpc away [@pietrzynski2019], so the light took about 162 000 years to reach us. The neutrinos and the light had raced for 162 000 years and arrived within hours of each other.

::: example ex:san-sn1987a-bound (The bound from SN 1987A)
Bound $|v - c|/c$ for the neutrinos of SN 1987A. Then find how far ahead of the light the neutrinos would have arrived at the speed of OPERA.

*The bound.* Over the time $T$ of travel of the light, a speed different from $c$ by the part $\epsilon$ moves the arrival by about $\epsilon T$. The neutrinos and the light leave the star within a few hours of each other, so $|\epsilon| T$ is at most a few hours. With $T = 162\,000$ years $= \qty{1.42e9}{h}$,
$$ |\epsilon| \lesssim \frac{\qty{3}{h}}{\qty{1.42e9}{h}} = 2 \times 10^{-9} . $$ {#eq:san-sn-bound}
The OPERA paper gives the same bound, $|v - c|/c < 2 \times 10^{-9}$ [@opera2012].

*At the speed of OPERA.* $\epsilon T = 2.48 \times 10^{-5} \times 162\,000\ \text{years} = 4.0$ years. The neutrinos would have arrived four years before the light, in 1983.

*Check.* The two values of $\epsilon$ differ by a factor of $10^{4}$. @fig:san-bounds puts them on one axis.
:::

::: figure fig:san-bounds {fig=f1-12-bounds width=1 interactive=san-neutrino-lead}
The part $|v - c|/c$ by which the speed of neutrinos differs from $c$, on one log axis. The first claim of OPERA in 2011 is $2.48 \times 10^{-5}$ [@opera2011]. The corrected result of 2012 is $(2.7 \pm 4.6) \times 10^{-6}$, with the two uncertainties put together [@opera2012], and its bar reaches down to zero. The bound from SN 1987A is $2 \times 10^{-9}$, and the shaded region above it is ruled out.
:::

The check is strong, but it is not a proof. The neutrinos of the supernova had energies of about 10 MeV, and those of OPERA about 17 GeV, nearly 2000 times more [@opera2012]. A speed that grew with the energy could in principle pass the first test and fail the second. So the bound did not settle the question. It said how large the surprise was. A claim that needs an exception of a factor of $10^{4}$ to a bound needs strong evidence.

## The loose cable

The error was found in the hardware. From December 2011 to February 2012 the team checked their timing system again. The time signal of a GPS clock reached the master clock of the detector through an optical fibre 8.3 km long, and its delay was 73.2 ns larger than in 2006 and 2007. An optical cable had not been properly connected, so less light reached the receiver, and the signal came late [@opera2012]. A clock that is late makes the neutrinos seem early. A second fault, an oscillator that ran 0.124 parts in a million fast, pushed the other way. With both faults corrected, the neutrinos arrived $(6.5 \pm 7.4\ ^{+8.3}_{-8.0})$ ns early, which is zero within the uncertainty [@opera2012]. In the meantime ICARUS, a second detector in the same laboratory, timed 7 neutrinos from a new beam of short pulses from CERN. Their times agreed with the speed of light [@antonello2012].

The paper of 2011 did not claim a discovery. It gave the anomaly with both of its uncertainties and the checks of the timing that had been made, and other groups could test it. That is how to report a surprise.

- Give the result with all its uncertainties, and say which checks you made.
- Compare it with what is known, and say how large the difference is.
- Ask for an independent test, by another group with other apparatus.

::: check chk:san-size
1. A student finds that a person of 70 kg who climbs 3 m of stairs gains $\qty{2.1e5}{J}$ of potential energy. Estimate the energy in your head and find the error.
2. Light from the Sun takes 500 s to reach the Earth. If a particle were faster than light by the part $10^{-5}$, by how much would it arrive first?
3. Why is it right to look first for an error when a result is far from all that is known?
:::
