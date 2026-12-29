---
title: Fields in boxes, slots and pipes
---

A metal box shields its inside completely, by @sec:bnd-uniqueness. A real box has seams, vents and holes for cables. How far does a field get in through them? The answer comes from separation of variables, which F4 used for a hot plate (@sec:sep-plate). The same sums of sines and decaying exponentials say how much field a box holds when one wall is at a voltage, and how fast a field dies in a slot or a pipe.

## A box with one hot face

A closed box has the sides $a$, $b$ and $c$, with its walls insulated from each other along the edges. The face $z = c$ is held at $V_0$ and the other five faces are grounded. Try $V = X(x)Y(y)Z(z)$ in Laplace's equation. Each factor must satisfy its own equation, $X'' = -\alpha^2X$, $Y'' = -\beta^2Y$ and $Z'' = (\alpha^2 + \beta^2)Z$, as in F4 (@eq:sep-plate) with one more direction. The walls at $x = 0, a$ and $y = 0, b$ force $X = \sin(n\pi x/a)$ and $Y = \sin(m\pi y/b)$, and the wall $z = 0$ forces $Z = \sinh(\gamma_{nm}z)$, with $\gamma_{nm} = \pi\sqrt{n^2/a^2 + m^2/b^2}$. The sum that equals $V_0$ on the hot face is
$$ V = \sum_{n,m\ \text{odd}} \frac{16V_0}{\pi^2nm}\,\sin\frac{n\pi x}{a}\,\sin\frac{m\pi y}{b}\,\frac{\sinh\gamma_{nm}z}{\sinh\gamma_{nm}c} , $$ {#eq:bnd-box}
where the coefficients are those of the double Fourier series of a constant on a rectangle, @exr:bnd-box-coefficients. By @thm:bnd-first it is the potential in the box.

Each term has its own rate. Away from the hot face, $\sinh\gamma z/\sinh\gamma c$ falls as $e^{-\gamma(c - z)}$, and the higher terms fall faster. So deep in the box the first term is all that is left. For a cube of side $a$ the first term falls by $e^{-\sqrt{2}\pi} = 0.012$ over one side. At the centre of the cube the first term gives $0.1738\,V_0$, and the full sum gives $V_0/6$, as @ex:bnd-cube found with no series at all (@fig:bnd-box). Near the hot face many terms are needed, because the potential jumps from $V_0$ to zero at its edges.

::: figure fig:bnd-box {fig=e4-01-box width=1}
A cube of side $a$ with the face $z = a$ at $V_0$ and the other faces grounded. (a) The equipotentials $0.1$ to $0.9\,V_0$ in the cut $y = a/2$, from @eq:bnd-box. (b) The potential on the axis of the cube against $z/a$, from the full sum (ink) and from its first term (dashed). At the centre the sum gives $V_0/6$ and the first term $0.1738\,V_0$ (dots); near the hot face the first term misses badly.
:::

## A slot

Now take a long slot of width $w$ cut into a thick grounded plate, with its walls at $x = 0$ and $x = w$ and its depth along $z$. A field outside reaches the mouth of the slot, $z = 0$. Inside, Laplace's equation with $V = 0$ on both walls gives terms $\sin(n\pi x/w)\,e^{\pm n\pi z/w}$. A field that grows with depth has no source, so only the terms that decay are allowed:
$$ V = \sum_{n=1}^{\infty} A_n\,\sin\frac{n\pi x}{w}\,e^{-n\pi z/w} . $$ {#eq:bnd-slot}
The coefficients depend on the field at the mouth, but the rates do not. A little way in, only the first term is left, and the field dies as $e^{-\pi z/w}$, by a factor $e^{-\pi} = 0.043$ for each width of depth. A drop of a thousand takes a depth of $\ln 1000/\pi = 2.2$ widths. A narrow slot shields better than a wide one, because the walls are closer and the decay rate grows as $1/w$.

If the mouth is held at one potential $V_0$, as when the slot faces a large electrode, the sum has the closed form
$$ V = \frac{2V_0}{\pi}\arctan\frac{\sin(\pi x/w)}{\sinh(\pi z/w)} , $$
which @exr:bnd-slot-closed checks. @fig:bnd-leak (a) draws it.

## A pipe and a hole in a shield

A round hole in a thick wall is a short pipe. In a grounded pipe of radius $a$ along $z$, separation in cylindrical coordinates gives terms $J_m(js/a)\,e^{-jz/a}\cos m\phi$, where $J_m$ is the Bessel function of F4 (@sec:bsl-functions) and $j$ is one of its zeros, so that $V = 0$ on the wall $s = a$ (@tbl:bsl-zeros). The slowest term has the first zero of $J_0$, $j_{01} = 2.405$. A field across the pipe enters through the term with $m = 1$, which has $j_{11} = 3.832$ and dies faster. So in a pipe the field falls at least as
$$ E \propto e^{-2.405\,z/a} . $$ {#eq:bnd-pipe}
A pipe of diameter $2a$ kills the field faster than a slot of width $2a$, since $2.405/a$ is larger than $\pi/(2a)$: the wall surrounds the field on all sides (@fig:bnd-leak (b)).

::: figure fig:bnd-leak {fig=e4-01-leak width=1 interactive=bnd-leak}
How a field dies in an opening. (a) A slot of width $w$ in a grounded plate, with its mouth at $V_0$: the equipotentials $0.1$ to $0.9\,V_0$, from the closed form of the sum @eq:bnd-slot. (b) The field on the centre line against the depth $z$ in millimetres, on a log scale, for a slot \qty{10}{mm} wide (dashed) and a pipe \qty{10}{mm} across (ink, slope $2.405/a$; thin, the term $m = 1$ with slope $3.832/a$). The level $10^{-3}$ is reached at \qty{22}{mm} in the slot and at \qty{14}{mm} in the pipe (dots). In the moving figure, the slider sets the width, and the equipotentials and the two depths follow.
:::

::: example ex:bnd-vent (A vent in a metal box)
A metal box has a round hole of \qty{1.0}{cm} diameter for air. How much of the static field at the mouth of the hole is left \qty{1}{mm} inside, if the wall is a sheet \qty{1}{mm} thick? How long must the hole be, as a tube, to cut the field by a factor of a thousand?

*Estimate.* The field dies over a length of the order of the radius, \qty{5}{mm}. One millimetre is a small part of that, so most of the field gets through.

*Solution.* With $a = \qty{5.0}{mm}$, @eq:bnd-pipe gives $e^{-2.405 \times 1/5} = 0.62$ at \qty{1}{mm}. For a factor $10^{-3}$ the tube needs $z = a\ln 1000/2.405 = \qty{14.4}{mm}$.

*Check.* A slot \qty{1.0}{cm} wide keeps $e^{-\pi \times 1/10} = 0.73$ at \qty{1}{mm} and needs \qty{22}{mm}, more than the pipe, as it should. A field across the hole uses the term $m = 1$ and needs only \qty{9.0}{mm}.
:::

So a hole in a thin sheet does not shield near the hole. Its field spreads into the box like that of a small dipole the size of the hole, and it fades within a few hole diameters. A vent that must shield is made as a bundle of tubes, each several times longer than it is wide. A honeycomb of cells \qty{3}{mm} across and \qty{10}{mm} long leaves about $e^{-2.405 \times 10/1.5} = e^{-16} \approx 10^{-7}$ of a static field.

The same holds for a field that changes in time, as long as its wavelength is much longer than the hole. In the pipe the wave equation adds a term $k^2 = (2\pi/\lambda)^2$, and the decay rate becomes $\sqrt{(j/a)^2 - k^2}$, which stays real while the wavelength is long. The door of a microwave oven has holes of a few millimetres in a metal sheet, and the waves inside have $\lambda = \qty{12}{cm}$. For them the holes are nearly static openings, and the field dies within a hole width. When the wavelength becomes short enough, the rate turns imaginary and the wave runs down the pipe. That is the cut-off of a waveguide. For waves the zeros of $J_m'$ enter as well as those of $J_m$, and Chapter 7 starts from there.

::: check chk:bnd-slots
1. In @eq:bnd-box, which term carries the potential deep in a long box, far from the hot face?
2. A slot is made half as wide. By what factor does the depth needed for a given shielding change?
3. A pipe and a slot have the same opening, \qty{4}{mm} across. Which shields better at a depth of \qty{4}{mm}, and by what factor?
:::
