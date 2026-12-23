---
title: The limits of Newtonian mechanics
---

The map on your phone works with the clocks of the GPS satellites, and these clocks were set to run slow before the launch. Newton's laws give no reason to do this. In this volume we used them for cars, planets, pendulums and rockets, and they agreed with each measurement to its precision. But they are not exact. They fail for bodies that move at speeds near the speed of light $c$, for clocks and orbits in strong gravity, and for bodies as small as an atom. This section shows each failure with a number, and says how large the error of Newtonian mechanics is where we use it.

## Speeds near the speed of light {#sec:fast-electrons}

In Newtonian mechanics the momentum of a body is $m\mathbf{v}$, and a steady force can push a body to any speed. Special relativity, the subject of Volume R1, changes the momentum to

$$ \mathbf{p} = \gamma m\mathbf{v}, \qquad \gamma = \frac{1}{\sqrt{1 - v^2/c^2}}. $$ {#eq:lorentz-factor}

The [Lorentz factor]{.idx} $\gamma$ is 1 at rest and grows without bound as $v$ comes near $c$. So no body with mass reaches $c$. For a slow body, $\gamma - 1$ is about $v^2/2c^2$, and Newton's momentum is a good approximation.

::: example ex:momentum-correction (The correction to the momentum of a car and of an electron)
Find $\gamma - 1$, the part by which the momentum of relativity is larger than $m v$, for a car at $v = \qty{30}{m/s}$ and for an electron at $v = 0.1c$.

*Solution.* For the car, $v/c = 1.0 \times 10^{-7}$, so

$$ \gamma - 1 = \frac{v^2}{2c^2} = 5.0 \times 10^{-15}. $$

For the electron, $v^2/c^2 = 0.01$, and @eq:lorentz-factor gives $\gamma = 1/\sqrt{0.99} = 1.00504$. Its momentum is 0.5 percent larger than $m v$.

*Check.* No speedometer and no scale can see a part in $10^{15}$, so for the car Newton's momentum is exact for all purposes. At $0.1c$ the electron moves at $\qty{3.0e7}{m/s}$, and the correction is still small. It grows fast near $c$. @fig:lorentz-correction shows $\gamma - 1$ against the speed.
:::

::: figure fig:lorentz-correction {fig=m1-13-lorentz-correction width=1.0 alt="Two graphs of gamma minus 1 against the speed as a part of the speed of light. Left, both on logarithmic scales, the speed from 10 to the minus 8 to 1: gamma minus 1 and v squared over 2 c squared lie on one straight line, with points for a car near 10 to the minus 15, a GPS satellite near 10 to the minus 10, an electron at 0.1 c and the electron of a television tube. Right, on linear scales from 0 to 1: the solid curve of relativity stays near the dashed curve v squared over 2 c squared up to about 0.3, then bends up and rises without bound near the dashed line at 1. Points mark the television tube and an electron of Bertozzi at 0.86 c."}
The correction $\gamma - 1$ to Newton's momentum against the speed $v/c$. (a) On logarithmic scales, $\gamma - 1$ is equal to $v^2/2c^2$ for slow bodies: the car of @ex:momentum-correction, a GPS satellite, the electron at $0.1c$ and the electron of a television tube. (b) On linear scales, the curve of relativity leaves $v^2/2c^2$ above about $0.3c$ and grows without limit near $c$. The points are the television tube, at $0.302c$, and an electron of Bertozzi at 0.5 MeV, at $0.86c$.
:::

Electrons reach such speeds easily. In the tube of an old television set, a voltage of 25 kV gives each electron the kinetic energy of 25 keV. Newton's $K = \tfrac12 m v^2$ then gives $v = 0.313c$. Relativity gives $\gamma = 1.0489$ and $v = 0.302c$, so Newton's speed is 3.6 percent too large. In 1964 William Bertozzi measured the speed of electrons from an accelerator by the time they took to fly 8.4 m [@bertozzi1964]. At 0.5 MeV Newton's formula gives $1.40c$, and at 15 MeV it gives $7.66c$. The measured speeds were about $0.86c$ and nearly $c$, as relativity says. @fig:electron-speed shows the two curves.

::: figure fig:electron-speed {fig=m1-13-electron-speed width=0.7}
The speed of an electron against its kinetic energy $K$, on a log scale from 1 keV to 100 MeV. Newton's formula $v = \sqrt{2K/m}$ grows without bound and passes $c$ at 255 keV. The formula of relativity bends over and stays below $c$. The two differ by 1 percent at 6.8 keV. The marks show 25 keV, the electrons of an old television tube, and 0.5 MeV and 15 MeV, two energies of Bertozzi's experiment.
:::

## Clocks in orbit {#sec:gps-clocks}

The satellites of the [Global Positioning System]{.idx} carry [atomic clocks]{.idx key="atomic clock"}. A receiver finds its position from the times at which the signals of four or more satellites arrive. An error of 1 ns in a time is an error of 30 cm in a distance, because light moves 30 cm in 1 ns. Newtonian mechanics has one time for all clocks. Relativity has two corrections to it.

A clock that moves at the speed $v$ runs slow by the part $v^2/2c^2$ (Volume R1). A clock that is higher in the gravity of the Earth runs fast (Volume R2). Take a clock at the distance $r$ from the centre and a clock on the ground at the distance $R$. The higher clock gains the part $(GM_E/c^2)(1/R - 1/r)$. The two parts are

$$ -\frac{v^2}{2c^2} ,\qquad \frac{GM_E}{c^2}\left(\frac{1}{R} - \frac{1}{r}\right). $$ {#eq:gps-rates}

::: example ex:gps-clocks (The clocks of GPS)
A GPS satellite moves on a circle of radius $r = \qty{26560}{km}$ at the speed $v = \qty{3874}{m/s}$. By how much does its clock gain or lose each day, compared with a clock on the ground? Take $GM_E = \const{GM_E}$, so that with $G = \const[5]{G}$ the mass of the Earth is $M_E = \qty{5.9722e24}{kg}$. Take the mean radius of the Earth $R = \const{R_E_mean}$, and neglect the turn of the Earth.

*Solution.* The speed makes the clock lose, by @eq:gps-rates,

$$ \frac{v^2}{2c^2} \times \qty{86400}{s} = \qty{7.21}{µs}. $$

The height makes it gain

$$ \frac{GM_E}{c^2}\left(\frac{1}{R} - \frac{1}{r}\right) \times \qty{86400}{s} = \qty{45.72}{µs}. $$

The net gain is $45.72 - 7.21 = 38.51$, that is 38.5 µs a day.

*Check.* In 38.5 µs light moves 11.5 km. A receiver that used clocks with this error would be wrong by kilometres within a day. Ashby's full model, with the turn of the Earth and its flat shape, gives 38.6 µs a day [@ashby2003]. The clocks of GPS are set before the launch to run slow by 4.465 parts in $10^{10}$, which removes this gain.
:::

@fig:gps-clocks shows the two parts and their sum. The corrections are parts in $10^{10}$, but a system that measures distances to metres with signals at the speed of light needs them. Each position from GPS depends on relativity.

::: figure fig:gps-clocks {fig=m1-13-gps-clocks width=0.7}
The daily gain of a GPS clock over a clock on the ground, in microseconds. The speed of the satellite makes it lose 7.2 µs; its height in the gravity of the Earth makes it gain 45.7 µs. The net gain is 38.5 µs a day, which light crosses in 11.5 km.
:::

## The perihelion of Mercury {#sec:mercury}

By Chapter 12, a planet that only the Sun pulls moves on an ellipse that does not turn. The other planets pull too, so the ellipse of each planet turns slowly. The point of the orbit nearest to the Sun, the perihelion, moves around the Sun. For [Mercury]{.idx key="Mercury!perihelion of"}, the measured turn is about 575 arcseconds a century relative to the stars. Newtonian gravity with the pulls of the other planets gives about 532. In 1859 [Urbain Le Verrier]{.idx key="Le Verrier, Urbain"} found that the difference could not be explained. Today it is 43 arcseconds a century.

General relativity (Volume R2) explains it. The orbit turns in each revolution by the angle

$$ \Delta\phi = \frac{6\pi GM_\odot}{a(1 - e^2)c^2}, $$

with $a$ the semi-major axis and $e$ the eccentricity of Chapter 12. For Mercury, $a = \qty{5.791e10}{m}$ and $e = 0.2056$, so $\Delta\phi = \qty{5.02e-7}{rad}$ in each orbit. Mercury goes around the Sun once in 87.97 days, 415.2 times a century, so the orbit turns by 43.0 arcseconds a century. The measurements agree with this number to a few parts in 1000 [@will2014]. @fig:mercury-perihelion shows the turning ellipse.

::: figure fig:mercury-perihelion {fig=m1-13-mercury-perihelion width=0.6}
The orbit of Mercury turns slowly around the Sun, and its perihelion moves. The drawing makes the turn far larger and the ellipse more eccentric, so that the turn shows. The true extra turn of general relativity is 43 arcseconds a century. At that rate a full turn would take about 3 million years.
:::

In gravity, the small number that measures the error of Newtonian mechanics is $GM/(rc^2)$, at the distance $r$ from a body of mass $M$. It is $2.5 \times 10^{-8}$ at the orbit of Mercury, $7.0 \times 10^{-10}$ at the surface of the Earth and $1.7 \times 10^{-10}$ at the orbit of a GPS satellite. These numbers set the size of the corrections of this section.

## Atoms {#sec:atoms}

Newtonian mechanics with the electric force could give an atom of hydrogen: an electron on an orbit around a proton, as a planet around the Sun. But an electron that moves on a curve radiates light (Volume E1). It would lose its energy and spiral into the proton in about $1.6 \times 10^{-11}$ s. Atoms are stable, so the model is wrong.

Quantum mechanics (Volume Q1) gives each body a wavelength $h/(m v)$, with $h$ the Planck constant. An electron in hydrogen moves at about $v = \qty{2.19e6}{m/s}$, so its wavelength is $\qty{3.3e-10}{m}$, three times the diameter of the atom, $\qty{1.06e-10}{m}$. The wave cannot be neglected, and the idea of a path fails. For a car of 1000 kg at 30 m/s the wavelength is $\qty{2.2e-38}{m}$, far smaller than a proton. For all bodies that we can see, the waves do not show.

## What Newtonian mechanics gets right {#sec:newton-domain}

Newtonian mechanics is not wrong. It is the limit of relativity when $v/c$ and $GM/(rc^2)$ are small, and the limit of [quantum mechanics]{.idx} when the wavelength $h/(mv)$ is small next to the size of the motion. In that domain its errors are as small as these numbers. @fig:newton-domain-map shows the domain on a map of speed against size.

| Case | Small number | Size |
| --- | --- | --- |
| A car at 30 m/s | $v^2/2c^2$ | $5.0 \times 10^{-15}$ |
| A GPS satellite | $GM_E/(rc^2)$ | $1.7 \times 10^{-10}$ |
| Mercury | $GM_\odot/(rc^2)$ | $2.5 \times 10^{-8}$ |
| An electron at 25 keV | $\gamma - 1$ | $0.049$ |
| An electron in hydrogen | wavelength / size of the atom | about 3 |

::: figure fig:newton-domain-map {fig=m1-13-newton-domain-map width=0.8}
A map of the speed of a body against its size, both on log scales. Newtonian mechanics holds in the large region at the lower right, away from the speed of light and from the size of atoms. Relativity is needed near $c$, at the top, and quantum mechanics for small and slow bodies, at the left. The quantum boundary, for a body of the density of water, is where the wavelength $h/(mv)$ equals the size. The dashed line is the same boundary for an electron, where its wavelength $h/(m_e v)$ equals the size; the electron in hydrogen lies to the left of it. The points mark a car, a GPS satellite, Mercury, the electrons of a television tube and an electron in hydrogen.
:::

A car designer, a bridge builder or a planner of a mission to Mars needs no other mechanics. The next volumes take Newton's laws further, and the volumes R1, R2 and Q1 show what replaces them at their limits.

::: check chk:limits
1. At what speed, as a part of $c$, is $\gamma - 1 = 0.01$?
2. If the clocks of GPS were not corrected, by how much would they gain in a week? How far does light move in that time?
3. How many times does Mercury go around the Sun in a century? Use this to turn $\qty{5.02e-7}{rad}$ an orbit into arcseconds a century.
4. A grain of dust of mass $10^{-15}$ kg moves at 1 mm/s. Find its wavelength $h/(mv)$. Does Newtonian mechanics hold for it?
:::
