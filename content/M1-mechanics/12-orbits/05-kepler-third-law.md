---
title: Two bodies and the third law
---

Watch a hammer thrower turn before the throw. The ball flies around the athlete, but she does not stand still at the centre. She leans back and moves on a small circle of her own, because the wire pulls her as hard as it pulls the ball. The Moon pulls the Earth in the same way. Up to now we left this out: in the model of @mod:kepler-problem the central body stands still. The model left two small failures in Section 12.1. The Moon came out at 27.45 d against the measured 27.32 d, and the giant planets sat up to two thousandths off the third law. This section lets both bodies move. The problem of two bodies turns into the Kepler problem with one change: $GM$ becomes $G(M + m)$.

## Two bodies become one {#sec:two-bodies}

Take two bodies of masses $m_1$ and $m_2$ at the positions $\mathbf{r}_1$ and $\mathbf{r}_2$ in an inertial frame, as in @fig:two-body. Only their gravity acts. Write $M = m_1 + m_2$ for the total mass, and define the centre of mass and the relative position:
$$ \mathbf{R} = \frac{m_1\mathbf{r}_1 + m_2\mathbf{r}_2}{M}, \qquad \mathbf{r} = \mathbf{r}_2 - \mathbf{r}_1. $$ {#eq:two-body-coordinates}
The vector $\mathbf{r}$ points from body 1 to body 2.

::: figure fig:two-body {fig=m1-12-two-body width=0.8 alt="Two dots, body 1 (larger) and body 2, with arrows from an origin O to each of them, labelled r1 and r2. An arrow r goes from body 1 to body 2. The centre of mass C lies on the line between them, closer to body 1, with the arrow R from O. Two short arrows show the forces: on body 1 toward body 2, and on body 2 toward body 1."}
The vectors of the two-body problem, drawn with $m_1 = 2m_2$. The positions $\mathbf{r}_1$ and $\mathbf{r}_2$ are measured from the origin $O$ of an inertial frame. The relative position $\mathbf{r}$ goes from body 1 to body 2. The centre of mass $C$, at $\mathbf{R}$, lies on the line between the bodies, at the distance $(m_2/M)\,r$ from body 1. The forces $\mathbf{F}_{12}$ on body 1 and $\mathbf{F}_{21}$ on body 2 are equal and opposite.
:::

::: derivation der:orbit-two-body (Two bodies reduce to one)
The force on body 2 is $\mathbf{F}_{21} = -Gm_1m_2\,\mathbf{r}/r^3$, toward body 1, and the force on body 1 is $\mathbf{F}_{12} = -\mathbf{F}_{21}$. Add the two equations of motion, $m_1\ddot{\mathbf{r}}_1 = \mathbf{F}_{12}$ and $m_2\ddot{\mathbf{r}}_2 = \mathbf{F}_{21}$. The forces cancel, so $M\ddot{\mathbf{R}} = 0$: the centre of mass moves on a straight line at constant speed, as in Chapter 5. Now divide each equation by its mass and subtract:
$$ \ddot{\mathbf{r}} = \ddot{\mathbf{r}}_2 - \ddot{\mathbf{r}}_1 = -\frac{Gm_1}{r^3}\,\mathbf{r} - \frac{Gm_2}{r^3}\,\mathbf{r} = -\frac{G(m_1 + m_2)}{r^3}\,\mathbf{r}. $$ {#eq:two-body-relative}
This is @eq:kepler-force divided by $m$, with $GM$ replaced by $G(m_1 + m_2)$.
:::

So the relative position obeys the Kepler problem with the sum of the two masses at the centre. Every result of Sections 12.2 to 12.4 holds for $\mathbf{r}$ with this one change. The relative orbit is a conic with body 1 at a focus, and $\mathbf{r}$ sweeps equal areas in equal times. Multiply @eq:two-body-relative by the reduced mass $\mu = m_1m_2/M$, which you met in Chapter 7, in collisions:
$$ \mu\,\ddot{\mathbf{r}} = -\frac{Gm_1m_2}{r^3}\,\mathbf{r}. $$
Read it as the equation of one body of mass $\mu$, pulled toward a fixed centre by the true force between the two bodies. The energy and the angular momentum of the motion about the centre of mass are $\tfrac12\mu\dot{\mathbf{r}}^2 - Gm_1m_2/r$ and $\mu\,\mathbf{r} \times \dot{\mathbf{r}}$. When $m_2 \ll m_1$, $\mu$ is close to $m_2$ and $M$ is close to $m_1$, and we are back at the model of @mod:kepler-problem.

To get back to the two real bodies, solve @eq:two-body-coordinates for their positions:
$$ \mathbf{r}_1 = \mathbf{R} - \frac{m_2}{M}\,\mathbf{r}, \qquad \mathbf{r}_2 = \mathbf{R} + \frac{m_1}{M}\,\mathbf{r}. $$ {#eq:two-body-positions}
In the frame of the centre of mass, $\mathbf{R}$ is fixed. Each body then moves on a copy of the relative orbit, shrunk by the factor $m_2/M$ or $m_1/M$, and body 1 is turned through $180^\circ$. Both orbits have the same shape and the same period, with a focus at $C$. The bodies are always on opposite sides of $C$, on one line through it. @fig:reduced-mass-two-bodies shows this.

::: figure fig:reduced-mass-two-bodies {fig=m1-12-reduced-mass-two-bodies width=1.0 alt="Two panels. Left: a small ellipse and a larger ellipse of the same shape that share the point C, on opposite sides; pairs of dots joined by lines through C show where the two bodies are at the same instant. Right: one ellipse, the sum of the two, with a fixed dot at its focus and one moving body of mass mu."}
Two bodies with $m_1 = 2m_2$ on orbits with $e = 0.5$. (a) In the frame of the centre of mass $C$ each body moves on an ellipse with a focus at $C$. The orbit of body 2 is twice as large as the orbit of body 1. Thin lines join three pairs of positions at the same instant; each passes through $C$. (b) The relative position $\mathbf{r}$ moves on an ellipse of the same shape, with the sum of the two sizes. It is the orbit of one body of mass $\mu$ around a fixed centre with $GM$, where $M = m_1 + m_2$.
:::

## Where the centre of mass is {#sec:barycentre}

Astronomers call the centre of mass of a system of bodies its [barycentre]{.idx}. For the Earth and the Moon, the mass ratio is $m_\text{Moon}/M_\oplus = 0.012\,300$ [@pitjeva2009]. By @eq:two-body-positions, the centre of the Earth is at the distance $a\,m_\text{Moon}/M$ from the barycentre, which is $4671\ \mathrm{km}$ for $a = 384\,400\ \mathrm{km}$. That is inside the Earth, three quarters of the way from the centre to the surface. The Earth swings around this point once a month. For the Sun and Jupiter the distance is $1.07$ radii of the Sun, a little outside its surface. @fig:barycentre draws both to scale.

::: figure fig:barycentre {fig=m1-12-barycentre width=1.0 alt="Two panels. Left: a circle for the Earth with a cross at its centre and a small open dot about three quarters of the way to the surface: the centre of mass of the Earth and the Moon. Right: a circle for the Sun with the centre of mass of the Sun and Jupiter a little outside its edge."}
The barycentre $C$ of two pairs, to scale. (a) The Earth and the Moon: $C$ is $4671\ \mathrm{km}$ from the centre of the Earth, inside it. (b) The Sun and Jupiter: $C$ is 1.07 radii of the Sun from its centre, a little outside the surface. The dashed lines point toward the smaller body, which is far off the drawing.
:::

A planet of another star is mostly far too faint to see, but its star swings around their barycentre. It moves toward us and away from us with the period of the planet, and the Doppler shift of its light shows the motion. Our own Sun moves at about $12.5\ \mathrm{m/s}$ around the barycentre of the Sun and Jupiter. In 1995 such a swing revealed the first planet around a star like the Sun [@mayor1995].

## The third law with two masses {#sec:third-law-masses}

The relative orbit is an ellipse with $G(m_1 + m_2)$ at the centre of force. How long does one turn take? The radius sweeps area at a constant rate, so divide the area of the ellipse by this rate.

::: derivation der:kepler-third-law (Kepler's third law)
Write $h = \lvert \mathbf{r} \times \dot{\mathbf{r}} \rvert$ for the angular momentum of the relative orbit per unit reduced mass, and $GM$ for $G(m_1 + m_2)$. By @eq:areal-velocity the radius sweeps the area at the constant rate $h/2$. In one period $T$ it sweeps the whole ellipse, of area $\pi ab$. So $T = 2\pi ab/h$. By @eq:orbit, the semi-latus rectum is $p = h^2/(GM)$, and by @eq:ellipse-polar and @eq:semi-minor-axis, $b^2 = a^2(1 - e^2) = ap$. Then
$$ T^2 = \frac{4\pi^2a^2b^2}{h^2} = \frac{4\pi^2a^3p}{GM\,p}, $$
and $p$ cancels:
$$ T^2 = \frac{4\pi^2a^3}{G(m_1 + m_2)}. $$ {#eq:kepler-third-law}
:::

::: lean der:kepler-third-law
Lean checks the algebra of this derivation. It takes an ellipse with $h \ne 0$ and $0 \le e < 1$, with $p = h^2/(GM)$, $a = p/(1 - e^2)$ and $b = p/\sqrt{1 - e^2}$, where $GM$ stands for $G(m_1 + m_2)$. If the radius sweeps the area $\pi ab$ in the time $T$ at the rate $h/2$ of the second law, then $T^2 = 4\pi^2a^3/(GM)$. The area $\pi ab$ of an ellipse is an assumption of the statement, not a result that Lean checks here.
:::

@eq:kepler-third-law is Kepler's third law for ellipses, with $a$ in place of the radius of @eq:kepler-third-circular. Look at what is missing: the period depends on $a$ only, not on $e$. A circle and a long thin ellipse with the same $a$ take the same time. @fig:same-period shows such a pair. What is new is the sum of the masses. For a planet, $T^2/a^3 = 4\pi^2/(GM_\odot(1 + m/M_\odot))$, so the ratio $4\pi^2a^3/(T^2GM_\odot)$ of @fig:t2-a3-planets is $1 + m/M_\odot$ and not 1.

::: figure fig:same-period {fig=m1-12-same-period width=1.0 alt="Two panels. Left: a circle and a long thin ellipse around the same focus F, with the same semi-major axis a. Twelve dots on each mark equal steps of time; on the ellipse they are far apart near F and crowded at the far end. Right: the area swept from F against the time; two straight lines from zero, the one of the circle steeper and reaching pi a squared, the one of the ellipse reaching pi a b, both at the same time T."}
A circle and an ellipse with $e = 0.8$ that have the same $a$ and the same focus $F$. (a) The dots mark each twelfth of the period on each orbit, from the point on the right. The two orbits cross at the ends of the minor axis of the ellipse, where $r = a$. (b) The area swept from $F$ grows at the constant rate $h/2$. The ellipse has the smaller area $\pi ab = 0.6\,\pi a^2$. It also has the smaller $h$, by the same factor $\sqrt{1 - e^2} = 0.6$. So both orbits take the same time $T = 2\pi ab/h$.
:::

Test it first on the Moon. With $m_\text{Moon}/M_\oplus = 0.0123$, the period of Section 12.1 shrinks by the factor $1/\sqrt{1.0123}$, from 27.45 d to 27.28 d. The measured period is 27.32 d, so the gap falls from 0.5 percent to 0.15 percent. What is left comes mostly from the Sun, which pulls the Earth and the Moon by different amounts.

Then test it on the planets. In @fig:t2-a3-planets (b), the hollow marks give $1 + m/M_\odot$, with $m$ the mass of the planet and of the planets inside its orbit. For Saturn, Uranus and Neptune the data agree with these marks within one or two error bars. For Jupiter the data give $1 + (0.60 \pm 0.06) \times 10^{-3}$, while its hollow mark is at $1 + 0.96 \times 10^{-3}$. The sign agrees and so does the order of magnitude, but the data fall short by more than a third. The law of two bodies leaves out the other planets, and Saturn pulls on Jupiter with up to 6 ten-thousandths of the pull of the Sun. A computer model of the Sun, Jupiter and Saturn, started from the Horizons positions and measured in the same way, gives the data value 0.60. With Saturn taken out, the same model gives the hollow mark. So the pull of Saturn causes the gap, in two ways. First, the mean pull of Saturn, spread around its orbit, points outward and takes a little from the pull of the Sun. This lowers the value by about 0.05 thousandths at all times. Second, and for the rest of the gap, the measure of $a$ is at fault. Saturn slowly changes the shape of the orbit of Jupiter, and half the sum of the least and the greatest distance is then not the $a$ of the law to this accuracy. In the model, each span of 1000 years from the year 1525 to the year 11525 gives a value between 0.57 and 0.93 thousandths.

## Weighing the Sun, the planets and the stars {#sec:weighing}

You cannot put the Sun on a scale, but @eq:kepler-third-law turns a period and a size into a mass. It gives $G(m_1 + m_2)$, so you weigh the pair, not one body. When one mass is much larger, you weigh that one.

The Sun first. The Earth goes around the Sun in $T = 365.256\ \mathrm{d}$ at $a = 1\ \mathrm{au}$. So $G(M_\odot + M_\oplus) = 4\pi^2a^3/T^2 = 1.327\,13 \times 10^{20}\ \mathrm{m^3/s^2}$. The Earth adds only 3 parts in a million, so this is $GM_\odot$. To get the mass you divide by $G = \const[6]{G}$ and find $M_\odot = 1.988\,4 \times 10^{30}\ \mathrm{kg}$. From the orbits we know the product $GM_\odot$ to ten digits. The mass we know to only five, because $G$ is so hard to measure.

Jupiter next, from its moons. Callisto, the outer large moon, has $a = 1.882\,75 \times 10^6\ \mathrm{km}$ and $T = 16.6890\ \mathrm{d}$ in the Horizons data. The law gives $GM = 1.267\,21 \times 10^{17}\ \mathrm{m^3/s^2}$, so Jupiter has $1.898\,6 \times 10^{27}\ \mathrm{kg}$, 318 times the mass of the Earth. Ganymede gives the same value to 4 parts in a million. But Io, the nearest large moon, gives a value larger by 4 parts in ten thousand. The reason is the shape of Jupiter, which turns once in 10 hours and bulges at its equator. Near the planet the bulge adds a little to the pull of a point mass, and Io feels this most. The Juno spacecraft measured the bulge through the number $J_2 = 0.014\,697$ [@iess2018]. For a moon in the plane of the equator, the bulge makes the pull larger by the fraction $\tfrac32 J_2 (R/a)^2$, with $R = 71\,492\ \mathrm{km}$ the radius of Jupiter. This is 6.3 parts in ten thousand for Io and 0.3 for Callisto. The value from Io also holds the mass of Io, 0.5 parts in ten thousand. The value from Callisto also holds the mass of Callisto and the pull of the three moons inside its orbit, 2.4 parts in ten thousand. When we take these parts away, both moons give the $GM$ of Jupiter from the Juno data to 4 parts in a million, and Jupiter without its moons has $1.898\,1 \times 10^{27}\ \mathrm{kg}$. @fig:jupiter-moons shows these parts for Io and Callisto.

::: figure fig:jupiter-moons {fig=m1-12-jupiter-moons width=1.0 alt="A chart with two groups of three rows, for Io and for Callisto, on a scale in parts in ten thousand. For Io, a bar from zero to 6.77 gives the value from the third law; an arrow takes away 6.33 for the bulge of Jupiter, and a short arrow takes away 0.47 for the mass of Io, which ends near zero. For Callisto, a bar to 2.73; an arrow takes away 0.32 for the bulge and an arrow takes away 2.39 for the moons, which ends near zero."}
Jupiter weighed with Io and with Callisto, from the Horizons data. The scale gives $4\pi^2a^3/(T^2GM_\mathrm{J}) - 1$ in parts in ten thousand, where $GM_\mathrm{J}$ is the value for Jupiter without its moons from the Juno data. Each bar is the value of the third law for one moon. The arrows take away the parts that are not the mass of Jupiter: the bulge of Jupiter, the mass of the moon itself, and for Callisto the pull of the three moons inside its orbit. For both moons the arrows end within 4 parts in a million of zero.
:::

[Binary stars]{.idx key="binary star"} let us go one step further and find both masses. Two stars go around their barycentre, and a telescope can follow both. The period and the size of the relative orbit give the sum of the masses by @eq:kepler-third-law. The sizes of the two orbits around $C$ give the ratio of the masses, because by @eq:two-body-positions they are in the ratio $m_2 : m_1$. Together the two give each mass. Most of what we know about the masses of stars comes from such pairs.

::: example ex:binary-masses (Weighing a double star)
A double star has a relative orbit with $a = 20\ \mathrm{au}$ and the period $T = \qty{50}{yr}$. The brighter star moves on an ellipse around the barycentre that is half as large as the ellipse of the fainter star. Find the two masses in units of the mass of the Sun.

<!-- phb:allow U003 a in au and T in years, so 4 pi^2/(G M_sun) is 1 -->
Measure $a$ in astronomical units and $T$ in years. For the Earth around the Sun, $a = 1$ and $T = 1$, so $4\pi^2/(GM_\odot) = 1$ in these units, and @eq:kepler-third-law reads
<!-- phb:allow U003 a in au and T in years, so 4 pi^2/(G M_sun) is 1 -->
$$ \frac{m_1 + m_2}{M_\odot} = \frac{a^3}{T^2}. $$
This gives $(m_1 + m_2)/M_\odot = 20^3/50^2 = 3.2$, so $m_1 + m_2 = 3.2\,M_\odot$. The brighter star has the smaller orbit, so it is the heavier one, with $m_1/m_2 = 2$. Then $m_1 = 2.13\,M_\odot$ and $m_2 = 1.07\,M_\odot$.
:::

::: check chk:orbit-third-law
1. Two stars of equal mass go around each other. Where is the barycentre? How do their orbits compare?
2. Pluto and its moon Charon have the mass ratio 0.12, and the distance between them is $19\,600\ \mathrm{km}$. How far from the centre of Pluto is the barycentre? The radius of Pluto is $1188\ \mathrm{km}$. Is the barycentre inside Pluto?
3. A planet has $1/1000$ of the mass of its star. By how much does its period differ from the period that the law with a fixed star predicts?
4. Why does the third law give $GM$ of a planet to many more digits than its mass $M$?
:::
