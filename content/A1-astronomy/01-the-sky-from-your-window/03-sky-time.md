---
title: Sidereal and solar time
---

The sky is a clock. Its hand is the meridian, and the stars are the marks of its face. But it keeps a time of its own, a little faster than the time of our watches. Why does it run fast, and how do you read it?

## Two kinds of day

Time the return of a star to the meridian with a good watch. From one upper transit to the next, the watch counts 23 h 56 min 4.09 s, or $\qty{86164.09}{s}$. This is one turn of the Earth measured against the stars, the **sidereal day**. It is the same for every star, because the stars keep their places on the sphere.

Now time the return of the Sun to the meridian, from one noon to the next. Over a year, the mean of this time is exactly 24 h, $\qty{86400}{s}$. This is the **solar day**, the day of our clocks. The solar day is longer than the sidereal day by
$$ \qty{86400}{s} - \qty{86164.09}{s} = \qty{235.91}{s} , $$
or 3 min 56 s. This is why the stars come back to the same place about four minutes earlier each night. @fig:sky-sidereal-solar shows where the four minutes come from.

::: figure fig:sky-sidereal-solar {fig=a1-01-sidereal-solar width=1}
Why the solar day is longer than the sidereal day, not to scale. The Earth E moves on its orbit about the Sun S by about $\qty{1}{°}$ a day. At position 1, the Sun and a distant star are both on the meridian of the observer, the arrow. At position 2, one sidereal day later, the Earth has made one full turn: the arrow points again at the star, but not yet at the Sun. The Earth must turn by about $\qty{1}{°}$ more, which takes about 4 minutes, before the Sun is on the meridian again.
:::

The cause is the orbit of the Earth. In one day the Earth moves about $\qty{1}{°}$ along its orbit about the Sun. So after one turn against the stars, the Sun is no longer on the meridian. It has moved about $\qty{1}{°}$ to the east among the stars. The Earth must turn by that extra degree before the Sun is back on the meridian. It turns at $\qty{360}{°}$ per sidereal day, about $\qty{0.25}{°}$ in a minute, so the extra degree takes about 4 minutes.

::: derivation der:sky-two-days (The sidereal day from the solar day)
Let $T_\mathrm{sid}$ be the sidereal day, $T_\mathrm{syn}$ the solar day and $T_\mathrm{yr}$ the year. The Earth turns at the angular speed $2\pi/T_\mathrm{sid}$ against the stars. The Sun moves east among the stars at $2\pi/T_\mathrm{yr}$, in the same sense as the turn of the Earth. So against the Sun the Earth turns at the difference of the two rates, and one turn against the Sun is the solar day:
$$ \frac{1}{T_\mathrm{syn}} = \frac{1}{T_\mathrm{sid}} - \frac{1}{T_\mathrm{yr}} . $$ {#eq:sky-two-days}
With $T_\mathrm{syn} = \qty{1}{d}$ and $T_\mathrm{yr} = \qty{365.2422}{d}$, the year of the seasons,
$$ T_\mathrm{sid} = \frac{T_\mathrm{syn}T_\mathrm{yr}}{T_\mathrm{yr} + T_\mathrm{syn}} = \frac{\qty{1}{d} \times \qty{365.2422}{d}}{\qty{366.2422}{d}} = \qty{0.9972696}{d} = \qty{86164.09}{s} . $$
In one year the Earth turns 366.2422 times against the stars, and the Sun crosses the meridian only 365.2422 times. One turn is used up by the trip around the Sun. The year of the seasons is counted from the vernal equinox, which drifts slowly among the stars (@sec:sky-moving-axis). So this is strictly the turn against the equinox; the turn against the stars is $\qty{0.008}{s}$ longer.
:::

The subscript of $T_\mathrm{syn}$ is short for synodic: a synodic period is measured against the Sun, which moves, and not against the stars. Chapter 3 uses @eq:sky-two-days in the same form for the planets. There the synodic period is the time between two returns to the same place against the Sun.

::: example ex:sky-orbit-speed (The four minutes from the speed of the Earth)
The Earth moves on its orbit at $v = \qty{29.78}{km/s}$, at the distance $r = \const[4]{au} = \qty{1.496e8}{km}$ from the Sun. Its angular speed about the Sun is
$$ \omega = \frac{v}{r} = \frac{\qty{29.78}{km/s}}{\qty{1.496e8}{km}} = \qty{1.991e-7}{rad/s} , $$
which is $\omega\,\Delta t_\mathrm{d} = \qty{1.991e-7}{rad/s} \times \qty{86400}{s} = \qty{0.01720}{rad}$, or $\qty{0.9854}{°}$, in one day. The Earth turns by $\qty{360}{°}$ in $\qty{86164}{s}$, so it turns by this extra angle in
$$ \Delta t = \frac{\qty{0.9854}{°}}{\qty{360}{°}} \times \qty{86164}{s} = \qty{235.9}{s} , $$
or 3 min 56 s. The orbital speed by itself gives the difference of the two days.
:::

The sky turns by $\qty{360}{°}$ in a sidereal day, so it turns by $\qty{15.04}{°}$ in one hour of our clocks. A sidereal hour, the 24th part of a sidereal day, is 59 min 50.17 s. So the clock of the stars counts 1.002738 sidereal hours in each hour of our clocks. Over a month it gains about two hours, and in a year a whole day.

## Sidereal time

To read the clock of the stars, we need one point of the sky to watch. Take the vernal equinox, which turns with the stars, and its hour angle. This is the **sidereal time** $\theta_\mathrm{L}$ of the place, the local sidereal time. It is 0 h when the vernal equinox crosses the meridian, and it grows by 24 h in one sidereal day. By @eq:sky-hour-angle, a star crosses your meridian when the local sidereal time equals its right ascension. So the local sidereal time tells you at a glance which stars are on the meridian now: those whose right ascension equals it.

Two places at different longitudes have different meridians, so their sidereal times differ. At Greenwich, at the longitude 0, the sidereal time is $\theta_\mathrm{G}$. Take a place at the longitude $\Lambda$ east of Greenwich. Its meridian is $\Lambda$ east of that of Greenwich, and the vernal equinox reaches it earlier, so
$$ \theta_\mathrm{L} = \theta_\mathrm{G} + \Lambda , $$ {#eq:sky-lst}
with $\Lambda$ in hours: $\qty{15}{°}$ of longitude is one hour.

Where does $\theta_\mathrm{G}$ come from? The sidereal time at Greenwich depends on the date and on the universal time, UT, which is the mean solar time at Greenwich. The almanacs and the program `skychart` compute it from a formula of the International Astronomical Union, which Meeus gives in a form for a calculator [@meeus1998, Chapter 12]. At 0 h UT on 1 January 2027 it is 6.6948 h. After that it grows by 1.002738 sidereal hours in each hour of UT.

::: example ex:sky-lst-hanoi (The local sidereal time in Hanoi)
Find the local sidereal time in Hanoi at 20:00 on 1 January 2027. Hanoi keeps the time of the zone UTC+7, so 20:00 there is 13:00 UT. The sidereal time at Greenwich at 0 h UT is $\theta_0 = \qty{6.6948}{h}$, and after $t = \qty{13}{h}$ it is
$$ \theta_\mathrm{G} = \theta_0 + 1.002738\,t = \qty{6.6948}{h} + \qty{13.0356}{h} = \qty{19.7304}{h} . $$
Hanoi is at the longitude $\qty{105.854}{°}$ E, which is $\Lambda = \qty{7.0569}{h}$. By @eq:sky-lst,
$$ \theta_\mathrm{L} = \qty{19.7304}{h} + \qty{7.0569}{h} = \qty{26.7873}{h} , $$
and taking away the full day of 24 h gives $\theta_\mathrm{L} = \qty{2.7873}{h}$, or 2 h 47 min 14 s. The stars with right ascension near 2 h 47 min are on the meridian of Hanoi: Mirfak, at the right ascension 3 h 26 min, crosses it about 39 minutes later, high in the north.
:::

::: example ex:sky-sirius-transit (When Sirius crosses the meridian)
On the same night, when does Sirius cross the meridian of Hanoi? Its right ascension of the date is $\alpha = \qty{6.7727}{h}$. At 20:00 the local sidereal time is $\qty{2.7873}{h}$, so the sidereal clock must still advance by $\Delta\theta = \qty{6.7727}{h} - \qty{2.7873}{h} = \qty{3.9854}{h}$. The sidereal clock runs 1.002738 times as fast as ours, so this takes
$$ \Delta t = \frac{\Delta\theta}{1.002738} = \frac{\qty{3.9854}{h}}{1.002738} = \qty{3.9745}{h} , $$
or 3 h 58.5 min. Sirius crosses the meridian at 23:58:28, a little before midnight, at the altitude $\qty{52.22}{°}$ (@sec:sky-coordinates). A month later it crosses about two hours earlier, near 22:00.
:::

@fig:sky-transit-year follows the time of the transit of Sirius through the year. It falls by 3 min 56 s each day and goes once around the clock in a year.

::: figure fig:sky-transit-year {fig=a1-01-transit-year width=0.9}
The time of the upper transit of Sirius in Hanoi, in the time of the zone UTC+7, for each day of 2027, from `skychart`. It comes earlier by 3 min 56 s each day. The dots mark the transits that happen at night, with the Sun below the horizon; from about 1 April to early October Sirius crosses the meridian in daylight.
:::

## Time zones

The solar time of a place is the hour angle of the Sun, plus 12 h so that the day starts at midnight. So each meridian has its own solar time, and before the railways each town kept its own. But trains cannot run on a different time in each town. Today a country keeps the mean solar time of one meridian, a whole number of hours from Greenwich. Vietnam keeps UTC+7, the mean solar time of the meridian $\qty{105}{°}$ E.

A place east of that meridian sees the mean Sun cross its meridian before 12:00 on the clock, by 4 minutes for each degree. Hanoi is $\qty{0.85}{°}$ east, so its mean noon is at 11:56.6. Ho Chi Minh City, at $\qty{106.70}{°}$ E, has its mean noon at 11:53.2, and Điện Biên Phủ, at $\qty{103.02}{°}$ E, at 12:07.9. @fig:sky-time-zone shows the whole country.

::: figure fig:sky-time-zone {fig=a1-01-time-zone width=0.8}
The time of the mean solar noon on the clocks of the zone UTC+7 against the longitude, for six places in Vietnam. The line has the slope of 4 minutes for each degree, and it crosses 12:00 at the meridian $\qty{105}{°}$ E of the zone.
:::

## The equation of time

A sundial and a clock do not agree, because the real Sun does not cross the meridian at the mean noon. A sundial shows the time of the real Sun, the apparent solar time. It runs up to a quarter of an hour fast or slow against a clock. The difference, apparent solar time minus mean solar time, is the **equation of time** $E_t$, @fig:sky-eqtime. The word "equation" is old and here means a correction.

::: figure fig:sky-eqtime {fig=a1-01-eqtime width=1}
The equation of time over 2027, apparent minus mean solar time, from `skychart` (thick line). It is least, $\qty{-14.2}{min}$, on 11 February and largest, $\qty{16.4}{min}$, on 3 November, and it is zero four times a year, near 15 April, 13 June, 1 September and 25 December. The thin lines are its two parts: the part of the ellipse of the orbit, with one cycle in a year, and the part of the tilt of the axis, with two.
:::

Why does the real Sun run fast and slow? @fig:sky-eqtime shows the equation of time over 2027, and the curve has two causes.

- *The orbit is an ellipse.* The Earth moves fastest at perihelion in early January, so the Sun then moves fastest to the east among the stars. Each solar day is then a little longer than the mean, and the Sun falls behind the mean Sun. On its own, this part would swing between about $\pm\qty{7.7}{min}$ once a year.
- *The axis is tilted.* The Sun moves along the ecliptic (@sec:sky-sun-year), which is tilted to the celestial equator, but time is measured by the hour angle, along the equator. Near the equinoxes the motion of the Sun is slanted to the equator, so less of it counts as motion in right ascension. Near the solstices it runs parallel to the equator, at a smaller circle of the sphere, so more of it counts. On its own, this part would swing between about $\pm\qty{9.9}{min}$ twice a year.

The sum of the two gives the curve. From it you find the clock time of the real noon at a place. It is the mean noon of the place minus the equation of time. In Hanoi the real noon is at 11:56.6 + 14.2 min = 12:10.8 on 11 February, and at 11:56.6 − 16.4 min = 11:40.2 on 3 November.

If you photograph the Sun at the same clock time every day of a year, the images do not stay in one place. They draw a figure eight, the [analemma]{.idx}, @fig:sky-analemma. Its height comes from the declination of the Sun, which changes with the season (@sec:sky-sun-year). Its width comes from the equation of time: a Sun that is 16 minutes ahead is $\qty{4}{°}$ west of where the mean Sun would be.

::: figure fig:sky-analemma {fig=a1-01-analemma width=0.6}
The analemma of Hanoi: the place of the Sun at 12:00 of the local mean time on each day of 2027, from `skychart`, with the first day of each month marked. North is the zenith side; the top of the eight is in June, near the zenith, and the bottom in December, at $\qty{45.5}{°}$. The loops are uneven because the two parts of the equation of time have different periods. The east-west angle is stretched about five times.
:::

::: check chk:sky-time
1. A star rises at 21:00 tonight. At about what time does it rise in 30 days?
2. The local sidereal time is 6 h 45 min. Which bright star of this section is on the meridian?
3. On which date in 2027 is a sundial furthest ahead of a clock? By how much?
:::
