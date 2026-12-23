---
title: A plate with a hot edge
---

A heat sink, the absorber of a solar collector and a floor over a hot pipe all take heat from one edge into a flat sheet. Take the simplest case. A square aluminium plate \qty{20}{cm} on a side has one edge held at \qty{70}{°C} by a pipe of hot water. Channels of tap water hold the other three at \qty{20}{°C}. Its faces are insulated, so heat flows only in the plane. Lay a strip of liquid-crystal film from an aquarium thermometer across it, and each number lights up where the plate has that temperature. Once the numbers stop moving, the warm ones stay near the pipe. How warm is the centre, and how far into the plate does the pipe reach?

## The Laplace equation in a rectangle

The plate is steady, so the time derivative of the heat equation is zero, and the temperature obeys the Laplace equation of Chapter 6, @eq:pde-laplace. Measure the temperature from the cold edges, $u = T - \qty{20}{°C}$, and put the hot edge on the line $y = 0$. The plate fills $0 < x < a$ and $0 < y < b$, with $u = u_0 = \qty{50}{K}$ on the hot edge and $u = 0$ on the other three.

Guess a product again, $u = X(x)\,Y(y)$. The Laplace equation becomes $X''Y + XY'' = 0$, and dividing by $XY$ gives
$$ \frac{X''}{X} = -\frac{Y''}{Y} = -k^2 . $$
The left side depends only on $x$ and the right side only on $y$, so both equal one constant, as in @sec:sep-modes. The edges $x = 0$ and $x = a$ are both at zero, and only a sine meets zero at two ends. So the constant is negative, $X = \sin(n\pi x/a)$ with $k = n\pi/a$, and then $Y'' = k^2 Y$. Its solutions are $\cosh ky$ and $\sinh ky$, and the far edge needs $Y(b) = 0$. The combination $\sinh k(b - y)$ does it. Divide by its value on the hot edge, and the plate becomes a sum of modes:
$$ u(x, y) = \sum_n c_n \sin\frac{n\pi x}{a}\,\frac{\sinh\bigl(n\pi(b - y)/a\bigr)}{\sinh(n\pi b/a)} . $$ {#eq:sep-plate}

On the hot edge each fraction is $1$, so the weights $c_n$ are the sine weights of the edge. By @eq:sep-coefficients a constant $u_0$ has
$$ c_n = \frac{2}{a}\int_0^a u_0\sin\frac{n\pi x}{a}\,\mathrm{d}x = \frac{2u_0}{n\pi}\bigl(1 - \cos n\pi\bigr) , $$
which is $4u_0/(n\pi)$ for odd $n$ and zero for even $n$. This is the series of the rod dipped into ice water in @exr:sep-block. Here it describes a place, the edge of a plate, and not a time. @fig:sep-plate shows the sum on a square plate.

::: figure fig:sep-plate {fig=f4-07-plate width=1 interactive=sep-plate}
The steady temperature of a square plate \qty{20}{cm} on a side from @eq:sep-plate, with the left edge at \qty{70}{°C} (accent) and the others at \qty{20}{°C}. (a) Grey bands, darker where hotter, between the isotherms 25, 30, 40, 50 and \qty{60}{°C}. The centre (dot) is at \qty{32.5}{°C}. (b) The temperature along the centre line against the distance $y$ from the hot edge. The full series (accent) and the first mode by itself (dashed) differ only near the hot edge. In the moving figure, the slider sets the length of the plate from \qty{5}{cm} to \qty{40}{cm}, and the isotherms and the centre line follow.
:::

## Sine and sinh

The same constant split the rod of @sec:sep-modes into a sine in space and an exponential in time. Here both directions are in space, and the sign decides which one gets the sine. The sine goes along the direction with zero at both ends. The other direction gets $\cosh$ and $\sinh$, which never return to zero once they leave it. If the hot edge were the side $x = 0$, the sines would run along $y$ instead.

Each mode falls off into the plate. In a long plate $\sinh\bigl(n\pi(b - y)/a\bigr)/\sinh(n\pi b/a)$ is close to $e^{-n\pi y/a}$, so mode $n$ falls by the factor $e$ over the depth $a/(n\pi)$. On the plate of width \qty{20}{cm} these depths are \qty{6.37}{cm}, \qty{2.12}{cm} and \qty{1.27}{cm} for $n = 1$, $3$ and $5$. On the rod the rates grew as $n^2$, because time enters the heat equation once and space twice. In the plate both directions enter twice, so the depth shrinks only as $1/n$. @fig:sep-plate-factors draws the two factors.

::: figure fig:sep-plate-factors {fig=f4-07-plate-factors width=1}
The two factors of @eq:sep-plate. (a) Along the hot edge: the step of \qty{50}{K} (dashed) and the sums of its first one, two and ten odd sine modes, the last in accent. The sums overshoot near the corners. (b) Into the square plate, on a log scale: the factors $\sinh\bigl(n\pi(a - y)/a\bigr)/\sinh(n\pi)$ for $n = 1$ (accent), $3$ and $5$. They are nearly the straight lines of $e^{-n\pi y/a}$, and only the first one bends down to reach $0$ at the far edge.
:::

The corners of the hot edge jump from \qty{70}{°C} to \qty{20}{°C}, and the weights fall only as $1/n$. On the edge itself the partial sums overshoot, as in @exr:sep-block (@fig:sep-plate-factors). One step into the plate the factors $e^{-n\pi y/a}$ damp the high modes. At a depth of \qty{1}{cm} the mode $n = 21$ keeps only $e^{-3.3} = 0.037$ of its weight. So a dozen modes give the plate a little away from the hot edge, and the first one gives it far away.

## The decay into the plate

::: example ex:sep-square-plate (The centre of a square plate)
The square plate of the opening has $a = b = \qty{20}{cm}$, the hot edge at \qty{70}{°C} and the other three at \qty{20}{°C}. Find the temperature at the centre, and at the point of the centre line \qty{5}{cm} from the hot edge.

*Estimate.* @sec:pde-grids found the centre by turning the plate. Four turned copies add up to a plate with all its edges \qty{50}{K} above the cold value, which is \qty{50}{K} above it everywhere. Each copy gives the centre the same share, so the centre is $\qty{50}{K}/4 = \qty{12.5}{K}$ above \qty{20}{°C}.

*Solution.* At the centre $x = y = a/2$, and $\sinh(n\pi/2)/\sinh(n\pi) = 1/\bigl(2\cosh(n\pi/2)\bigr)$. With $\sin(n\pi/2) = 1$, $-1$, $1$ for $n = 1$, $3$, $5$, @eq:sep-plate gives
$$ u = \frac{4u_0}{\pi}\Bigl(\frac{1}{2\cosh(\pi/2)} - \frac{1}{6\cosh(3\pi/2)} + \frac{1}{10\cosh(5\pi/2)} - \dots\Bigr) = \qty{12.686}{K} - \qty{0.191}{K} + \qty{0.005}{K} - \dots = \qty{12.500}{K} . $$
The centre is at \qty{32.500}{°C}, as the turns said, and the first mode by itself gives \qty{32.686}{°C}. At $y = \qty{5}{cm}$ no symmetry helps. The series gives $u = \qty{27.026}{K}$, so the point is at \qty{47.026}{°C}. The first mode by itself gives \qty{48.819}{°C}, nearly \qty{2}{K} too warm, since the higher modes have not yet died out so near the hot edge.
:::

The centre line answers the second question. In a long strip of width \qty{20}{cm} the first mode gives $u \approx (4u_0/\pi)\,e^{-\pi y/a}$ on the centre line, from about a quarter width in. At the depth of one width that is \qty{2.75}{K}, so the plate is within \qty{3}{K} of the room. The \qty{30}{°C} point of the centre line lies \qty{11.78}{cm} in by the first mode, and \qty{11.73}{cm} by the full series. In the square plate it lies at \qty{11.30}{cm}, so the far edge hardly matters there. The pipe warms only a band reaching about half a width in, whatever the length of the plate.

This is why the fins of a heat sink are short and close together. A fin of width $a$ uses only about $a/\pi$ of its depth, and the metal beyond carries little heat. The same depth $a/(n\pi)$ sets how far a pattern on a boundary reaches into the space beside it. A potential that varies along a surface with the period $\lambda$ fades within about $\lambda/(2\pi)$ of it.

Separation worked here because the plate is a rectangle with each edge on a line $x$ or $y$ = constant, and only one edge is hot. With two hot edges, solve once for each and add the answers, as the turns of the estimate did. On a disc the same steps work in polar coordinates, and Chapter 10 does them. A plate of irregular shape does not separate at all, and then the grids of @sec:pde-grids take over.

::: check chk:sep-plate
1. Why does the sine run along the hot edge and not into the plate?
2. A square plate has two opposite edges at \qty{70}{°C} and the other two at \qty{20}{°C}. What is the temperature at the centre?
3. A long strip \qty{10}{cm} wide has its end at \qty{70}{°C} and its sides at \qty{20}{°C}. Use the first mode to find where the centre line comes within \qty{1}{K} of \qty{20}{°C}.
:::
