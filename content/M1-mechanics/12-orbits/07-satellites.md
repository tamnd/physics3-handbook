---
title: Satellites of the Earth
---

On a clear evening, soon after sunset, you can sometimes see a bright point cross the sky in a few minutes. It does not blink, and you hear nothing. That is the space station, high enough to be still in sunlight. It is one of thousands of satellites that go around the Earth. Each one follows the laws of this chapter, with the Earth at the focus and $GM_\oplus = \const{GM_E}$ [@prsa2016]. This section looks at three kinds of orbit: the low orbit of the [International Space Station]{.idx}, the geostationary orbit of the weather and television satellites, and the orbits of the navigation satellites. It ends with the six numbers that fix an orbit, and with a first case where Newton's mechanics is not enough.

## The International Space Station {#sec:iss}

To find the station in the sky you need its orbit, and anyone can look it up. The orbits of satellites are published as sets of elements, which a later part of this section explains. The data set `celestrak-iss` holds the elements of the station for 16 December 2026, from CelesTrak [@celestrak2026]. They give the number of turns in a day, not the size of the orbit. But the third law turns one into the other.

::: example ex:iss-orbit (The orbit of the ISS from its elements)
The elements of the station give the mean motion of $15.498\,983$ turns a day and the eccentricity $e = 0.000\,692$. Find the period, the semi-major axis, the height above the equator, the speed, and the difference between the highest and the lowest points. Take the equatorial radius of the Earth as $R_\oplus = \const[4]{R_E}$.

The period is one day divided by the number of turns: $T = 86\,400\ \mathrm{s}/15.498\,983 = 5574.6\ \mathrm{s} = 92.91\ \mathrm{min}$. The mass of the station is nothing beside the mass of the Earth, so @eq:kepler-third-law gives
$$ a = \left( \frac{GM_\oplus T^2}{4\pi^2} \right)^{1/3}, $$
which is $6795\ \mathrm{km}$. The station is $417\ \mathrm{km}$ above the equator. Its speed is $\sqrt{GM_\oplus/a} = 7.66\ \mathrm{km/s}$. The highest and the lowest points are $r_a - r_p = 2ae = 9.4\ \mathrm{km}$ apart, so the orbit is a circle to within 0.07 percent.
:::

On the scale of the Earth the orbit is a thin ring close above the ground, as @fig:iss shows. You may think that the crew float because gravity is weak up there. It is not: at this height it is still $GM_\oplus/a^2 = 8.63\ \mathrm{m/s^2}$, 88 percent of its value on the ground. The crew float because the station and everything in it fall together, on the same orbit, with the same acceleration. Nothing in the station pushes on the crew, so they feel no weight.

::: figure fig:iss {fig=m1-12-iss width=1.0 alt="Two panels. Left: a large circle for the Earth with a thin coloured ring a little outside it, the orbit of the station. Right: a small piece of the same drawing, enlarged, with the ground, the orbit 417 km above it, and a bar for 100 km."}
The orbit of the International Space Station. (a) To scale with the Earth, the orbit (coloured) is a thin ring close above the ground. (b) A strip near the ground, $600\ \mathrm{km}$ long: the orbit is $417\ \mathrm{km}$ up.
:::

At $417\ \mathrm{km}$ there is still a little air, and it drags on the station and takes away energy. By @eq:orbit-energy-axis the energy $-GMm/(2a)$ falls only if $a$ falls, so the orbit shrinks. On a smaller circle the speed $\sqrt{GM/a}$ is larger. So drag makes the station go faster, not slower. @exr:drag-speeds-up shows why: gravity does more work on the falling station than the drag takes away. From time to time an engine on the station or on a visiting craft fires forward and lifts the orbit again. By @eq:vis-viva, each $0.56\ \mathrm{m/s}$ of such a burn raises $a$ by $1\ \mathrm{km}$.

## The geostationary orbit {#sec:geostationary}

A television dish on a wall never moves, and still it always points at its satellite. So this satellite must stay above one point of the ground and turn with the Earth. Its orbit is a **geostationary orbit**. It must meet three conditions. It is a circle, so that the satellite turns at a constant rate. Its period is the time in which the Earth turns once relative to the stars, the sidereal day of $86\,164.1\ \mathrm{s}$. And it lies in the plane of the equator, in the direction in which the Earth turns.

You could not place such a satellite above London, because the plane of every orbit passes through the centre of the Earth. An orbit in any plane other than that of the equator goes north and south of the equator in each turn. In such an orbit a satellite on it cannot stay above one point. With $T = 86\,164.1\ \mathrm{s}$, @eq:kepler-third-law gives $a = 42\,164\ \mathrm{km}$. That is $35\,786\ \mathrm{km}$ above the equator, 5.6 radii of the Earth, and the speed is $3.07\ \mathrm{km/s}$. A radio signal goes up and down again in $0.24\ \mathrm{s}$, a delay that you can hear in a call through such a satellite.

## Orbital elements {#sec:orbital-elements}

How many numbers fix an orbit? The motion follows from the position and the velocity at one instant, which are six numbers. So an orbit needs six numbers, and an instant at which they hold, the epoch. The six numbers that astronomers use are the **orbital elements**. Each says something that you can see. @fig:orbital-elements shows their angles in space.

::: figure fig:orbital-elements {fig=m1-12-orbital-elements width=0.7 alt="A grey round reference plane seen from above at a slant, with an axis x in it and an axis z standing up from the centre O. A coloured ellipse, the orbit, lies in a plane tilted to it, half above it and half below. The two planes meet in a dashed line through O, the line of nodes, which reaches the orbit at the ascending node N. Arcs mark the angle Omega from x to N in the grey plane, the angle omega from N to the periapsis P in the plane of the orbit, and the angle i between z and the arrow L, which stands at right angles to the orbit."}
The angles of the orbital elements. The grey plane is the reference plane, with a fixed direction $x$ in it and the axis $z$ at right angles to it. The orbit (coloured) lies in a plane tilted by the inclination $i$, which is also the angle between $z$ and $\mathbf{L}$. The two planes meet in the line of nodes (dashed). At the ascending node $N$ the body crosses the reference plane going north. The angle $\Omega$ from $x$ to $N$ is in the reference plane, and the angle $\omega$ from $N$ to the periapsis $P$ is in the plane of the orbit. The dot $m$ is the body at the epoch. The drawing uses $i = 40^\circ$, $\Omega = 100^\circ$, $\omega = 60^\circ$ and $e = 0.4$.
:::

- The semi-major axis $a$ and the eccentricity $e$ give the size and the shape. By @eq:orbit-energy-axis and @eq:eccentricity-energy they come from the energy and the size of the angular momentum.
- The [inclination]{.idx} $i$ and the [longitude of the ascending node]{.idx} $\Omega$ give the plane. The inclination is the angle between the plane of the orbit and a reference plane: the equator for a satellite, the plane of the Earth's orbit for a planet. The ascending node is where the orbit crosses that plane going north. Both come from the direction of $\mathbf{L}$.
- The [argument of the periapsis]{.idx} $\omega$ gives the direction of the periapsis in the plane of the orbit, measured from the ascending node. It comes from the direction of the eccentricity vector of @eq:eccentricity-vector.
- The [mean anomaly]{.idx} at the epoch gives where the body is on its orbit at that instant, as a fraction of a period after the periapsis.

The elements of the ISS of @ex:iss-orbit are of this kind, with the mean motion in place of $a$. The United States Space Force fits such elements to the tracking data of thousands of objects and publishes them. Its fit uses a model with the flattening of the Earth and the drag of the air. So the elements are means over that model, not the exact elements of a Kepler orbit. The value of $a$ from the mean motion is good to about 10 km, the size of the swing that the flattening of the Earth gives $a$ in each orbit.

@fig:iss-ground-track shows what the elements mean on the ground. The station moves between the latitudes $51.6^\circ$ north and south, the inclination of its orbit. In one turn of 92.9 min the Earth turns by $23.3^\circ$ under the orbit. The bulge of the Earth also turns the plane of the orbit slowly to the west, by about $5^\circ$ a day for the station, which is $0.3^\circ$ in each turn. So each pass crosses the equator about $23.6^\circ$ farther west than the one before.

::: figure fig:iss-ground-track {fig=m1-12-iss-ground-track width=1.0 interactive=iss-ground-track alt="A map of latitude against longitude, from minus 180 to 180 degrees and from minus 90 to 90 degrees. A coloured wavy line, the track of the station, goes three times between the dashed lines at 51.6 degrees north and south. Each wave starts on the equator a little to the west of the one before; numbers 1, 2 and 3 mark the three crossings of the equator going north, and a short arrow shows the shift of 23.3 degrees."}
The ground track of the International Space Station over three turns, on a map of longitude against latitude. The figure uses the period and the inclination from the elements of 16 December 2026, and the first pass starts at an ascending node at longitude 0. It leaves out the slow turn of the plane of the orbit. The track stays between the latitudes $\pm 51.6^\circ$ (dashed). Each pass crosses the equator $23.3^\circ$ west of the one before. On the web page the station moves along the track, and you can set the inclination and the height to see how the track changes.
:::

## Navigation satellites and the step to relativity {#sec:gps}

When your phone finds where you are, it listens to the satellites of the [Global Positioning System]{.idx}. They go around the Earth twice in each sidereal day. With $T = 43\,082\ \mathrm{s}$, @eq:kepler-third-law gives $a = 26\,562\ \mathrm{km}$, a height of $20\,184\ \mathrm{km}$, and the speed $3.87\ \mathrm{km/s}$. Each satellite carries an atomic clock and sends the time. A receiver finds its distance from each satellite from the time the signal takes to arrive. Light goes $30\ \mathrm{cm}$ in a nanosecond, so an error of one microsecond in a clock is an error of 300 m in the position.

Here Newton's mechanics is not enough. Two effects of relativity change the rate of the clocks on the satellites. Moving clocks run slow, by the fraction $v^2/(2c^2)$, which is $7.21\ \mathrm{\mu s}$ a day at $3.874\ \mathrm{km/s}$. Clocks higher in the gravity of the Earth run fast, by the fraction $GM_\oplus(1/R_\oplus - 1/a)/c^2$, which is $45.65\ \mathrm{\mu s}$ a day. Together the two effects make a clock on a satellite gain about $38\ \mathrm{\mu s}$ a day on a clock on the ground. @fig:gps-clock-gain shows the two effects and their sum for circular orbits of all sizes. Without this correction, the error in the position would grow by more than 11 km a day. The clocks are set to run slow by this amount before launch [@ashby2003]. Volume R1 derives the first effect, and Volume R2 the second. The orbit itself, with its period and its height, is pure Newton.

::: figure fig:gps-clock-gain {fig=m1-12-gps-clocks width=0.8 alt="A graph of the gain of a clock on a circular orbit, in microseconds a day, against the radius of the orbit from 6378 to 45 000 km. A rising dashed curve for the height, positive; a dotted curve for the speed, negative, that rises toward zero; and their sum in colour, which crosses zero at 1.5 Earth radii. At the space station the sum is about minus 25. At the GPS orbit, 26 562 km, the dots are at 45.65, minus 7.21 and 38.4."}
The gain of a clock on a circular orbit of radius $a$ over a clock on the ground, in microseconds a day. The speed makes the clock slow by $v^2/(2c^2)$ (dotted). The height makes it fast by $GM_\oplus(1/R_\oplus - 1/a)/c^2$ (dashed). The sum (coloured) is zero at $a = 1.5\,R_\oplus$. On the GPS orbit the sum is $+38.4\ \mathrm{\mu s}$ a day. On the low orbit of the ISS the speed has the larger effect, and the sum is about $-25\ \mathrm{\mu s}$ a day.
:::

::: check chk:satellites
1. A satellite makes exactly 16 turns a day on a circular orbit. Find its height above the equator.
2. Why can a geostationary satellite not stay above London?
3. Which elements change when the station of @sec:iss fires its engine forward for a reboost? Which stay the same?
4. A satellite on an orbit with $i = 98^\circ$ moves partly against the turn of the Earth. Over which latitudes does it pass?
:::
