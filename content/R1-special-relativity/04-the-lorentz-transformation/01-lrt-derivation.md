---
title: Linear maps that keep light
---

Why look for one transformation when Chapters 2 and 3 already give three rules? Each rule answers one question about clocks or rods. A transformation answers every such question at once. It takes the place and time of any event in one frame and gives its place and time in another. The Galilean transformation of Chapter 1 does this job, but its last line, $t' = t$, contradicts the lag of moving clocks. This section finds the transformation that replaces it.

## Two frames and one event

Take the two frames of @fig:gal-frames. The frame $S$ is the ground. The frame $S'$ is a train or a rocket that moves along the $x$ axis of $S$ at the constant speed $v$. The axes are parallel, and the two origins pass each other when the clocks at both read zero. Each frame has its own lattice of rulers and clocks, set by Einstein's rule of @sec:pst-synchronising. An event, such as a flash of a lamp, has the coordinates $(x, y, z, t)$ in $S$ and $(x', y', z', t')$ in $S'$ (@fig:lrt-two-frames). We want the rule that gives the second set from the first.

::: figure fig:lrt-two-frames {fig=r1-04-two-frames width=1 interactive=lrt-boost}
One event in two frames. The frame $S'$ moves along the $x$ axis of $S$ at $v = 0.6c$, and the origins met at the time zero. A lamp flashes at the place $x$ and the time $t$ of the rulers and clocks of $S$. The rulers and clocks of $S'$ give it the place $x'$ and the time $t'$. The two sets of numbers are linked by the Lorentz transformation.
:::

## Why the map is linear

The first demand comes from the law of inertia. A body free of forces moves in a straight line at a constant speed in $S$. By the first postulate $S'$ is an inertial frame too, so the same body moves in a straight line at a constant speed in $S'$. The rule must therefore carry uniform motions into uniform motions.

The second demand is that no place and no moment is special. Two events a metre and a microsecond apart in $S$ must have the same separation in $S'$, wherever and whenever they happen. So the differences of the coordinates in $S'$ depend only on the differences in $S$. A map with both properties is linear, as math3:A1 shows. Since the origins meet at the time zero, the event $x = t = 0$ has $x' = t' = 0$, and the map has no constant terms. Along the motion it takes the form

$$
x' = Ax + Bt, \qquad t' = Cx + Dt ,
$$

with four numbers $A$, $B$, $C$ and $D$ that may depend on $v$.

The directions across the motion are settled already. The brush argument of @sec:pst-light-clock showed that a rod across the motion has the same length in both frames, and @sec:tdl-length-contraction used it again. So $y' = y$ and $z' = z$. Only $x$ and $t$ can mix.

## Three conditions fix the four numbers

Three conditions fix the four numbers (@fig:lrt-steps). One concerns the motion of the origin, one comes from the principle of relativity, and one comes from light.

::: figure fig:lrt-steps {fig=r1-04-steps width=1}
The three conditions of the derivation. (a) The origin of $S'$, where $x' = 0$, moves along $S$ at $x = vt$. (b) The origin of $S$, where $x = 0$, moves along $S'$ at $x' = -vt'$. By the principle of relativity the rule back from $S'$ to $S$ has the same form as the rule from $S$ to $S'$. (c) A flash at the common origin at the time zero sends light along $x$. Its front is at $x = ct$ in $S$ and at $x' = ct'$ in $S'$, by the second postulate.
:::

::: derivation der:lrt-boost (The Lorentz transformation from three conditions)
*The origin of $S'$.* The point $x' = 0$ moves in $S$ at $x = vt$. Put $x = vt$ into $x' = Ax + Bt$, and the result must be zero for every $t$: $Avt + Bt = 0$, so $B = -Av$. The first line becomes

$$
x' = A(x - vt) .
$$

*The principle of relativity.* For $S'$ the frame $S$ moves at $-v$. The rule from $S'$ back to $S$ is a law of the same kind. So by the first postulate it has the same form, with $v$ replaced by $-v$:

$$
x = A(x' + vt') .
$$

The factor is the same $A$. It could depend on the speed, but not on the direction of the motion. Turn both frames half round, so that both $x$ axes point the other way. Then $S'$ moves at $-v$ along the new axis of $S$, and the same physics must give the same factor. So $A(-v) = A(v)$.

*Solve for $t'$.* The second equation gives $vt' = x/A - x'$. Put in $x' = A(x - vt)$:

$$
vt' = \frac{x}{A} - Ax + Avt , \qquad t' = A\left[t - \left(1 - \frac{1}{A^2}\right)\frac{x}{v}\right] .
$$

*Light.* Let a flash leave the common origin at the time zero and run along $+x$. In $S$ its front is at $x = ct$. By the second postulate its front is at $x' = ct'$ in $S'$. Put these into the two equations for $x'$ and $x$:

$$
ct' = A(c - v)\,t , \qquad ct = A(c + v)\,t' .
$$

Multiply the two equations and divide by $tt'$, which is not zero after the flash. Then $c^2 = A^2(c^2 - v^2)$, so

$$
A^2 = \frac{1}{1 - v^2/c^2} .
$$

At $v = 0$ the frames are the same and $A = 1$, so the root is positive and $A = \gamma$, the Lorentz factor of @eq:pst-gamma. Last, $1 - 1/\gamma^2 = v^2/c^2$, and the bracket for $t'$ becomes $t - vx/c^2$.
:::

The four lines of the result belong together.

::: definition def:lrt-boost (The Lorentz transformation)
Let the frame $S'$ move along the $x$ axis of $S$ at the speed $v$. Let the axes be parallel, and let the origins meet at the time zero. An event with the coordinates $(x, y, z, t)$ in $S$ has the coordinates

$$
x' = \gamma\,(x - vt), \qquad y' = y, \qquad z' = z, \qquad t' = \gamma\left(t - \frac{vx}{c^2}\right)
$$ {#eq:lrt-boost}

in $S'$, with $\gamma = 1/\sqrt{1 - v^2/c^2}$. This is the **Lorentz transformation** from $S$ to $S'$.
:::

A transformation between two frames with parallel axes, one moving along an axis of the other, is called a boost. Turns of the axes and shifts of the origin give more general Lorentz transformations, and Chapter 7 meets them.

The time $t'$ depends on $x$ as well as on $t$. Two events at one time $t$ in $S$, but at different places, have different times in $S'$. That is the relativity of simultaneity of @sec:pst-simultaneity, now written into the transformation. The factor $\gamma$ in the first line holds the contraction of rods and the dilation of clocks, as @sec:lrt-consequences shows.

## The inverse and the slow limit

The rule back from $S'$ to $S$ comes out of the derivation too. The second condition gave $x = \gamma(x' + vt')$. Swap the roles of the frames, and the same algebra gives the time:

$$
x = \gamma\,(x' + vt'), \qquad y = y', \qquad z = z', \qquad t = \gamma\left(t' + \frac{vx'}{c^2}\right) .
$$ {#eq:lrt-inverse}

It is @eq:lrt-boost with $v$ replaced by $-v$, as the principle of relativity demands. @sec:lrt-matrix checks it with matrices.

At everyday speeds the transformation must give back the Galilean one, since that rule worked for three centuries. For $v$ small next to $c$, $\gamma$ is 1 to within $v^2/2c^2$ (@eq:pst-gamma-small), and the first line is $x' = x - vt$. The time line is $t' = t - vx/c^2$. For a car at \qty{30}{m/s} and an event \qty{1000}{km} away, the last term is $30 \times 10^6/(2.998 \times 10^8)^2 = \qty{3.3e-10}{s}$. No clock of Galileo's or Newton's time could see a third of a nanosecond, so $t' = t$ looked exact.

## The coordinates of a flash

A worked example shows the transformation at work and gives a check on it.

::: example ex:lrt-flash (A flash seen from a passing rocket)
*Problem.* A rocket passes the Earth at $0.6c$, and the clocks of the Earth and of the rocket both read zero as it passes. A lamp on the ground, \qty{1.20}{km} ahead along the path of the rocket, flashes at \qty{10.0}{\micro s} by the clocks of the Earth. Where and when does the flash happen for the rocket?

*Solution.* Take $S$ to be the Earth and $S'$ the rocket, with $x = \qty{1200}{m}$ and $t = \qty{10.0}{\micro s}$. At $0.6c$, $\gamma = 1.25$. Light covers \qty{299.79}{m} in a microsecond, so $vt = 0.6 \times 299.79 \times 10.0 = \qty{1798.7}{m}$ and $vx/c^2 = 0.6 \times 1200/299.79 = \qty{2.40}{\micro s}$. Then @eq:lrt-boost gives

$$
x' = 1.25\,(1200 - 1798.7) = \qty{-748}{m} , \qquad t' = 1.25\,(10.0 - 2.40) = \qty{9.50}{\micro s} .
$$

For the rocket the flash happens \qty{748}{m} behind it, at \qty{9.50}{\micro s} by its clocks (@fig:lrt-flash).

*Check.* By the time of the flash the rocket has gone \qty{1799}{m} in $S$, past the lamp at \qty{1200}{m}. So the flash is behind the rocket in both frames. In the frame of the rocket the Earth has gone $0.6 \times 299.79 \times 9.498 = \qty{1708}{m}$ backward at the time of the flash. The lamp, \qty{1200}{m} from the Earth at rest, is $1200/1.25 = \qty{960}{m}$ from it in this frame, by length contraction. And $-1708 + 960 = \qty{-748}{m}$, as found.
:::

::: figure fig:lrt-flash {fig=r1-04-flash width=1}
The flash of @ex:lrt-flash in two frames, each at the moment of the flash. (a) The frame of the Earth at \qty{10.0}{\micro s}. The lamp is \qty{1200}{m} from the Earth, and the rocket has moved on to \qty{1799}{m}. (b) The frame of the rocket at \qty{9.50}{\micro s}. The rocket is at its origin, and the Earth has moved back to \qty{-1708}{m}. The lamp, \qty{960}{m} from the Earth in this frame, flashes at \qty{-748}{m}.
:::

## One quantity that both frames agree on

The two frames give different places and different times. One combination of them comes out the same. Take the flash: in $S$, $ct = \qty{2998}{m}$ and $x = \qty{1200}{m}$, and in $S'$, $ct' = \qty{2847}{m}$ and $x' = \qty{-748}{m}$. Then

$$
c^2t^2 - x^2 = 2998^2 - 1200^2 = \qty{7.55e6}{m^2} , \qquad c^2t'^2 - x'^2 = 2847^2 - 748^2 = \qty{7.55e6}{m^2} .
$$

This holds for every event, as a short calculation shows.

::: derivation der:lrt-invariant (The quantity $c^2t^2 - x^2$ is the same in both frames)
Write $\beta = v/c$. Multiply the time line of @eq:lrt-boost by $c$: $ct' = \gamma(ct - \beta x)$. The space line is $x' = \gamma(x - \beta ct)$. Square both and subtract:

$$
c^2t'^2 - x'^2 = \gamma^2\left[(ct - \beta x)^2 - (x - \beta ct)^2\right] .
$$

The cross terms $-2\beta ctx$ appear in both squares and cancel. What is left is $\gamma^2\left[c^2t^2(1 - \beta^2) - x^2(1 - \beta^2)\right]$. Since $\gamma^2(1 - \beta^2) = 1$,

$$
c^2t'^2 - x'^2 = c^2t^2 - x^2 .
$$ {#eq:lrt-invariant}
:::

The sum $c^2t^2 + x^2$ is not kept; for the flash it is $\qty{1.04e7}{m^2}$ in $S$ and $\qty{8.67e6}{m^2}$ in $S'$. The minus sign matters. Now take an event on the front of a flash of light from the origin. It has $x = ct$, so $c^2t^2 - x^2 = 0$ in $S$. Then @eq:lrt-invariant gives zero in $S'$ too, so $x' = \pm ct'$: the light moves at $c$ in $S'$ as well. That is the sense of the title. The Lorentz transformation is the linear map that keeps the speed of light. Chapter 5 gives the quantity of @eq:lrt-invariant a name, the interval, and draws it.

::: check chk:lrt-derivation
1. A frame $S'$ moves at $0.8c$ along $x$. Find $\gamma$, and find $x'$ and $t'$ for the event $x = 0$, $t = \qty{1.00}{\micro s}$.
2. Show from @eq:lrt-boost that the event $x = ct$ has $x' = ct'$.
3. Why can no map with $t' = t$ and $x' = x - vt$ give light the same speed in both frames?
4. For the event of question 1, check that $c^2t^2 - x^2$ has the same value in both frames.
:::
