---
title: Tides and the longer day
---

Why does the sea rise and fall twice a day? The Moon and the Sun do more than cast shadows. Their pull differs from one side of the Earth to the other, and the difference raises the tides. M1 derives the tidal acceleration and the two bulges of the sea. This section recalls those results and follows the tides through the phases and the distances of 2027. Then it goes back hundreds of millions of years, to a time when the day was shorter.

## The tides of the Moon and the Sun

Why does the small Moon raise larger tides than the Sun? The tidal acceleration of a body of mass $M$ at the distance $d$ is a difference. It is the pull at a point of the Earth less the pull at the centre (M1, @eq:tidal-force). On the line to the body, at the surface, it is $2GMR/d^3$ (M1, @eq:tidal-acceleration). It falls as the cube of the distance. The Sun pulls the Earth 180 times harder than the Moon, but it is about 390 times farther away, the ratio of @sec:ems-moon-and-sun-distance. So its tidal acceleration is only $1/2.18$ of that of the Moon (M1, @ex:moon-sun-tides).

Each body raises two bulges of the sea, one toward it and one on the far side (M1, @sec:two-bulges). Take an ocean that follows the tidal force at each instant. Its range from high water to low water is $\qty{0.538}{m}$ for the Moon and $\qty{0.247}{m}$ for the Sun (M1, @eq:equilibrium-tide). At new Moon and full Moon the bulges of the two bodies line up, and the ranges add to $\qty{0.785}{m}$, a spring tide. At the quarters they are at right angles, and the range is the difference, $\qty{0.291}{m}$, a neap tide (M1, @fig:spring-neap). So the phases of @sec:ems-phases are also the rhythm of the tides: two springs and two neaps in each synodic month.

## The tides through 2027

How much does the tide change through the year? The numbers of M1 use the mean distances. The real distances change, and the tide changes with their cube. Over 2026 and 2027 the Moon ranges from $\qty{356660}{km}$ to $\qty{406600}{km}$, so its tidal acceleration ranges by the factor
$$ \left(\frac{\qty{406600}{km}}{\qty{356660}{km}}\right)^3 = 1.48 . $$
The distance of the Sun changes by 3.4 percent through the year, and its tide by 11 percent.

How do the two tides add? The two bulges of each body have a period of half a lunar day and half a solar day. The tide is the sum of two waves with the phase difference $2E$, twice the elongation of the Moon. For the ranges $h_M$ and $h_\odot$ of the two bodies,
$$ h = \sqrt{h_M^2 + h_\odot^2 + 2h_Mh_\odot\cos 2E} , $$ {#eq:ems-tide-sum}
which is $h_M + h_\odot$ at new and full Moon, $E = 0$ or $\qty{180}{°}$, and $h_M - h_\odot$ at the quarters. @fig:ems-tide-range applies @eq:ems-tide-sum with the distances and the elongations of 2027 from JPL Horizons, each range scaled as $1/d^3$ from M1.

::: figure fig:ems-tide-range {fig=a1-02-tide-range width=1}
The range of the equilibrium tide over 2027, from @eq:ems-tide-sum with the distances and the elongation of the Moon every 6 hours from JPL Horizons. The ranges of the Moon and the Sun are those of M1, $\qty{0.538}{m}$ and $\qty{0.247}{m}$ at the mean distances, scaled as $1/d^3$. The marks at the top are the new and full Moons, those at the bottom the perigees. The largest range, $\qty{0.93}{m}$ on 22 January, comes at a full Moon about 14 hours after a perigee; the smallest, $\qty{0.21}{m}$ on 6 November, at a quarter near an apogee. The model has the Moon and the Sun over the equator and leaves out the declinations.
:::

The largest spring tides come when a new or full Moon falls near a perigee. In 2027 the full Moon of 22 January comes about 14 hours after a perigee, when the Moon passes $\qty{357300}{km}$ from the Earth. It also comes three weeks after the perihelion of the Earth. The range of the equilibrium tide is then $\qty{0.93}{m}$, 18 percent more than the mean spring tide of M1. The smallest neap, on 6 November, has $\qty{0.21}{m}$. Real ports have ranges several times larger, and the oceans answer the two periods in their own way (M1, @fig:tide-gauge-record). But the rhythm of @fig:ems-tide-range, two springs a month with the larger ones near perigee, is the rhythm of the tide tables.

## The Moon moves away

Why is the day growing longer? The Earth turns faster than the Moon goes round it. So the friction of the sea carries the bulges ahead of the line to the Moon (M1, @fig:tidal-braking). The pull of the Moon on the near bulge slows the spin of the Earth. The pull of the bulge on the Moon speeds the Moon along its orbit, and the Moon moves out. Lunar laser ranging (@sec:ems-moon-and-sun-distance) measures the rate: $\qty{38.30}{mm}$ a year [@williams2016]. The day becomes longer by about $\qty{2.3}{ms}$ a century from the tides. With the other causes added, it grows by $\qty{1.8}{ms}$ a century on average since 720 BCE, from the old records of eclipses (M1, @sec:length-of-the-day; [@stephenson2016]). The eclipses of @sec:ems-eclipses have a second use here: the place where an ancient eclipse was seen tells how far the Earth had turned.

## The day in the past

A few milliseconds a century add up over hundreds of millions of years. Can we measure the day of the distant past? Two kinds of rock record it.

Corals lay down a thin layer of lime each day, and the layers grow thicker and thinner with the seasons. In 1963 John Wells counted the daily lines in the yearly bands of fossil corals from New York and Ontario. The corals date from the Middle Devonian, about 390 million years ago. The Devonian corals showed between 385 and 410, "usually about 400" [@wells1963].

The length of the year in hours depends on the orbit of the Earth, which the tides do not change. So if a year of $\qty{8766}{h}$ held 400 days, each day lasted
$$ T_\mathrm{day} = \frac{\qty{8766}{h}}{400} = \qty{21.9}{h} . $$
With 385 and 410 days the day comes out between $\qty{21.4}{h}$ and $\qty{22.8}{h}$.

The second record comes from tidal rhythmites, layers of silt and sand laid down by the tides near an old coast. At Elatina in South Australia, rocks about 620 million years old show the springs and neaps of each month and the cycle of the year. The geologist George E. Williams has studied them for decades and worked out what they mean for the orbit of the Moon [@williams2000]. They give $13.1 \pm 0.1$ synodic months and $400 \pm 7$ days in a year, a day of $21.9 \pm \qty{0.4}{h}$, and the Moon at $0.965 \pm 0.005$ of its present distance. Today a year holds $365.2422/29.5306 = 12.37$ synodic months. @fig:ems-lod-history puts the two records beside the tidal rate of today.

::: figure fig:ems-lod-history {fig=a1-02-lod-history width=0.9}
The length of the day over the last 650 million years. The point with a bar at about 390 million years ago is the Devonian corals of Wells, 385 to 410 days a year [@wells1963]. The other point, also with a bar, is the record of the tidal rhythmites of Elatina, $21.9 \pm \qty{0.4}{h}$ at 620 million years ago [@williams2000]. The solid line goes back from today at the tidal rate of $\qty{2.3}{ms}$ a century, kept constant. The dashed line is the mean rate from Elatina to today, $\qty{1.22}{ms}$ a century.
:::

::: example ex:ems-day-rate (The mean rate of the longer day)
The day was $\qty{21.9}{h}$ long 620 million years ago. Find the mean rate at which it grew since then, in milliseconds per century, and compare it with the tidal rate of today, $\qty{2.3}{ms}$ a century.

The day grew by $\qty{24}{h} - \qty{21.9}{h} = \qty{2.1}{h} = \qty{7560}{s}$ in $6.2 \times 10^6$ centuries, so the mean rate is
$$ \frac{\qty{7560}{s}}{6.2 \times 10^6} = \qty{1.22e-3}{s} = \qty{1.22}{ms} . $$
That is $\qty{1.22}{ms}$ a century. At the rate of today, $\qty{2.3}{ms}$ a century, the day would have grown by $\qty{14260}{s} = \qty{3.96}{h}$, and 620 million years ago it would have been $\qty{20.0}{h}$ long. The rocks say $21.9 \pm \qty{0.4}{h}$. So on average the day grew about half as fast as it does now.
:::

The Moon tells the same story. Suppose it was at 0.965 of its distance 620 million years ago. Then it has moved out by $0.035 \times \qty{384400}{km} = \qty{13500}{km}$, a mean rate of $\qty{2.2}{cm}$ a year, against $\qty{3.83}{cm}$ today [@williams2000; @williams2016]. The tides of today slow the Earth faster than the average of the past. Why? One likely reason is the oceans. The friction of the tides depends on the shape and the depth of the ocean basins, which change as the continents move [@williams2000].

::: check chk:ems-tides-and-day
1. Why are the tides largest at new and full Moon, and not at the quarters?
2. The Moon is at $\qty{360000}{km}$ on the day of a full Moon. By what factor is its tide larger than at the mean distance, $\qty{384400}{km}$?
3. A fossil shows 420 daily lines in a year. How long was the day?
:::
