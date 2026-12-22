---
title: Hyperbolic orbits in a Coulomb field
---

Rutherford's idea turns the scattering of an alpha particle into a problem of mechanics. A point charge moves past a fixed point charge, and the force falls as the inverse square of the distance. Newton solved the same problem for a comet that passes the Sun, and M1 solves it in @sec:orbit-shape. The one change is the sign of the force: the nucleus pushes the alpha particle away. This section finds the orbit, the angle through which it turns, and how close the alpha particle comes to the nucleus.

## The force and what it keeps

Section 2 asks for one large push, so follow a single particle past a single nucleus. Let a nucleus of charge $+Ze$ sit at rest at the origin. An alpha particle, or any particle of charge $+ze$ and mass $m$, comes in from far away. It has the speed $v_0$ and the kinetic energy $K = \frac{1}{2}mv_0^2$. Far from the nucleus it moves on a straight line that passes the origin at the distance $b$, the impact parameter, @fig:rth-orbit-geometry. At the distance $r$ the nucleus pushes it away with the force

$$
F = \frac{zZe^2}{4\pi\varepsilon_0}\,\frac{1}{r^2}.
$$ {#eq:rth-coulomb}

The force is central and depends only on $r$, so the particle keeps its energy and its angular momentum about the nucleus. Far away the angular momentum is $L = mv_0b$, and the energy is all kinetic.

One length sets the scale of every orbit. A particle that heads straight at the nucleus, with $b = 0$, slows down and stops where its potential energy equals $K$. It stops at the distance $d$ with

$$
K = \frac{zZe^2}{4\pi\varepsilon_0 d}, \qquad d = \frac{zZe^2}{4\pi\varepsilon_0 K}.
$$ {#eq:rth-closest}

This is the **distance of closest approach**: the nearest that a particle of kinetic energy $K$ can come to a point charge. A particle with $b > 0$ keeps part of its energy as motion across the line, so it stays farther away.

::: example ex:rth-closest (How close does an alpha particle come?)
Find the distance of closest approach of an alpha particle of $\qty{7.7}{MeV}$ to a nucleus of gold, $Z = 79$, and to a nucleus of aluminium, $Z = 13$.

With $e^2/(4\pi\varepsilon_0) = \qty{1.440}{MeV.fm}$ and $z = 2$, @eq:rth-closest gives $d = 2 \times 79 \times \qty{1.440}{MeV.fm}/\qty{7.7}{MeV} = \qty{29.55}{fm}$ for gold. For aluminium it gives $\qty{4.86}{fm}$, six times closer, because the charge is six times smaller. Both distances are about $10^{-4}$ of the size of an atom, and the force at these distances is enormous. Section 6 shows that the aluminium nucleus is not much smaller than $\qty{4.86}{fm}$, so there the alpha particle almost touches it.
:::

## The orbit

M1 finds the shape of an orbit with the Binet equation (@eq:binet, @der:binet-equation). Write the orbit as $r(\varphi)$, with the polar angle $\varphi$ around the nucleus, and set $u = 1/r$. For a central force of size $F$ that points outwards, the equation reads $\mathrm{d}^2u/\mathrm{d}\varphi^2 + u = -mF/(L^2u^2)$. For gravity the force points inwards, and the right side is the positive constant $GMm^2/L^2$. For the push of the nucleus it is a negative constant.

::: derivation der:rth-orbit (The orbit of a charge pushed by a fixed charge)
Put @eq:rth-coulomb, with $1/r^2 = u^2$, into the Binet equation. With $L^2 = m^2v_0^2b^2 = 2mKb^2$ and @eq:rth-closest, the right side is $-mzZe^2/(4\pi\varepsilon_0L^2) = -Kd\,m/L^2 = -d/(2b^2)$:

$$
\frac{\mathrm{d}^2u}{\mathrm{d}\varphi^2} + u = -\frac{d}{2b^2}.
$$ {#eq:rth-binet}

This is the equation of @eq:binet with the sign of the constant turned. Its solutions are a cosine plus the constant. Measure $\varphi$ from the point of closest approach, where $u$ is largest. Then

$$
u = \frac{1}{p}\left(e\cos\varphi - 1\right), \qquad p = \frac{2b^2}{d},
$$ {#eq:rth-orbit}

with a constant $e$ still to be found. The orbit exists only where $u > 0$, that is where $e\cos\varphi > 1$. So $e > 1$, and the orbit is one branch of a hyperbola with the eccentricity $e$. The nucleus is at the focus outside the branch, so the branch bends away from it.

Far away, $u = 0$, at the two angles $\pm\varphi_\infty$ with $\cos\varphi_\infty = 1/e$. There the particle moves on a straight line at the distance $b$ from the origin. Along a straight line, $u$ is $1/b$ times the sine of the angle between the line and the radius, so $|\mathrm{d}u/\mathrm{d}\varphi| = 1/b$ where $u = 0$. From @eq:rth-orbit, $|\mathrm{d}u/\mathrm{d}\varphi| = (e/p)\sin\varphi_\infty = \sqrt{e^2 - 1}/p$ there. Setting the two equal gives $\sqrt{e^2 - 1} = p/b = 2b/d$:

$$
e^2 = 1 + \left(\frac{2b}{d}\right)^2.
$$ {#eq:rth-eccentricity}

This is @eq:eccentricity-energy of M1 for this force, with the energy $K$ and $L^2 = 2mKb^2$.
:::

The particle comes in along the line at $-\varphi_\infty$ and leaves along the line at $+\varphi_\infty$, @fig:rth-orbit-geometry. The angle between the two lines, seen from the nucleus, is $2\varphi_\infty$. The particle moved inwards along the first line and moves outwards along the second. So its direction has turned through the angle

$$
\theta = \pi - 2\varphi_\infty.
$$ {#eq:rth-angle-asymptote}

::: figure fig:rth-orbit-geometry {fig=q1-06-orbit-geometry width=1 alt="A scheme of one curved path that comes in from the left along a horizontal line, bends around a dot labelled nucleus, and leaves upwards to the right. Two dashed straight lines, the asymptotes, extend the incoming and outgoing parts and cross at a point to the left of the nucleus. The distance from the nucleus to the incoming line is marked b. The angle between the incoming direction and the outgoing direction is marked theta. A dotted line from the nucleus to the nearest point of the path passes through the crossing point and is marked r min. The angle between this line and the outgoing asymptote, at the crossing point, is marked phi infinity."}
The geometry of one orbit. The nucleus sits at the focus of the hyperbola, outside the branch. The particle comes in on a line at the distance $b$ from the nucleus and leaves on the other asymptote, turned through $\theta$. It comes nearest to the nucleus, at $r_\mathrm{min}$, on the axis of symmetry.
:::

Now $\theta/2 = \pi/2 - \varphi_\infty$, so $\cot(\theta/2) = \tan\varphi_\infty = \sqrt{e^2 - 1}$. With @eq:rth-eccentricity, this gives the link between the impact parameter and the angle.

::: theorem thm:rth-impact (Impact parameter and angle) {lean="none: the trigonometry after der:rth-orbit is a target of the Lean list of Q1 that is not written yet"}
A point charge $ze$ of kinetic energy $K$ passes a fixed point charge $Ze$ of the same sign, with the impact parameter $b$. If the Coulomb force is the only force, it is turned through the angle $\theta$ with
$$
b = \frac{d}{2}\cot\frac{\theta}{2}, \qquad d = \frac{zZe^2}{4\pi\varepsilon_0 K}.
$$ {#eq:rth-impact}
The orbit is a hyperbola of eccentricity $e = 1/\sin(\theta/2)$.
:::

A small impact parameter gives a large angle, @fig:rth-b-theta. A head-on particle, $b = 0$, comes straight back, $\theta = 180°$. A particle with $b = d/2$ is turned through $90°$. A particle that passes far away is turned through a small angle, $\theta \approx d/b$, but never through zero, because the force reaches to any distance. Double the energy, and $d$ halves. Then every impact parameter must also halve to give the same angle.

::: figure fig:rth-orbits {fig=q1-06-orbits width=1 interactive=orbit-impact alt="A plot in the plane with both axes in units of d, from minus 6 to 4 across and from 0 to 6 up. A dot at the origin is the nucleus. Seven paths come in from the left along horizontal lines at the heights 0.1, 0.25, 0.5, 1, 1.5, 2.5 and 4. The lowest path turns back almost along itself, never closer than about d to the nucleus. The path at 0.5 leaves straight upwards, turned through 90 degrees. The higher paths are bent less and less, and the path at 4 leaves almost horizontally. A dashed circle of radius d around the nucleus touches none of the paths."}
Orbits of alpha particles of one energy near a fixed nucleus, for seven impact parameters, @eq:rth-orbit. Lengths are in units of $d$, the distance of closest approach. Small impact parameters give large angles, and no orbit enters the dashed circle of radius $d$.
:::

::: figure fig:rth-b-theta {fig=q1-06-b-theta width=0.8 alt="A plot of the impact parameter b over d, from 0 to 4, against the angle theta, from 0 to 180 degrees. A curve comes down steeply from the top left, passes through 1.87 at 30 degrees and 0.5 at 90 degrees, marked by a dot with dotted lines to both axes, and reaches 0 at 180 degrees."}
The impact parameter against the angle of turn, @eq:rth-impact, in units of the distance of closest approach. The dot marks $90°$ at $b = d/2$.
:::

## How close it comes

The particle is nearest to the nucleus at $\varphi = 0$, on the axis of the hyperbola. There @eq:rth-orbit gives $r_\mathrm{min} = p/(e - 1)$. Since $p = (d/2)(e^2 - 1)$ by @eq:rth-eccentricity, this is

$$
r_\mathrm{min} = \frac{d}{2}\left(1 + e\right) = \frac{d}{2}\left(1 + \frac{1}{\sin(\theta/2)}\right).
$$ {#eq:rth-rmin}

At $180°$ this is $d$, as it must be, and at $90°$ it is $1.207d$. Does a particle that comes back hit the nucleus? No particle comes nearer than $d$, and the force turns it back before it arrives. A large angle does not mean a hit.

::: example ex:rth-b90 (The impact parameter for 90°)
An alpha particle of $\qty{7.7}{MeV}$ is turned through $90°$ by a gold nucleus. Find its impact parameter and its closest distance to the nucleus.

With $\cot 45° = 1$, @eq:rth-impact gives $b = d/2 = \qty{14.77}{fm}$, half of the $\qty{29.55}{fm}$ of @ex:rth-closest. By @eq:rth-rmin, $r_\mathrm{min} = (d/2)(1 + \sqrt{2}) = \qty{35.67}{fm}$. The impact parameter is 11 000 times smaller than the radius of the atom. An alpha particle of $\qty{5.0}{MeV}$ needs $b = \qty{22.75}{fm}$, and it comes no nearer than $\qty{54.93}{fm}$.
:::

## The recoil of the nucleus

The nucleus is not fixed. It is heavy but not infinitely heavy, and it recoils. M1 handles two bodies with the relative position and the reduced mass $\mu = mM/(m + M)$ (@eq:reduced-mass, @sec:centre-of-mass-frame). The relative position moves like one body of mass $\mu$ around a fixed centre, under the same force. So the orbit of this section holds for the relative position. In it, $K$ is replaced by the kinetic energy in the centre-of-mass frame, $\frac{1}{2}\mu v_0^2 = KM/(m + M)$, and the distance of closest approach becomes

$$
d_\mathrm{cm} = d\left(1 + \frac{m}{M}\right).
$$ {#eq:rth-recoil-d}

The angle $\theta$ of @eq:rth-impact is now the angle in the centre-of-mass frame. In the lab the velocity of the centre of mass is added. The angle $\theta_\mathrm{lab}$ of the alpha particle in the lab follows from $\tan\theta_\mathrm{lab} = \sin\theta/(\cos\theta + m/M)$, which @exr:rth-al-recoil derives.

For gold, $m/M = 0.0203$. The distance of closest approach grows from $\qty{29.55}{fm}$ to $\qty{30.15}{fm}$, and an angle of $90°$ in the centre-of-mass frame is $88.8°$ in the lab. The corrections are about 2 percent, so this chapter treats a gold nucleus as fixed. For aluminium, $m/M = 0.148$, and the corrections are no longer small.

## When the orbit holds

@thm:rth-impact rests on four conditions. Both bodies must act as point charges, so the particle must stay outside the nucleus; @eq:rth-rmin checks this. The Coulomb force must be the only force: a nucleus also pulls with a strong force of short range, which Section 6 meets. The nucleus is held at rest, or the centre-of-mass frame is used. And the speed is small, so Newton's mechanics holds. For gold and alpha particles of $\qty{7.7}{MeV}$ all four hold. Section 4 adds two more conditions, which come from the electrons and from the foil.

::: check chk:rth-orbits
1. Find the distance of closest approach of a proton of $\qty{5.0}{MeV}$ to a gold nucleus.
2. An alpha particle is turned through $60°$. Find its impact parameter and its closest distance in units of $d$.
3. Why can an alpha particle come straight back from a nucleus without touching it?
:::
