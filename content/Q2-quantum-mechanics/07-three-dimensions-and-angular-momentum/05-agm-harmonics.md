---
title: The spherical harmonics
---

The names $\lvert l, m_l\rangle$ are complete, but you cannot see a name. Where do you find a particle in the state $\lvert 2, 1\rangle$? In the last section the three functions with $l = 1$ came out as sines and cosines. Here we go on to $l = 2$ and turn the formulas into pictures. It pays to look at them slowly. The same few functions give the shapes of atoms and the turning of molecules. They even describe how the sun trembles and how the Earth differs from a ball.

## The first nine

We ask only for the direction now, and not for the distance. A function of the two angles with a sharp $L^2$ and a sharp $L_z$ is written $Y_l^{m_l}(\theta, \phi)$. These functions are called the *spherical harmonics*. Their squares, added up over all directions, give 1:
$$ \int_0^{2\pi}\!\!\int_0^{\pi} \bigl|Y_l^{m_l}\bigr|^2\,\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\phi = 1 . $$ {#eq:agm-harmonic-norm}
So $|Y|^2$ is a probability per solid angle. If all directions were equally likely, it would be $1/4\pi = 0.080$ everywhere.

To find them, start with the top function of @eq:agm-top-function and go down with $\hat{L}_-$. @tbl:agm-harmonics holds the result for $l = 0$, 1 and 2.

| $l$ | $m_l$ | $Y_l^{m_l}$ | Largest | Zero |
| --- | --- | --- | --- | --- |
| 0 | 0 | $\sqrt{1/4\pi}$ | same everywhere | nowhere |
| 1 | 0 | $\sqrt{3/4\pi}\,\cos\theta$ | poles | equator |
| 1 | $\pm 1$ | $\mp\sqrt{3/8\pi}\,\sin\theta\,e^{\pm i\phi}$ | equator | poles |
| 2 | 0 | $\sqrt{5/16\pi}\,(3\cos^2\theta - 1)$ | poles | $54.7°$ and $125.3°$ |
| 2 | $\pm 1$ | $\mp\sqrt{15/8\pi}\,\sin\theta\cos\theta\,e^{\pm i\phi}$ | $45°$ and $135°$ | poles, equator |
| 2 | $\pm 2$ | $\sqrt{15/32\pi}\,\sin^2\theta\,e^{\pm 2i\phi}$ | equator | poles |

: The first nine spherical harmonics. {#tbl:agm-harmonics}

Each function is a product. One factor depends on $\theta$ only, and the other one is the wave $e^{im_l\phi}$ around the axis. The square of this wave is 1. So $|Y|^2$ does not depend on $\phi$ at all, and every picture in @fig:agm-harmonics looks the same all around the axis.

::: figure fig:agm-harmonics {fig=q2-07-harmonics width=1 interactive=agm-harmonics}
The nine functions of @tbl:agm-harmonics on a ball. The darker a place, the more likely it is that you find the particle in this direction. The axis $z$ points up and a little towards you. In the moving figure, choose $l$ and $m_l$, tip the ball, and let time run. The colours show the sign of the real part, and you see the wave go around.
:::

Look at the two pictures for $m_l = 1$ and $m_l = -1$. They are equal, although in one state the particle turns to the left and in the other to the right. The probability does not show the difference. You have met this before: the waves $e^{ikx}$ and $e^{-ikx}$ have the same flat density, and their momenta are opposite (@sec:wfn-momentum). The turning sits in the phase. When time goes on, the wave $e^{i(m_l\phi - Et/\hbar)}$ runs around the axis, and the density stays where it is.

## Balls and shapes

Books show these functions in two ways. A ball with shading is one. The other one is a shape. For each direction, draw a line from the centre, with a length equal to the density. The ends of all these lines make a surface. @fig:agm-shapes shows one state in three pictures.

::: figure fig:agm-shapes {fig=q2-07-shapes width=1}
Three pictures of the state $\lvert 2, 0\rangle$. (a) The density $|Y|^2$ against the angle $\theta$. The dashed line is $1/4\pi$. (b) The same as shading on a ball. (c) The same as a shape, cut through the axis $z$. The red line has the length $|Y|^2$ in its direction.
:::

The shape has two large lobes along the axis and a small ring around the waist. It is easy to read it in a wrong way. The surface is not a wall, and the particle does not sit on it. The shape says nothing about distance. It is a graph that is wrapped around a point. A long lobe means "often in this direction", and nothing more.

::: example ex:agm-cones (How often near the axis?)
Someone looks for a particle in all directions that are less than $45°$ from the axis $z$, above or below. How often is it there, if $l = 1$?

*The state $\lvert 1, 0\rangle$.* The two cones are equal, so take one of them twice:
$$ P = 2 \cdot 2\pi \cdot \frac{3}{4\pi}\int_0^{45°} \cos^2\theta\,\sin\theta\,\mathrm{d}\theta = 1 - \cos^3 45° = 0.646 . $$

*The states $\lvert 1, \pm 1\rangle$.* Now $\sin^2\theta$ stands in the place of $2\cos^2\theta$. With $\sin^2\theta = 1 - \cos^2\theta$ the integral gives
$$ P = 1 - \tfrac32\cos 45° + \tfrac12\cos^3 45° = 0.116 . $$

*All directions equal.* The two cones hold the part $1 - \cos 45° = 0.293$ of all directions.

*Compare.* The state $\lvert 1, 0\rangle$ is found there twice as often as chance would have it, and the other two much more rarely. Add up the three states: $0.646 + 2 \times 0.116 = 0.878$, which is $3 \times 0.293$. On average over the three, no direction is preferred. Section 8 shows that this is no accident.
:::

## Does it fit the arrow?

In @fig:agm-tilt the state on the top rung was an arrow that points almost along $z$. A particle whose angular momentum points up runs around in a flat path. So you expect to find it near the equator, and there it is: $\sin^{2l}\theta$ is large only near $90°$. The larger $l$, the narrower the belt.

For $m_l = 0$ the arrow lies flat. A particle with a flat arrow runs over the poles. But in which plane? The component $L_x$ is not sharp, so all these planes take part. Where do all the circles over the poles meet? At the poles. This is why $\lvert 1, 0\rangle$ and $\lvert 2, 0\rangle$ are strong there. It also answers a question that many people ask. In the state $\lvert 1, 0\rangle$ the particle is not at rest. It has the full angular momentum $\sqrt2\,\hbar$, and only one component of it is zero.

So far the picture of the arrow helps. It fails when you ask it for more. It has no lines where the particle is never found, and the real density has. At $54.7°$ from the axis nobody ever finds a particle in the state $\lvert 2, 0\rangle$. Such lines come from waves that cancel, and no arrow can tell you about them.

## Lines of zero, and what a mirror does

The lines where a function is zero are its nodes. Take the real part of $Y_l^{m_l}$, as you would for a wave on a pond. The factor $\cos m_l\phi$ is zero on $|m_l|$ circles that run through both poles. The factor with $\theta$ is zero on $l - |m_l|$ circles around the axis. Together there are always $l$ of them, @fig:agm-nodes.

::: figure fig:agm-nodes {fig=q2-07-nodes width=1}
The real part of the functions with $l = 3$. In the red parts it is positive, and in the white parts negative. Each ball has three circles where it changes its sign. From left to right one more of them runs through the poles.
:::

This is the rule of the box once more. There, each new level had one more node, and more nodes meant shorter waves and more kinetic energy (@fig:sst-box-levels). Here $l$ counts the nodes on the ball, and the energy of turning grows as $l(l + 1)$. It does not matter how the $l$ circles are divided. So all $2l + 1$ states have the same $L^2$.

Now go from any point straight through the centre to the point on the other side. What happens to the function? The angle $\theta$ becomes $180° - \theta$, and $\phi$ grows by $180°$. In the old coordinates $x$, $y$ and $z$ all change their signs.

::: derivation der:agm-parity (The sign on the other side)
The top function is $(x + iy)^l$, divided by $r^l$. It has $l$ factors, and each of them changes its sign. So the function gets the factor $(-1)^l$. By @eq:agm-components the operator $\hat{L}_-$ takes one coordinate away and puts another one in its place. The number of factors stays $l$. So all functions of the column behave in the same way:
$$ Y_l^{m_l}(180° - \theta,\; \phi + 180°) = (-1)^l\;Y_l^{m_l}(\theta, \phi) . $$ {#eq:agm-parity}
:::

You know this as parity (@sec:sst-shape). For even $l$ the two sides have the same sign, and for odd $l$ opposite signs, @fig:agm-parity. The density is the same on both sides in any case. The sign becomes important as soon as light comes in (@sec:agm-molecule).

::: figure fig:agm-parity {fig=q2-07-parity width=1}
Cuts through the axis $z$ for three states with $m_l = 0$. The length of the line in each direction is $|Y|$, and the signs are those of $Y$. Go from one lobe through the centre to the other side. (a) $l = 1$: the sign changes. (b) $l = 2$: it stays. (c) $l = 3$: it changes.
:::

## Any function on a ball

The functions have one more use. Each of them belongs to its own pair of values of two Hermitian operators. So any two of them are orthogonal (@der:brk-orthogonal), and every function of the direction is a sum of them. The squares of the coefficients are the chances to measure the values, as always.

::: example ex:agm-cos-square (Two values in one state)
A state has the wave function $\psi \propto \cos^2\theta$. Which values of $L^2$ can a measurement give, and how often?

*Split.* From @tbl:agm-harmonics $3\cos^2\theta - 1$ belongs to $l = 2$. So write $\cos^2\theta = \frac13 + \frac13(3\cos^2\theta - 1)$. The first part has $l = 0$.

*Weights.* Express both parts with the table: $\frac13 = \frac13\sqrt{4\pi}\;Y_0^0$, and $\frac13(3\cos^2\theta - 1) = \frac13\sqrt{16\pi/5}\;Y_2^0$. The squares of the two factors are $4\pi/9$ and $16\pi/45$. Their ratio is 5 to 4.

*Result.* In $\frac59$ of all cases $L^2$ is zero, and in $\frac49$ it is $6\hbar^2$. The mean is $\frac{8}{3}\hbar^2$. The component $L_z$ is zero every time. The value $l = 1$ never comes, because $\cos^2\theta$ has the same sign on both sides of the centre.
:::

This works for things that have nothing to do with quantum physics. The height of the ground above the sea is a function on a ball. So is the faint radio glow of the sky. Both are written as sums of these functions, up to an $l$ of some thousands. A large $l$ means fine details, about $180°/l$ from one hill to the next valley.

::: check chk:agm-harmonics
1. How many circles of zero has the real part of $Y_5^2$, and how many of them run through the poles? Which sign has the function on the other side of the centre?
2. Two states with $l = 1$ have the same density. One has $m_l = 1$, and the other one $m_l = -1$. Name a measurement that tells them apart.
3. In which directions is the density of $\lvert 2, 1\rangle$ largest? How does the vector picture explain that it is zero at the poles?
:::
