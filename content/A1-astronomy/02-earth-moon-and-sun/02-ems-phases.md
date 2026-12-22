---
title: The phases of the Moon
---

Why does the Moon change its shape through the month? It gives no light of its own. Half of it is always lit by the Sun, and half is dark. What changes is how much of the lit half faces the Earth. We turn that sentence into a formula. Then we find the two lengths of the month, and the source of the faint light on the dark part of a crescent.

## The lit half and the seen half

To see why, look down on the Earth and the Moon from far above the north pole, as @fig:ems-phases-orbit does. The Sun is far to the right. Its rays arrive parallel and light the right half of the Moon at every point of the orbit. But an observer on the Earth sees the half of the Moon that faces the Earth. At new Moon the Moon is between the Earth and the Sun, and the seen half is the dark half. At full Moon the Earth is between, and the seen half is the lit half. In between, the observer sees part of each: a crescent, a half Moon at the quarters, and a gibbous Moon, more than half lit. How much of the lit half faces the Earth is the **phase of the Moon**.

::: figure fig:ems-phases-orbit {fig=a1-02-phases-orbit width=1 interactive=ems-phases}
The phases of the Moon. The Earth and eight places of the Moon on its orbit, seen from above the north pole, with the light of the Sun from the right. Each Moon on the orbit has its right half lit. Outside the orbit, the Moon at each place as it looks from the Earth, from Vietnam, for the eight phases: new, waxing crescent, first quarter, waxing gibbous, full, waning gibbous, last quarter and waning crescent. The Moon moves anticlockwise. Not to scale.
:::

Where in the sky do you find each phase? The Moon moves east among the stars, anticlockwise in @fig:ems-phases-orbit. So after the new Moon it shows first in the west after sunset, as a thin crescent lit on the side toward the Sun. At first quarter it is $\qty{90}{°}$ east of the Sun, half lit, and near the meridian at sunset. At full Moon it is opposite the Sun: it rises at sunset and sets at sunrise. From the north of the Earth the waxing Moon is lit on the right. But in Vietnam the evening crescent is lit on the lower right, and it often lies tipped on its back. Near the equator the path of the Sun and the Moon often stands steep after sunset. Then the Sun is below the Moon, and the lit side faces down.

## The phase angle and the lit fraction

How much of the disc is lit depends on one angle. The angle at the Moon between the directions to the Sun and to the Earth is the *phase angle* $\psi$. It is $\qty{0}{°}$ at full Moon and $\qty{180}{°}$ at new Moon. From the Earth we measure another angle, the *elongation* $E$, between the Sun and the Moon. The Sun is about 390 times as far as the Moon, so the two lines to the Sun are nearly parallel, and $\psi \approx \qty{180}{°} - E$, @fig:ems-phase-angle.

::: figure fig:ems-phase-angle {fig=a1-02-phase-angle width=0.9}
(a) The phase angle $\psi$ at the Moon, between the directions to the Sun and to the Earth, and the elongation $E$ at the Earth, between the Sun and the Moon. The angle at the Sun is less than $\qty{0.16}{°}$, so $\psi \approx \qty{180}{°} - E$. Not to scale. (b) The Moon seen from the Earth at the phase angle $\psi = \qty{60}{°}$. The edge of the lit part, the terminator, is half an ellipse with the half-width $R\cos\psi$, and the lit fraction of the disc is $(1 + \cos\psi)/2 = 0.75$.
:::

::: derivation der:ems-lit-fraction (The lit fraction of the disc)
Look at the Moon from the Earth, so that its disc is a circle of radius $R$. The terminator is a great circle of the Moon, at right angles to the direction of the Sun. Seen from the Earth, at the angle $\psi$ from that direction, the great circle is a circle tilted by $\psi$. Its projection on the disc is an ellipse with the half-axes $R$ and $R|\cos\psi|$. On one side of the disc the lit part runs to the edge, a half circle of area $\pi R^2/2$. On the other side the terminator runs as half the ellipse, of area $\pi R \cdot R\cos\psi/2$. For $\psi < \qty{90}{°}$ the half ellipse adds to the lit part; for $\psi > \qty{90}{°}$ $\cos\psi$ is negative and it takes away. In both cases the lit area is $\pi R^2(1 + \cos\psi)/2$, and the lit fraction of the disc is
$$ k = \frac{1 + \cos\psi}{2} . $$ {#eq:ems-lit-fraction}
At full Moon, $\psi = 0$, $k = 1$. At new Moon, $\psi = \qty{180}{°}$, $k = 0$. At $\psi = \qty{90}{°}$, $k = 1/2$: the terminator is a straight line and the Moon is a half Moon.
:::

@eq:ems-lit-fraction uses only the geometry of a sphere lit from one side. Does the real Moon follow it? @fig:ems-lit-fraction tests it on two years of the Moon from JPL Horizons [@horizons2026] (data set `horizons-moon`). Horizons gives the phase angle and the lit fraction every 6 hours of 2026 and 2027. The lit fraction from the phase angle by @eq:ems-lit-fraction agrees with the one that Horizons prints to 0.003 percent. But the lit fraction does not tell how bright the Moon is. A half Moon gives far less than half the light of the full Moon, because the rough surface sends most light back toward the Sun.

::: figure fig:ems-lit-fraction {fig=a1-02-lit-fraction width=0.9}
The lit fraction of the Moon against the phase angle, every 6 hours of 2026 and 2027, from JPL Horizons (dots, 2921 points), and @eq:ems-lit-fraction (line). The points lie on the line: the largest difference is 0.003 percent of the disc.
:::

::: example ex:ems-crescent (The lit fraction of a crescent)
Four days after a new Moon, the Moon is about $\qty{45}{°}$ east of the Sun. What fraction of its disc is lit?

The phase angle is about $\qty{180}{°} - \qty{45}{°} = \qty{135}{°}$, and by @eq:ems-lit-fraction
$$ k = \frac{1 + \cos\qty{135}{°}}{2} = \frac{1 - 0.707}{2} = 0.146 . $$
A seventh of the disc is lit, and the crescent is thin. With the exact phase angle of Horizons for the elongation $\qty{45}{°}$, $\qty{134.9}{°}$, the lit fraction is 0.147.
:::

## The sidereal and the synodic month

How long is a month? The answer depends on what the Moon comes back to. It moves among the stars by $\qty{13.18}{°}$ a day on average. It comes back to the same star after one **sidereal month**, $T_\mathrm{sid} = \qty{27.321661}{d}$. But the phases follow the angle between the Moon and the Sun, and the Sun also moves east among the stars, about $\qty{0.99}{°}$ a day. So from one new Moon to the next the Moon must go more than one turn. The time between two new Moons is the **synodic month**, $T_\mathrm{syn}$. The argument is the one of @der:sky-two-days, with the Moon in place of the turning Earth:

$$ \frac{1}{T_\mathrm{syn}} = \frac{1}{T_\mathrm{sid}} - \frac{1}{T_\mathrm{yr}} , $$ {#eq:ems-synodic}

where $T_\mathrm{yr} = \qty{365.256363}{d}$ is the sidereal year, the turn of the Earth about the Sun against the stars. Then
$$ T_\mathrm{syn} = \frac{T_\mathrm{sid}T_\mathrm{yr}}{T_\mathrm{yr} - T_\mathrm{sid}} = \frac{\qty{27.321661}{d} \times \qty{365.256363}{d}}{\qty{337.934702}{d}} = \qty{29.5306}{d} , $$
29 days, 12 hours and 44 minutes, the month of the phases and of the lunar calendar of Vietnam. The Moon moves $\qty{12.19}{°}$ a day against the Sun, $\qty{360}{°}$ in a synodic month, @fig:ems-months.

::: figure fig:ems-months {fig=a1-02-months width=0.9}
(a) Why the synodic month is longer than the sidereal month. The Earth and the Moon at a new Moon, and again one sidereal month later, when the Moon has made one turn against the stars. The Earth has moved $\qty{27}{°}$ along its orbit, and the Moon needs about two more days to come back between the Earth and the Sun. Not to scale. (b) The 24 intervals between the 25 new Moons of 2026 and 2027, from Horizons. They run from 29.28 to 29.81 days around the mean over many centuries, 29.53 days (dashed), because the orbits of the Moon and the Earth are ellipses.
:::

But the real months vary. The 24 intervals between the 25 new Moons of 2026 and 2027, from Horizons, run from 29.28 days to 29.81 days. They vary because the Moon moves faster near its perigee, the nearest point of its orbit, and slower near its apogee. Kepler's second law requires this (M1, @sec:keplers-laws). The value 29.530589 days is a mean over many centuries [@meeus1998].

## Moonrise, an hour later each night

Why does the Moon rise later each night? The Earth turns from west to east once a day against the Sun, and the Moon moves east against the Sun by $\qty{12.19}{°}$ a day. So the Earth must turn a little more each day to bring the Moon back to the eastern horizon. The time from one moonrise to the next is one turn against the Moon,
$$ \frac{1}{\qty{1}{d}} - \frac{1}{T_\mathrm{syn}} = \frac{1}{\qty{1.03505}{d}} , $$
which is 24 h 50.5 min. On average the Moon rises 50.5 minutes later each day, @fig:ems-moonrise. The real delay changes through the month: in Hanoi in January 2027 it runs from 32 minutes to 71 minutes. This is because the Moon moves north and south of the equator, and its path meets the horizon at changing angles. Its speed also changes along its ellipse.

::: figure fig:ems-moonrise {fig=a1-02-moonrise width=0.9}
The time of moonrise in Hanoi for each day of January 2027, with the Moon of `skychart`, against the line of the mean delay of 50.5 min a day (dashed). The delay from one day to the next runs from 32 min on 13 January, five days after the new Moon, to 71 min on 22 January, the day of the full Moon. On 29 January there is no moonrise: the rise of 28 January comes at 23:34 and the next at 00:29 on 30 January.
:::

## Earthshine

A thin crescent often shows the rest of its disc, dim and grey, the "old Moon in the new Moon's arms". The explanation is old: the dark part of the Moon is lit by the light of the Sun sent back from the Earth. This light is *earthshine*. Seen from the Moon, the Earth shows phases too, the opposite of the phases of the Moon. When we see a thin crescent Moon, the Moon sees a nearly full Earth, @fig:ems-earthshine.

::: figure fig:ems-earthshine {fig=a1-02-earthshine width=0.9}
(a) Earthshine. At a thin crescent, about two days after new Moon, sunlight sent back from a nearly full Earth lights the dark part of the Moon. Not to scale. (b) The Earth seen from the Moon and the Moon seen from the Earth, to the same scale. The Earth is $\qty{1.90}{°}$ wide, 3.7 times the width of the Moon, and covers 13 times the area of sky.
:::

Why is earthshine bright enough to see? The Earth seen from the Moon is 3.7 times as wide as the Moon seen from the Earth. So it covers 13 times as much of the sky. It also sends back a larger part of the light that falls on it, mostly from its clouds. Earthshine is brightest near new Moon, when the Earth seen from the Moon is nearly full.

::: simulation sim:ems-skychart (The Moon for a date, a time and a place) {sim=skychart}
The program `sims/A1/skychart` of Chapter 1 also gives the phase of the Moon. For a date, a time and a place it prints the elongation of the Moon, its phase angle, and its lit fraction by @eq:ems-lit-fraction. It also prints the time of the local noon and the declination and the altitude of the Sun at noon. With `-out` it writes `days.csv`, with the noon and the phase of the Moon at 20:00 for each day of 2027. Its tests check the phase against JPL Horizons [@horizons2026] (data set `horizons-moon`) every 6 hours over two years. Its elongation agrees to $\qty{0.33}{°}$ and its lit fraction to 0.002. The lab of @sec:ems-shadow-lab uses its noon and its declination.
:::

::: check chk:ems-phases
1. At first quarter, where is the Moon at sunset, and when does it set?
2. Find the lit fraction of the disc at the phase angle $\qty{150}{°}$. Is the Moon a crescent or gibbous?
3. Mars takes 687 days to go around the Sun. How long is a synodic month of the moon Phobos, whose sidereal month is 0.319 days? Use @eq:ems-synodic with the year of Mars.
:::
