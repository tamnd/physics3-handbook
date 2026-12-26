---
title: "Lab: how fast are neutrinos?"
---

@sec:san-size bounded the speed of the neutrinos of SN 1987A with two times, the time of the burst and the time of the first photographs. In this lab you take the events themselves from the published tables and put them on one time axis. You find two bounds. The first is on the part $(v - c)/c$ for the neutrinos. The second is on how much that part can change from a neutrino of low energy to one of high energy, the doubt at the end of @sec:san-size.

::: lab lab:san-neutrino-speed (How fast are neutrinos?) {kind=data data=sn1987a-neutrinos}
*Goal.* From the times and the energies of the neutrinos of SN 1987A, bound $(v - c)/c$ for neutrinos of about 10 MeV, and bound its change between the lowest and the highest energy of the burst.

*Data.* The data set `sn1987a-neutrinos` holds one row for each event: 16 events of Kamiokande II and 8 of IMB [@hirata1988; @bratton1988]. Each row gives the time after the first event of the same detector, the energy with its error, and a flag for the events that the two teams took as background. The tables were copied from @fiorillo2023 and checked against @loredo2002. The energy is that of the electron or positron that the neutrino made in the water, a little less than the energy of the neutrino.

*Steps.*

1. Read the file and leave out the 5 rows with the flag of background. Count the events of each detector, and find the time of the last event and the lowest and the highest energy.
2. Draw the energy of each event against its time for the two detectors on one graph, as in @fig:san-sn-events.
3. Set the clock. The first event of IMB came at 7:35:41.37 UT [@fiorillo2023]. The clock of Kamiokande II was uncertain by about one minute [@hirata1987], so use the time of IMB for the burst.
4. The earliest photographs that show the supernova were taken on 23.443 February UT [@kunkel1987]. Write this time in hours and minutes, and find the time $\Delta t$ from the first neutrino to the light.
5. The light took the time $T = \qty{5.10e12}{s}$ from the Large Magellanic Cloud, from its distance of 49.59 kpc [@pietrzynski2019]. Bound $\epsilon = (v - c)/c$ from $\Delta t$ and $T$, and write down what you assume.
6. Bound the difference of $\epsilon$ between the lowest and the highest energy from the time over which the events of one detector arrived.
7. Compare both bounds with the $2.48 \times 10^{-5}$ of OPERA in 2011.
:::

::: figure fig:san-sn-events {fig=f1-12-sn-events width=1}
The energy of each neutrino event of SN 1987A against its time after the first event of the same detector, with a bar of the error of the energy. Filled dots are the events of Kamiokande II, and open circles the events of IMB. The small grey circles are the five events of Kamiokande II that the team took as background. The other 19 events arrived within 12.4 s, with energies from 7.5 MeV to 39 MeV. Data of @hirata1988 and @bratton1988, as printed in @fiorillo2023.
:::

## The analysis

Without the background, Kamiokande II has 11 events in 12.44 s, with energies from 7.5 MeV to 35.4 MeV. IMB has 8 events in 5.58 s, from 19 MeV to 39 MeV. @fig:san-sn-events shows both. The events of IMB have higher energies, since IMB had a higher threshold of energy than Kamiokande II [@fiorillo2023].

*The bound from the light.* 23.443 days is 10.63 h after midnight, or 10:38 UT. The time from the first neutrino to the photographs is
$$ \Delta t = \text{10:37:55} - \text{7:35:41} = \qty{3.04}{h} = \qty{1.09e4}{s} . $$
The light may have arrived a little before it was photographed, so 3.04 h is the most by which the neutrinos could have been ahead. Assume that the neutrinos and the light left the star at about the same time, within a few hours. Then
$$ |\epsilon| \lesssim \frac{\Delta t}{T} = \frac{\qty{1.09e4}{s}}{\qty{5.10e12}{s}} = 2.1 \times 10^{-9} , $$ {#eq:san-lab-light}
the bound of @eq:san-sn-bound.

*The bound from the spread.* Suppose that $\epsilon$ depends on the energy. Two neutrinos that leave the star together then arrive apart by the difference of their $\epsilon$ times $T$. The 11 events of Kamiokande II, from 7.5 MeV to 35.4 MeV, all came within 12.44 s. Unless the star sent them out in an order that hides the delay exactly,
$$ |\epsilon(\qty{35.4}{MeV}) - \epsilon(\qty{7.5}{MeV})| \lesssim \frac{\qty{12.44}{s}}{\qty{5.10e12}{s}} = 2.4 \times 10^{-12} . $$ {#eq:san-lab-spread}
This bound is a thousand times smaller than the bound from the light, and it needs no time of the light at all. It tests something else, though: not whether neutrinos are faster than light, but whether neutrinos of different energies have different speeds.

*Against OPERA.* A neutrino of 10 MeV with the speed of OPERA would have arrived $2.48 \times 10^{-5} \times \qty{5.10e12}{s}$ early, which is 4.0 years. Suppose instead that $\epsilon$ grows in proportion to the energy, from $2.48 \times 10^{-5}$ at 17 GeV. Then a neutrino of 35.4 MeV has $\epsilon = 5.2 \times 10^{-8}$, and one of 7.5 MeV has $1.1 \times 10^{-8}$. The two would have arrived $(5.2 - 1.1) \times 10^{-8} \times \qty{5.10e12}{s} = \qty{2.1e5}{s}$ apart, about 58 hours. The burst lasted 12 s. So a speed in proportion to the energy fails both tests, the light and the spread.

## What the data cannot say

The bound of @eq:san-lab-light rests on the time at which the light left the star. The neutrinos leave the core at the collapse, and the light leaves the surface later, when the explosion reaches it. The bound uses only that the two times differ by a few hours, not a model of the star.

Both bounds hold for neutrinos of 7.5 MeV to 39 MeV, most of them antineutrinos of the electron. OPERA used muon neutrinos of about 17 GeV. Between the two lies a factor of 500 in energy that the burst does not test. The spread rules out a speed in proportion to the energy, and @exr:san-lab-square tests a speed in proportion to its square.

The data are few. 19 events cannot show a small trend of the time with the energy. @exr:san-lab-order asks whether the energetic events came first.

::: check chk:san-neutrino-lab
1. A detector sees the first neutrino of a supernova at 2:10 UT, and the first photograph that shows the star is taken at 5:40 UT. The light took 30 000 years. Bound $|v - c|/c$.
2. The events of one detector, from 10 MeV to 40 MeV, arrive within 5 s after 30 000 years. Bound the difference of $(v - c)/c$ between the two energies.
3. Why does the bound from the spread need no time of the light?
:::
