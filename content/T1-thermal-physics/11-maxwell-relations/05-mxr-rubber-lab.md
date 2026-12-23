---
title: "Lab: a rubber band warms"
---

A kitchen table can show that the pull of a band comes from its entropy, with two tests. A probe pressed into a band shows its warming when stretched, and its cooling when let go. A band under a weight shortens when heated, and its lengths give the stiffness at each temperature. @fig:mxr-lab-setup shows the kit.

::: figure fig:mxr-lab-setup {fig=t1-11-lab-setup width=1}
The kit of @lab:mxr-rubber-band, not to scale. (a) Part 1: the probe lies between two strips of rubber, held by two small bands. One end of the strips is clamped to the table, and a mark lies at three times their length. (b) Part 2: a loop of band hangs from a hook in a tube of card and holds a bottle of \qty{1.00}{kg}. A hair dryer blows into the bottom of the tube, and the second probe reads the air near the band.
:::

::: lab lab:mxr-rubber-band (The warmth and the pull of a rubber band) {kind=home kit=maker}
*Goal.* Measure the warming of a band of rubber that is stretched fast, and its cooling when it is let go. Then measure the length of a band under a fixed load at five temperatures. Test whether its stiffness grows in proportion to the absolute temperature.

*Kit.* Take the two DS18B20 probes and the Arduino of @lab:tem-jar-zero. You need a few wide rubber bands of natural rubber, about \qty{6}{mm} wide, a pair of scissors and some small rubber rings. Add a clamp, a ruler that reads to \qty{1}{mm}, a calliper, a hook, a sheet of card and tape. You also need a hair dryer and a plastic bottle that holds \qty{1.00}{kg} with its water.

*Steps.*

1. Load the sketch of @lab:tem-jar-zero, and let it print both temperatures every second with 12 bits. They then read in steps of \qty{0.0625}{K}.
2. Cut two bands open into strips. Lay the steel sleeve of the first probe between the strips at their middle, and hold the three together with two small rings. Clamp one end of the strips to the edge of the table, and mark three times their free length on the table.
3. Let the readings settle for five minutes. Then stretch the strips fast to the mark, in about a second, and hold them there for two minutes. Let them go back fast, and read for two more minutes. Repeat three times, with five minutes of rest between runs.
4. Measure the width and the thickness of a whole band with the calliper. Hang the band as a loop from the hook, so that two strands hold the bottle. Measure the natural length of a strand without the bottle, then hang the bottle and measure the length of a strand again.
5. Roll the card into a tube around the band, with the second probe inside, about \qty{1}{cm} from the band. Blow warm air into the bottom of the tube, and move the dryer to set the air near \qty{32}{°C}. Wait three minutes until the probe is steady, then read the probe and the length.
6. Repeat step 5 near 42, 52 and \qty{62}{°C}. At the last one, lift the bottle off while the dryer still blows, and measure the natural length of the warm strand.

::: safety
A rubber band can snap into the eye. Stretch it away from the face, and wear glasses. Keep the hot air below \qty{70}{°C}, since warm rubber softens and may break. Keep the hair dryer away from water and from the Arduino, and never cover its inlet. Hang the bottle low over a soft cloth, so that it lands safely if the band snaps.
:::
:::

## The analysis

*Simulated readings.* The readings of @tbl:mxr-lab-stretch and @tbl:mxr-lab-heat are simulated readings, not a measurement. They come from the model of @sec:mxr-rubber with $\mu = \qty{0.40}{MPa}$ at \qty{295}{K}. In part 1 the band warms by \qty{0.771}{K} at once and loses its warmth to the air with a time constant of \qty{40}{s}. The probe follows the band with a time constant of \qty{8}{s} and reads in steps of \qty{0.0625}{K}. In part 2 the rubber also expands by \qty{2.2e-4}{K^{-1}} along its length, and the ruler reads to \qty{1}{mm}.

| $t$ (s) | probe (°C) |
| --- | --- |
| 0 | 22.0000 |
| 4 | 22.3125 |
| 8 | 22.4375 |
| 12 | 22.5000 |
| 16 | 22.5000 |
| 20 | 22.5000 |
| 30 | 22.4375 |
| 60 | 22.1875 |
| 120 | 22.0625 |
| 124 | 21.7500 |
| 128 | 21.6250 |
| 136 | 21.5000 |
| 150 | 21.5625 |
| 180 | 21.8125 |
| 240 | 21.9375 |

: The probe between the strips of part 1. The strips are stretched to three times their length at $t = 0$ and let go at $t = \qty{120}{s}$. Simulated readings. {#tbl:mxr-lab-stretch}

*The warming.* The probe rose by \qty{0.50}{K} within \qty{12}{s}, and fell by \qty{0.56}{K} below its last value soon after the release. @fig:mxr-lab-readings draws the run. The rise and the fall have nearly the same size, as the model of @sec:mxr-rubber says. Friction would warm the band both times. A rise on the stretch and an equal fall on the release show that the change runs both ways, like a change at a fixed entropy.

The probe reads less than the band. It needs about \qty{8}{s} to follow the band, and in that time the band has started to cool. In the model the highest reading is 0.67 of the warming, so the band warmed by about $0.50/0.67 = \qty{0.75}{K}$. @eq:mxr-band-work gives $\qty{1.33e6}{J/m^3}/\qty{1.73e6}{J/(m^3 K)} = \qty{0.77}{K}$ for a stretch of three times.

| air (°C) | strand length (cm) |
| --- | --- |
| 22 | 18.0 |
| 32 | 17.6 |
| 42 | 17.3 |
| 52 | 17.0 |
| 62 | 16.7 |

: The length of a strand of the loop of part 2 under the bottle of \qty{1.00}{kg}. The band is \qty{5.8}{mm} wide and \qty{1.2}{mm} thick, and its natural length is \qty{9.0}{cm} at \qty{22}{°C} and \qty{9.1}{cm} at \qty{62}{°C}. Simulated readings. {#tbl:mxr-lab-heat}

*The stiffness.* The bottle rose by \qty{1.3}{cm} as the air warmed by \qty{40}{K}. Each strand holds half its weight, $f = 1.00 \times 9.807/2 = \qty{4.90}{N}$, on a cross-section of $A_0 = 5.8 \times 1.2 = \qty{7.0}{mm^2}$. By @eq:mxr-band-law,
$$ \mu = \frac{f}{A_0(\lambda - \lambda^{-2})} . $$
At \qty{22}{°C}, $\lambda = 18.0/9.0 = 2.00$ and $\lambda - \lambda^{-2} = 1.75$, so $\mu = 4.90/(7.0 \times 10^{-6} \times 1.75) = \qty{0.400}{MPa}$. At \qty{62}{°C}, $\lambda = 16.7/9.0 = 1.856$ and $\mu = \qty{0.448}{MPa}$.

The panel (b) of @fig:mxr-lab-readings plots $\mu$ against $T$ for all five readings. A straight line fits them, with a slope of \qty{1.17e-3}{MPa/K}. It meets zero near \qty{-49}{K}, not at \qty{0}{K}. The rubber expands as it warms, so its natural length is longer than the \qty{9.0}{cm} used. With the warm natural length of \qty{9.1}{cm}, the stretch at \qty{62}{°C} is $16.7/9.1 = 1.835$ and $\mu = \qty{0.455}{MPa}$. The ratio $0.455/0.400 = 1.14$ then matches $335.15/295.15 = 1.14$.

*The errors.* A reading of the length may be off by \qty{0.5}{mm}. At a stretch of 2, that moves $\mu$ by about \qty{0.4}{\%}, and the slope of the line by about \qty{5}{\%}. A band of a different make may have a different $\mu$, but its ratio should still follow $T$. A stiffness that came from the bonds between atoms, as in steel, would fall a little on warming.

::: figure fig:mxr-lab-readings {fig=t1-11-lab-readings width=1}
Simulated readings of @lab:mxr-rubber-band. (a) The probe between the strips against the time. The strips are stretched at \qty{0}{s} and let go at \qty{120}{s}. (b) The stiffness $\mu$ from the lengths of @tbl:mxr-lab-heat against the temperature, with the natural length of \qty{9.0}{cm} as dots and its line. The dashed line is $\mu \propto T$ through \qty{0.400}{MPa} at \qty{295.15}{K}.
:::

::: check chk:mxr-rubber-lab
1. Why does the probe read less than the warming of the band?
2. Use @tbl:mxr-lab-heat to find $\mu$ at \qty{42}{°C} with the cold natural length.
3. Why does the line of $\mu$ against $T$ miss \qty{0}{K} when the cold natural length is used?
4. The band cools on the release by as much as it warmed on the stretch. What would friction have done instead?
:::
