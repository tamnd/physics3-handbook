---
title: Central forces
---

A planet moves fastest where it is nearest to the Sun. You might guess that the strong pull there makes the areas equal. But put a spring in place of gravity. A spring pulls least when the body is nearest, and still the areas are equal. Kepler's second law says nothing about the size of the force. It is a statement about its direction. This section shows that the law holds for every force that points at a fixed centre. Such a force also keeps the orbit in one plane. First we fix the model that the whole chapter uses.

## The Kepler problem {#sec:kepler-problem}

::: model mod:kepler-problem (The Kepler problem)
A body of mass $m$ moves under the gravity of a body of mass $M$, which stays at rest at the origin $O$ of an inertial frame. The position of the body is $\mathbf{r}$, and its equation of motion is
$$ m\ddot{\mathbf{r}} = -\frac{GMm}{r^3}\,\mathbf{r}. $$ {#eq:kepler-force}
We make four assumptions. The central body does not move, which holds when $M \gg m$. Both bodies are points or uniform spheres, so that the force is the one of Chapter 11. No other force acts: no other planet, no drag. The body is never at the centre, so $r > 0$ at all times.
:::

The right side of @eq:kepler-force is the force $GMm/r^2$ in the direction $-\mathbf{r}/r$, toward the centre. You can test the model in three places. The data of Section 12.1 test it for the planets. Section 12.5 removes the first assumption: two bodies of any masses obey @eq:kepler-force for their separation, with $GM$ replaced by $G(M + m)$. Section 12.7 meets the drag of the air on a low satellite.

## Angular momentum is constant {#sec:angular-momentum-constant}

::: definition def:central-force (Central force)
A force on a body is a **central force** about the point $O$ if two conditions hold at each instant. It points along the line from the body to $O$, and its size depends only on the distance $r$ from $O$:
$$ \mathbf{F} = F(r)\,\hat{\mathbf{r}}. $$ {#eq:central-force}
Here $\hat{\mathbf{r}} = \mathbf{r}/r$. The radial component $F(r)$ is negative for an attraction.
:::

Gravity in the [Kepler problem]{.idx} is central, with $F(r) = -GMm/r^2$. A mass on a spring whose other end is fixed at $O$ feels the central force $F(r) = -kr$ (with the natural length of the spring set to zero). Such a force pulls straight at $O$ and cannot turn the body about it: it has no torque about $O$, because $\mathbf{r} \times \hat{\mathbf{r}} = \mathbf{0}$. Chapter 9 showed that the torque is the rate of change of the angular momentum. So the angular momentum is constant.

::: derivation der:angular-momentum-conservation (The angular momentum of a body under a central force is constant)
Take the angular momentum $\mathbf{L} = \mathbf{r} \times m\mathbf{v}$ about $O$ and differentiate it with the product rule:
$$ \frac{\mathrm{d}\mathbf{L}}{\mathrm{d}t} = \mathbf{v} \times m\mathbf{v} + \mathbf{r} \times m\dot{\mathbf{v}}. $$
The first term is zero, because the cross product of a vector with itself is zero. In the second term, $m\dot{\mathbf{v}} = F(r)\,\hat{\mathbf{r}}$ by Newton's second law and @eq:central-force, and $\mathbf{r} \times \hat{\mathbf{r}} = \mathbf{0}$. So
$$ \frac{\mathrm{d}\mathbf{L}}{\mathrm{d}t} = \mathbf{0}, $$ {#eq:l-constant}
and $\mathbf{L}$ keeps its size and its direction for all time.
:::

That $\mathbf{L}$ keeps its direction is what keeps the orbit flat. The vector $\mathbf{L} = \mathbf{r} \times m\mathbf{v}$ is at right angles to $\mathbf{r}$, so $\mathbf{r} \cdot \mathbf{L} = 0$ at each instant. With $\mathbf{L}$ fixed, this says that $\mathbf{r}$ lies at all times in one plane: the plane through $O$ at right angles to $\mathbf{L}$. The velocity lies in it too. @fig:central-force-plane shows the plane. If $\mathbf{L} = \mathbf{0}$, the velocity points along $\mathbf{r}$, and the body moves on a straight line through $O$. That is a fall or a climb, not an orbit, and we set it aside.

::: figure fig:central-force-plane {fig=m1-12-central-force-plane width=0.7 alt="A tilted plane seen in perspective, with the centre O on it. An arrow r goes from O to the body, an arrow v starts at the body along the plane, and a short arrow F points from the body back toward O. An arrow L stands up from O at right angles to the plane."}
The angular momentum $\mathbf{L}$ about the centre $O$ is fixed, so the position $\mathbf{r}$ and the velocity $\mathbf{v}$ stay in the plane through $O$ at right angles to $\mathbf{L}$. The force $\mathbf{F}$ points back along $\mathbf{r}$ and has no torque about $O$.
:::

So each planet moves in a fixed plane through the Sun, and the data agree. These planes are not all the same, but they are close. Those of the other seven planets are tilted to the plane of the Earth's orbit by 7 degrees at most (Mercury). From here on we work in the plane of the orbit, with polar coordinates $r$ and $\theta$ centred on $O$.

## The equations in polar coordinates {#sec:polar-equations}

In polar coordinates the two directions themselves move with the body. At the position with the angle $\theta$, the unit vector $\hat{\mathbf{r}} = (\cos\theta, \sin\theta)$ points away from $O$, and the unit vector $\hat{\boldsymbol\theta} = (-\sin\theta, \cos\theta)$ points the way that $\theta$ grows. As the body moves, both turn. Differentiate them with the chain rule:
$$ \dot{\hat{\mathbf{r}}} = \dot\theta\,\hat{\boldsymbol\theta}, \qquad \dot{\hat{\boldsymbol\theta}} = -\dot\theta\,\hat{\mathbf{r}}. $$
The position is $\mathbf{r} = r\,\hat{\mathbf{r}}$. One derivative gives the velocity, and a second gives the acceleration:
$$ \mathbf{v} = \dot r\,\hat{\mathbf{r}} + r\dot\theta\,\hat{\boldsymbol\theta}, $$ {#eq:polar-velocity}
<!-- phb:allow U003 the bold a is the acceleration, not the semi-major axis a of the chapter -->
$$ \mathbf{a} = \left( \ddot r - r\dot\theta^2 \right) \hat{\mathbf{r}} + \left( 2\dot r\dot\theta + r\ddot\theta \right) \hat{\boldsymbol\theta}. $$ {#eq:polar-acceleration}
The radial part of the velocity, $\dot r$, says how fast the body moves away from $O$. The transverse part, $r\dot\theta$, says how fast it moves around $O$. In the acceleration, the term $-r\dot\theta^2$ is the centripetal acceleration of Chapter 2, and the transverse part is $(1/r)\,\mathrm{d}(r^2\dot\theta)/\mathrm{d}t$, as you can check with the product rule. @fig:polar-velocity (a) draws the two parts of $\mathbf{v}$.

::: figure fig:polar-velocity {fig=m1-12-polar-velocity width=0.9 alt="Two panels. Left: an arrow r from the centre O to the body at angle theta, two short arrows at the body, the radial part and the transverse part of the velocity v, and v as the diagonal of the dashed rectangle that they make; a force arrow F points back to O. Right: a thin shaded triangle with its tip at O, sides of length r, and a small angle d theta; the far side has length r d theta."}
(a) The velocity of the body in polar coordinates: the radial part $\dot r\,\hat{\mathbf{r}}$ and the transverse part $r\dot\theta\,\hat{\boldsymbol\theta}$ add up to $\mathbf{v}$. The force $\mathbf{F}$ points toward $O$. (b) In a short time $\mathrm{d}t$ the radius turns by $\mathrm{d}\theta$ and sweeps a thin triangle with the base $r$ and the height $r\,\mathrm{d}\theta$, of area $\mathrm{d}A = \tfrac12 r^2\,\mathrm{d}\theta$.
:::

Only the transverse part of $\mathbf{v}$ enters the angular momentum, because $\hat{\mathbf{r}} \times \hat{\mathbf{r}} = \mathbf{0}$. Its size is
$$ L = m r^2 \dot\theta. $$ {#eq:l-polar}
With @eq:central-force, Newton's second law in polar coordinates reads
$$ m\left( \ddot r - r\dot\theta^2 \right) = F(r), \qquad \frac{m}{r}\,\frac{\mathrm{d}}{\mathrm{d}t}\left( r^2\dot\theta \right) = 0. $$ {#eq:polar-newton}
From the second equation you read again that $L = m r^2\dot\theta$ is constant. The law of the force enters only the first one. Sections 12.3 and 12.4 solve it for gravity.

## The law of areas {#sec:law-of-areas}

::: derivation der:kepler-second-law (Equal areas in equal times)
In the time $\mathrm{d}t$ the line from $O$ to the body turns by $\mathrm{d}\theta = \dot\theta\,\mathrm{d}t$ and sweeps the area $\mathrm{d}A = \tfrac12 r^2\,\mathrm{d}\theta$ of @fig:polar-velocity (b). So the rate at which it sweeps area is
$$ \frac{\mathrm{d}A}{\mathrm{d}t} = \frac12 r^2\dot\theta = \frac{L}{2m}. $$ {#eq:areal-velocity}
The right side is constant by @eq:l-constant. Integrate from $t_0$ to $t_1$:
$$ A(t_1) - A(t_0) = \frac{L}{2m}\,(t_1 - t_0). $$ {#eq:kepler-second}
The area swept depends only on the length of the time interval, not on where the interval starts.
:::

This is Kepler's second law, and it holds for each central force, not only for gravity. We call it the **law of areas**. @fig:law-of-areas-any-force tests it on the two forces of the opening. Under gravity the centre of force is at a focus of the ellipse. Under the spring force $-k\mathbf{r}$ the orbits are ellipses too, but the centre of force is at the centre of the ellipse. In both, sectors swept in equal times have equal areas.

::: figure fig:law-of-areas-any-force {fig=m1-12-law-of-areas-any-force width=1.0 alt="Two orbits with dots at equal steps of time. Left: an ellipse with the centre of force at a focus near the right end; two shaded slices from the focus have the same area. Right: an ellipse with the centre of force at its centre, the orbit of a body on a spring; two shaded slices from the centre also have the same area."}
The law of areas for two central forces. The dots are at equal steps of time, one sixteenth of the period, and each shaded sector spans two steps. (a) Gravity, $F \propto 1/r^2$: the centre of force is at a focus. (b) A spring, $F \propto r$: the orbit is an ellipse with the centre of force at its centre. In each panel the two sectors have equal areas.
:::

So from equal areas you learn that the force on a planet points at the Sun, and no more. How the force depends on $r$ you must learn from the first or the third law. In the home lab of Section 12.8 you see the spring case on your table. a pendulum swung in a loop sweeps equal areas about its rest point.

::: lean der:kepler-second-law
Lean checks the law of areas per unit mass: with $h = L/m = x v_y - y v_x$ and an area $A$ whose rate is $\dot A = (x v_y - y v_x)/2$, it shows $A(t_1) - A(t_0) = \tfrac12 h\,(t_1 - t_0)$ for a body that obeys @eq:kepler-force. It also shows that $h$ is constant (@der:angular-momentum-conservation). The model of Lean is a motion in the $x$-$y$ plane from the start, with $\mu = G(M + m)$ in place of $GM$ and the body never at the centre. So the step "the orbit is plane" is an assumption in Lean, and this section derives it.
:::

The law also tells you where the body hurries. Near the periapsis $r$ is small, so $\dot\theta = L/(mr^2)$ is large: the body moves fast. Near the apoapsis it moves slowly. @fig:kepler-ellipse shows sectors of equal time at three places.

::: figure fig:kepler-ellipse {fig=m1-12-kepler-ellipse width=0.8 interactive=kepler-ellipse alt="An ellipse with the attracting body at the right-hand focus. Three shaded slices start at the focus: a short wide one at the near end, one on the upper side, and a long thin one at the far end. Each slice is swept in the same time and has the same area. Dots on the ellipse at equal steps of time are far apart near the focus and close together at the far end."}
An orbit with $e = 0.6$ and the focus $F$. The dots are at every twentieth of the period. The three sectors $A_1$, $A_2$ and $A_3$ are each swept in one tenth of the period, and their areas are equal: short and wide near the focus, long and thin far away. On the web page the body moves on the ellipse at the speed of the law of areas, and the swept area grows behind it.
:::

At the two ends of the major axis, the periapsis and the apoapsis, the velocity is at right angles to the radius, as @fig:apsides shows. There $\dot r = 0$, and the size of $\mathbf{L}$ is $m$ times the distance times the speed. So
$$ r_p v_p = r_a v_a. $$ {#eq:apsides}
At the periapsis the body is faster by the factor $r_a/r_p = (1 + e)/(1 - e)$.

::: figure fig:apsides {fig=m1-12-apsides width=0.75 alt="An ellipse with the attracting body at the right focus. At the nearest point, on the right, a long arrow v_p points straight up; at the farthest point, on the left, a short arrow v_a points straight down. Dashed lines from the focus mark the distances r_p and r_a, at right angles to the arrows."}
An orbit with $e = 0.4$. At the periapsis and at the apoapsis the velocity is at right angles to the radius from the focus $F$, so $L = m r_p v_p = m r_a v_a$. The arrows have the lengths of the speeds.
:::

Take the Earth, with $e = 0.0167$. It moves 3.4 percent faster at perihelion, in early January, than at aphelion, in early July. You can find this small difference in a calendar, because it changes the length of the seasons.

::: estimate est:seasons (Why the northern summer is longer than the winter)
The two equinoxes cut the Earth's year in two halves by a line through the Sun. The northern spring and summer last from the March equinox to the September equinox. Estimate how much longer this half is than the other one. Use $e = 0.0167$ and $T = 365.26\ \mathrm{d}$; the major axis of the Earth's orbit makes the angle $\psi = 13^\circ$ with the line of the solstices.

A line through the centre of the ellipse would cut it into two equal areas. But the line of the equinoxes goes through the focus, at the distance $ae$ from the centre. It is shifted from the parallel line through the centre by $ae\cos\psi$. Between the two lines lies a strip about $2b$ long, with an area of about $2abe\cos\psi$. One half of the orbit gains this area and the other half loses it, so the areas of the halves differ by $4abe\cos\psi$. By the law of areas, time is proportional to area, and the whole orbit, of area $\pi ab$, takes $T$. So the halves differ in time by
$$ \Delta t \approx \frac{4e\cos\psi}{\pi}\,T, $$
which is $4 \times 0.0167 \times 0.974 \times 365.26\ \mathrm{d}/\pi = 7.6\ \mathrm{d}$. The aphelion is in the northern summer, where the Earth moves slowly, so that half is the longer one. In 2025 the March equinox to the September equinox took 186.39 d, and the September equinox to the next March equinox took 178.85 d: a difference of 7.54 d.
:::

::: check chk:central-forces
1. Which of these forces are central about the point $O$? (a) The pull of the Sun on a comet, with $O$ at the Sun. (b) The tension in a string that holds a puck on a circle on a smooth table, with $O$ at the pin. (c) The weight of a thrown ball, with $O$ at the point of launch.
2. Comet Halley passes its perihelion at 0.575 au with the speed 55.1 km/s. Its aphelion is at 35.3 au. Find its speed there.
3. A body with no force on it moves on a straight line at constant speed. Show that its radius from any fixed point sweeps equal areas in equal times.
4. A satellite has $r_p = 6700\ \mathrm{km}$ and $r_a = 7100\ \mathrm{km}$. By how many percent is it faster at the periapsis than at the apoapsis?
:::
