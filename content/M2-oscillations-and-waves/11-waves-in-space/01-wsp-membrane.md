---
title: The membrane
---

Press a fingertip into the middle of a drum head. The skin gives way a little, and it jumps back flat when you let go. A [drum head]{.idx key="drum!head"}, the skin of a [soap bubble]{.idx key="soap film"} and the sheet of a trampoline all do this. Each is a thin sheet, pulled tight. A **membrane** is such a sheet, so thin that its stiffness does not matter. When it is pushed out of its plane, only the pull of its tension brings it back. A membrane is the string of Chapter 6 with one more dimension. This section writes its wave equation, solves it for a rectangle, and finds the patterns of its modes.

## The forces on a patch {#sec:wsp-membrane-forces}

Put the membrane at rest in the plane $xy$. When it moves, the point that was at $(x, y)$ moves up by the small distance $z(x, y, t)$, at right angles to the plane. We call the displacement $z$ and not $y$, because $y$ is now a coordinate. Two numbers describe the membrane. The mass per area $\sigma$, in kg/m², tells how heavy it is. The tension per length $S$, in N/m, tells how hard it is pulled. Here $S$ is a tension per length, not the frame $S$ of Volume M1. To see what $S$ means, cut the membrane along a short straight line of length $\ell$. The two sides of the cut pull on each other with the force $S\ell$, along the membrane and at right angles to the cut. We take $S$ to be the same at every point and in every direction, as for a drum head that is pulled evenly all round. We also take the slopes $\partial z/\partial x$ and $\partial z/\partial y$ to be small, so that the motion does not change $S$.

@fig:wsp-membrane-patch (a) shows a small patch of the membrane with the sides $\mathrm{d}x$ and $\mathrm{d}y$. The membrane around it pulls on its four edges. Each edge of length $\mathrm{d}y$ is pulled with the force $S\,\mathrm{d}y$, and each edge of length $\mathrm{d}x$ with the force $S\,\mathrm{d}x$. Each force lies along the membrane. When the membrane is flat, the four forces lie in the plane and cancel. When the membrane is curved, they tilt, and their vertical parts no longer cancel.

::: figure fig:wsp-membrane-patch {fig=m2-11-membrane-patch width=1}
The forces on a small patch of a membrane. (a) Each edge is pulled outward along the membrane, with a force equal to $S$ times the length of the edge. The patch is curved like a dome, so all four pulls tilt down. (b) A cut through the patch at a fixed $y$. Look at the two dashed vertical parts: they differ because the slope at $x + \mathrm{d}x$ differs from the slope at $x$.
:::

::: derivation der:wsp-membrane-equation (The wave equation of a membrane)
Take the patch from $x$ to $x + \mathrm{d}x$ and from $y$ to $y + \mathrm{d}y$. Its mass is $\sigma\,\mathrm{d}x\,\mathrm{d}y$. Look first at the edge at $x + \mathrm{d}x$, as in @fig:wsp-membrane-patch (b). The pull $S\,\mathrm{d}y$ on it points along the membrane, at the slope $\partial z/\partial x$. For a small slope the sine and the tangent of the angle are equal, so the vertical part of the pull is $S\,\mathrm{d}y\,\partial z/\partial x$, taken at $x + \mathrm{d}x$. On the edge at $x$ the pull points the other way, so its vertical part is $-S\,\mathrm{d}y\,\partial z/\partial x$, taken at $x$. Their sum is
$$ S\,\mathrm{d}y\left[\frac{\partial z}{\partial x}(x + \mathrm{d}x) - \frac{\partial z}{\partial x}(x)\right] = S\,\frac{\partial^2 z}{\partial x^2}\,\mathrm{d}x\,\mathrm{d}y. $$
The bracket is the change of the slope across the patch, which is the derivative of the slope times $\mathrm{d}x$. The edges at $y$ and $y + \mathrm{d}y$ give in the same way $S\,(\partial^2 z/\partial y^2)\,\mathrm{d}x\,\mathrm{d}y$. The horizontal parts of the pulls cancel, because the cosine of a small angle is 1 to first order. So the membrane does not move sideways. Newton's second law for the vertical motion of the patch is
$$ \sigma\,\mathrm{d}x\,\mathrm{d}y\,\frac{\partial^2 z}{\partial t^2} = S\left(\frac{\partial^2 z}{\partial x^2} + \frac{\partial^2 z}{\partial y^2}\right)\mathrm{d}x\,\mathrm{d}y. $$
Divide by $\mathrm{d}x\,\mathrm{d}y$:
$$ \sigma\,\frac{\partial^2 z}{\partial t^2} = S\,\nabla^2 z, \qquad \nabla^2 z = \frac{\partial^2 z}{\partial x^2} + \frac{\partial^2 z}{\partial y^2}. $$ {#eq:wsp-membrane}
:::

The symbol $\nabla^2$, read "del squared", is the [Laplacian]{.idx}: the sum of the second derivatives in all the directions of space. @eq:wsp-membrane has the same form as the wave equation of a string, $\mu\,\partial^2 y/\partial t^2 = F_\mathrm{T}\,\partial^2 y/\partial x^2$. The mass per area takes the place of the mass per length, the tension per length takes the place of the tension, and the Laplacian takes the place of the second derivative. So we expect waves with the speed
$$ v = \sqrt{\frac{S}{\sigma}}. $$ {#eq:wsp-membrane-speed}
Test it with a wave that travels in any direction in the plane, $z = A\cos(k_x x + k_y y - \omega t)$. Each derivative in $x$ brings down $k_x$, so $\partial^2 z/\partial x^2 = -k_x^2 z$, and in the same way $\partial^2 z/\partial y^2 = -k_y^2 z$ and $\partial^2 z/\partial t^2 = -\omega^2 z$. @eq:wsp-membrane then says $\sigma\omega^2 = S(k_x^2 + k_y^2)$, or $\omega = v\sqrt{k_x^2 + k_y^2}$. The wave number is $k = \sqrt{k_x^2 + k_y^2}$, so $\omega = vk$, as on a string. A wave on a membrane has the speed $v$ in every direction.

A drum head of [Mylar]{.idx} plastic $\qty{0.25}{mm}$ thick has $\sigma \approx \qty{0.35}{kg/m^2}$. Pulled at $S = \qty{2000}{N/m}$, it carries waves at about $\qty{76}{m/s}$. The model leaves out three things. A real sheet has some stiffness, which matters for a metal plate: a plate is not a membrane, and the [Chladni plates]{.idx key="Chladni plate"} of @fig:wsp-opening follow another equation. The air on both sides moves with the membrane and adds to its mass. And a large displacement stretches the membrane and changes $S$.

## The rectangular membrane {#sec:wsp-rect}

Stretch a membrane over a rectangular frame with the sides $L_x$ and $L_y$, and glue its edges to the frame. The edges cannot move, so $z = 0$ on the lines $x = 0$, $x = L_x$, $y = 0$ and $y = L_y$. We look for the modes: motions in which every point moves as $\cos\omega t$ with the same $\omega$, as in the standing waves of a string in Chapter 8.

::: derivation der:wsp-rect-modes (The modes of a rectangular membrane)
Try a shape that is a product of a function of $x$ and a function of $y$:
$$ z = X(x)\,Y(y)\cos\omega t. $$
Put it into @eq:wsp-membrane. The time derivative gives $-\omega^2$, so
$$ -\sigma\omega^2 XY = S\,(X''Y + XY''), $$
where $X''$ is $\mathrm{d}^2X/\mathrm{d}x^2$ and $Y''$ is $\mathrm{d}^2Y/\mathrm{d}y^2$. Divide by $S\,XY$ and use $v^2 = S/\sigma$:
$$ \frac{X''}{X} + \frac{Y''}{Y} = -\frac{\omega^2}{v^2}. $$
The first term depends only on $x$ and the second only on $y$. Change $x$ and keep $y$ fixed: the second term and the right side do not change, so the first term cannot change either. So $X''/X$ is a constant, and so is $Y''/Y$. Call them $-k_x^2$ and $-k_y^2$:
$$ X'' = -k_x^2 X, \qquad Y'' = -k_y^2 Y, \qquad k_x^2 + k_y^2 = \frac{\omega^2}{v^2}. $$
The first equation is the equation of a string. With $X(0) = 0$ its solution is $X = \sin k_x x$. (A positive constant in place of $-k_x^2$ gives a growing function that cannot be zero at both ends.) The condition $X(L_x) = 0$ needs $k_x L_x = m\pi$ with $m = 1, 2, 3, \dots$, and in the same way $k_y L_y = n\pi$ with $n = 1, 2, 3, \dots$. The modes are
$$ z_{mn} = A\sin\frac{m\pi x}{L_x}\,\sin\frac{n\pi y}{L_y}\,\cos\omega_{mn} t, \qquad \omega_{mn} = v\pi\sqrt{\left(\frac{m}{L_x}\right)^2 + \left(\frac{n}{L_y}\right)^2}. $$ {#eq:wsp-rect-modes}
:::

::: lean der:wsp-rect-modes
Lean checks that each mode of @eq:wsp-rect-modes solves @eq:wsp-membrane, and that it is zero on the four edges $x = 0$, $x = L_x$, $y = 0$ and $y = L_y$. It assumes $\sigma \ne 0$, $v^2 = S/\sigma$, $L_x \ne 0$ and $L_y \ne 0$, and it holds for all natural numbers $m$ and $n$ and all real $A$. Lean does not check the separation of variables, so it does not show that there are no other modes.
:::

This step is called [separation of variables]{.idx}. It turns one equation in two variables into two equations in one variable each, and each of them is the equation of a string that we already know. Math 3.0 treats the method in general (math3:N9). The frequencies of the modes are $f_{mn} = \omega_{mn}/(2\pi)$:
$$ f_{mn} = \frac{v}{2}\sqrt{\left(\frac{m}{L_x}\right)^2 + \left(\frac{n}{L_y}\right)^2}. $$ {#eq:wsp-rect-frequencies}
The lowest mode is (1, 1): the whole membrane moves up and down together. Its frequency grows when either side gets shorter, as the pitch of a string rises when it gets shorter.

Each mode has lines on the membrane that do not move at all. A **nodal line** is a line on a vibrating membrane that stays at rest. In the mode $(m, n)$, $\sin(m\pi x/L_x)$ is zero on the $m - 1$ lines $x = L_x/m, 2L_x/m, \dots$ inside the frame, and $\sin(n\pi y/L_y)$ is zero on $n - 1$ lines parallel to the axis $x$. So the mode $(m, n)$ has $m - 1$ nodal lines parallel to the axis $y$ and $n - 1$ parallel to the axis $x$. They cut the membrane into $mn$ cells. Neighbouring cells move in opposite directions, as the neighbouring loops of a string do. @fig:wsp-rect-modes shows the four lowest modes of one rectangle, and @fig:wsp-membrane-modes shows two of them in space.

::: figure fig:wsp-rect-modes {fig=m2-11-rect-modes width=1}
The four lowest modes of a membrane $\qty{0.40}{m}$ by $\qty{0.30}{m}$ with fixed edges, seen from above, at the values of @ex:wsp-rect-frequencies. Red parts move up while grey parts move down; half a period later they swap. The red lines are the nodal lines. Look at the numbers: only (2, 2) is a whole multiple of (1, 1).
:::

::: figure fig:wsp-membrane-modes {fig=m2-11-membrane-modes width=1 interactive=wsp-membrane-modes}
Two modes in space at the moment of largest displacement, drawn much larger than in a real drum. (a) The mode (2, 1) of the rectangle of @fig:wsp-rect-modes. (b) The mode (1, 1) of a circular membrane, which Section 11.2 finds. On the web page you choose $m$ and $n$ for a rectangle or a circle, and a slider of the time moves the membrane through one period of that mode.
:::

::: example ex:wsp-rect-frequencies (The modes of a rectangular drum)
A membrane with $\sigma = \qty{0.35}{kg/m^2}$ is stretched at $S = \qty{2000}{N/m}$ over a frame of $L_x = \qty{0.40}{m}$ by $L_y = \qty{0.30}{m}$. Find the frequencies of the modes (1, 1), (2, 1), (1, 2) and (2, 2), and compare them with the lowest one.

*Solution.* The wave speed is
$$ v = \sqrt{S/\sigma} = \qty{75.6}{m/s}. $$
By @eq:wsp-rect-frequencies,
$$ f_{11} = \frac{v}{2}\sqrt{(1/L_x)^2 + (1/L_y)^2} = \qty{157}{Hz}, \qquad f_{21} = \frac{v}{2}\sqrt{(2/L_x)^2 + (1/L_y)^2} = \qty{227}{Hz}, $$
$$ f_{12} = \frac{v}{2}\sqrt{(1/L_x)^2 + (2/L_y)^2} = \qty{269}{Hz}, \qquad f_{22} = \frac{v}{2}\sqrt{(2/L_x)^2 + (2/L_y)^2} = \qty{315}{Hz}. $$
The ratios to the lowest mode are $f_{21}/f_{11} = 1.442$, $f_{12}/f_{11} = 1.709$ and $f_{22}/f_{11} = 2.000$.

*Check.* Doubling both $m$ and $n$ doubles the square root, so $f_{22} = 2f_{11}$ exactly, for any rectangle. The modes (2, 1) and (1, 2) fall between $f_{11}$ and $2f_{11}$ at ratios that are not whole numbers, and the next mode, (3, 1) at $\qty{310}{Hz}$, lies a little below $f_{22}$. The modes $(km, kn)$ are always harmonics of $(m, n)$, but they are lost among many modes that are not.
:::

## The square and its degenerate modes {#sec:wsp-square}

Make the frame a square, $L_x = L_y = L$. Then @eq:wsp-rect-frequencies becomes $f_{mn} = (v/2L)\sqrt{m^2 + n^2}$, and the modes (2, 1) and (1, 2) have the same frequency, $(v/2L)\sqrt{5}$. Two or more modes with one frequency are called [degenerate]{.idx key="modes!degenerate"}. The same happens for every pair $(m, n)$ and $(n, m)$ with $m \ne n$.

Degenerate modes bring something new. @eq:wsp-membrane is linear, so the sum of two solutions is a solution. If the two solutions are modes with the same $\omega$, both swing as $\cos\omega t$, and their sum swings as $\cos\omega t$ too. So any mixture $a\,z_{21} + b\,z_{12}$ is also a mode of the square, with the same frequency, and it has its own nodal lines. Take $a = b$ and use $\sin 2u = 2\sin u\cos u$ (with the square as $0 < x, y < 1$, in units of $L$):
$$ \sin 2\pi x\,\sin\pi y + \sin\pi x\,\sin 2\pi y = 2\sin\pi x\,\sin\pi y\,(\cos\pi x + \cos\pi y). $$
Inside the square the sines are not zero, so the sum is zero only where $\cos\pi x = -\cos\pi y$, that is, on the diagonal $x + y = 1$. With $a = -b$ the factor is $\cos\pi x - \cos\pi y$, and the nodal line is the other diagonal, $x = y$. @fig:wsp-square-degenerate shows the four patterns. Each of them is a mode at the same frequency.

::: figure fig:wsp-square-degenerate {fig=m2-11-square-degenerate width=1}
A square membrane at the frequency $(v/2L)\sqrt{5}$. (a) and (b) The modes (2, 1) and (1, 2). (c) and (d) Their sum and their difference, which are also modes at the same frequency. Look at how the nodal line turns from a line through the middle into a diagonal.
:::

So the nodal lines of a square at a degenerate frequency are not fixed by the frequency. The way the membrane is struck, and any small fault in the frame or in the tension, decides the mixture and so the pattern. This is why the Chladni patterns of a square plate in @fig:wsp-opening show diagonals and curves, and not only lines parallel to the edges. A square can even have three modes at one frequency: $1^2 + 7^2 = 5^2 + 5^2 = 50$, so (1, 7), (7, 1) and (5, 5) all have the frequency $(v/2L)\sqrt{50}$.

::: check chk:wsp-membrane
1. Show that $\sqrt{S/\sigma}$ has the unit of a speed.
2. A drum maker doubles the tension per length of a membrane. By what factor do all its frequencies change?
3. A membrane has $L_x = 2L_y$. Which mode has the same frequency as the mode (2, 2)?
4. How many nodal lines does the mode (3, 2) of a rectangle have inside the frame, and in which directions?
:::
