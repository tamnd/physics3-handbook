---
title: The Euler-Lagrange equation
---

The family of @sec:var-functionals found the best parabola, but no family holds every curve. For a function $f(x)$ we do not try values one by one: we set $f' = 0$ and solve. Is there an equation like $f' = 0$ for the best path? This section finds it from a small change of the path, gives two shortcuts for common functionals, and uses the second change to tell a minimum from a saddle.

## A small change of the path

Take a path $y(x)$ with fixed ends at $x_1$ and $x_2$, and a change $\eta(x)$ with $\eta(x_1) = \eta(x_2) = 0$ (@fig:var-variation). Along the changed path the integrand of @eq:var-functional is $F(x, y + \varepsilon\eta, y' + \varepsilon\eta')$. Differentiate @eq:var-j-eps with respect to $\varepsilon$ under the integral, by the chain rule, and set $\varepsilon = 0$:

$$ \frac{\mathrm{d}J}{\mathrm{d}\varepsilon}\Big|_0 = \int_{x_1}^{x_2} \Bigl(\frac{\partial F}{\partial y}\,\eta + \frac{\partial F}{\partial y'}\,\eta'\Bigr)\,\mathrm{d}x . $$

Here $\partial F/\partial y'$ means the derivative of $F$ with respect to its third number, the slope, with $x$ and $y$ held fixed. The second term holds $\eta'$, not $\eta$. Integrate it by parts:

$$ \int_{x_1}^{x_2} \frac{\partial F}{\partial y'}\,\eta'\,\mathrm{d}x = \Bigl[\frac{\partial F}{\partial y'}\,\eta\Bigr]_{x_1}^{x_2} - \int_{x_1}^{x_2} \frac{\mathrm{d}}{\mathrm{d}x}\Bigl(\frac{\partial F}{\partial y'}\Bigr)\,\eta\,\mathrm{d}x . $$

The bracket is zero, because $\eta$ is zero at both ends. So

$$ \frac{\mathrm{d}J}{\mathrm{d}\varepsilon}\Big|_0 = \int_{x_1}^{x_2} \Bigl(\frac{\partial F}{\partial y} - \frac{\mathrm{d}}{\mathrm{d}x}\frac{\partial F}{\partial y'}\Bigr)\,\eta\,\mathrm{d}x . $$ {#eq:var-first-variation}

The change of $J$ to first order, $\varepsilon$ times this, is the *first variation* $\delta J$. It is the slope of $J$ in the direction $\eta$, as $\nabla f\cdot\hat{\mathbf{u}}$ is the slope of a function in the direction $\hat{\mathbf{u}}$. The bracket in the integral plays the part of the gradient.

::: figure fig:var-variation {fig=f4-13-variation width=0.8}
A path $y(x)$ (ink) and a changed path $y + \varepsilon\eta$ (accent) between the same two ends. Below, the change $\eta(x)$, zero at $x_1$ and at $x_2$. A bump of $\eta$ near one place $x_0$ tests the bracket of @eq:var-first-variation there.
:::

## The equation

On a stationary path @eq:var-first-variation is zero for every $\eta$. Suppose the bracket were positive at some place $x_0$. Being continuous, it is positive on a short stretch around $x_0$. A bump $\eta$ that is positive on that stretch and zero outside it would then make the integral positive. So the bracket must be zero at every $x$:

$$ \frac{\mathrm{d}}{\mathrm{d}x}\Bigl(\frac{\partial F}{\partial y'}\Bigr) - \frac{\partial F}{\partial y} = 0 . $$ {#eq:var-euler-lagrange}

This is the *Euler-Lagrange equation*. The derivative $\mathrm{d}/\mathrm{d}x$ acts along the path, on $x$, on $y(x)$ and on $y'(x)$ in $\partial F/\partial y'$, so the equation holds $y''$. It is a differential equation of the second order for the stationary path, and the two fixed ends give its two constants. The calculus of variations thus turns a search among all curves into a differential equation, the tool of F3, Chapters 12 and 13.

## Two shortcuts

Two kinds of $F$ come up again and again, and for both the equation drops to the first order.

If $F$ does not hold $y$, then $\partial F/\partial y = 0$, and @eq:var-euler-lagrange says that $\partial F/\partial y'$ does not change along the path:

$$ \frac{\partial F}{\partial y'} = C . $$ {#eq:var-first-integral-y}

If $F$ does not hold $x$, multiply @eq:var-euler-lagrange by $y'$. Along the path, $\mathrm{d}F/\mathrm{d}x = (\partial F/\partial y)\,y' + (\partial F/\partial y')\,y''$, with no term for $x$. So

$$ \frac{\mathrm{d}}{\mathrm{d}x}\Bigl(F - y'\frac{\partial F}{\partial y'}\Bigr) = \frac{\partial F}{\partial y}\,y' + \frac{\partial F}{\partial y'}\,y'' - y''\frac{\partial F}{\partial y'} - y'\frac{\mathrm{d}}{\mathrm{d}x}\frac{\partial F}{\partial y'} = -y'\Bigl(\frac{\mathrm{d}}{\mathrm{d}x}\frac{\partial F}{\partial y'} - \frac{\partial F}{\partial y}\Bigr) = 0 , $$

and on a stationary path

$$ F - y'\frac{\partial F}{\partial y'} = C . $$ {#eq:var-first-integral-x}

Each of these is a *first integral*: an equation of the first order, with one constant already found. The travel time @eq:var-time and the energy of a chain @eq:var-chain-energy hold no $x$, so @eq:var-first-integral-x serves both, in @sec:var-brachistochrone and @sec:var-constraints.

## The shortest path in the plane

The length @eq:var-length has $F = \sqrt{1 + y'^2}$, with neither $x$ nor $y$. By @eq:var-first-integral-y,

$$ \frac{\partial F}{\partial y'} = \frac{y'}{\sqrt{1 + y'^2}} = C , $$

so $y'$ is the same everywhere and the path is a straight line. Through the ends of the opening it is $y = x/2$, the ramp, \qty{2.24}{m} long. That it is a stationary path is now settled. Is it the shortest? A stationary path may be a minimum, a maximum or a saddle, and the first variation cannot tell them apart.

## The second change

Expand $J(\varepsilon)$ one step further. On a stationary path the first derivative is zero, and

$$ J(\varepsilon) - J(0) = \frac{\varepsilon^2}{2}\int_{x_1}^{x_2} \Bigl(\frac{\partial^2 F}{\partial y^2}\,\eta^2 + 2\frac{\partial^2 F}{\partial y\,\partial y'}\,\eta\eta' + \frac{\partial^2 F}{\partial y'^2}\,\eta'^2\Bigr)\,\mathrm{d}x $$ {#eq:var-second-variation}

up to terms in $\varepsilon^3$. This is the Taylor series of F3, Chapter 2, taken for three numbers at each $x$ and added up along the path. If the integral is positive for every change $\eta$, the path is a minimum among the paths near it. If it is positive for some changes and negative for others, the path is a saddle.

The last term usually decides. A change that wiggles fast, with many small bumps, keeps $\eta$ small and makes $\eta'$ large. Such a change can raise $J$ only if $\partial^2F/\partial y'^2 \ge 0$ all along the path. This is Legendre's condition for a minimum. It is needed, but it is not enough. A long, slow change can still lower $J$ through the other two terms, as for a path that goes the long way round a great circle on a globe. M3, Chapter 3 meets the same thing in mechanics, where a path that lasts more than half a period of an oscillator is a saddle.

For the length, $F$ holds only $y'$, so only the last term is there, with $\partial^2F/\partial y'^2 = (1 + y'^2)^{-3/2}$. That is positive, and so the integral is positive for every change that is not zero. The straight line is shorter than every path near it, as everyone believed, and now we know why.

::: example ex:var-bend (Bending the straight line)
*Problem.* Bend the ramp $y = x/2$ from $(0, 0)$ to $(\qty{2.0}{m}, \qty{1.0}{m})$ into $y = x/2 + \varepsilon\sin(\pi x/2)$, with $x$ in metres. Use @eq:var-second-variation to find how much longer the track becomes, and compare with the exact length for $\varepsilon = \qty{0.10}{m}$.

*Solution.* Here $\eta = \sin(\pi x/2)$ and $\eta' = (\pi/2)\cos(\pi x/2)$, and $1 + y'^2 = 1.25$ everywhere on the ramp. Only the last term of @eq:var-second-variation is there:

$$ L(\varepsilon) - L(0) = \frac{\varepsilon^2}{2}\int_0^2 \frac{(\pi/2)^2\cos^2(\pi x/2)}{1.25^{3/2}}\,\mathrm{d}x = \frac{\varepsilon^2}{2}\times\frac{\pi^2/4}{1.25^{3/2}} = 0.883\,\varepsilon^2 , $$

with $\varepsilon$ in metres, since $\cos^2$ has the mean $\tfrac12$ over the two metres. For $\varepsilon = \qty{0.10}{m}$ the track is \qty{8.83}{mm} longer. A computer gives the exact length of the bent track, from @eq:var-length, as \qty{2.2449}{m}, which is \qty{8.83}{mm} more than $\sqrt 5$ metres.

*Check.* The first-order term is $\int (y'/\sqrt{1.25})\,\eta'\,\mathrm{d}x$, a constant times $\eta(2) - \eta(0) = 0$, as it should be on a stationary path. A bend of \qty{0.20}{m} lengthens the track by \qty{35.3}{mm}, four times as much, and the exact value is also \qty{35.3}{mm}. A bend downward, $\varepsilon < 0$, lengthens the track by the same amount as a bend upward.
:::

@fig:var-bend shows the same thing for many bends. The change of length against $\varepsilon$ is a parabola that touches zero with no slope. That flat bottom is what a stationary path means.

::: figure fig:var-bend {fig=f4-13-bend width=1 interactive=var-bend}
(a) The ramp of @ex:var-bend (ink) and four bent tracks, $\varepsilon = \pm\qty{0.10}{m}$ and $\pm\qty{0.20}{m}$. (b) The extra length against $\varepsilon$: the exact value from @eq:var-length (solid) and $0.883\,\varepsilon^2$ from the second variation (dashed). They agree to within \qty{0.2}{mm} for bends up to \qty{0.30}{m}. In the moving figure, set $\varepsilon$ and see the track and its extra length.
:::

::: check chk:var-euler-lagrange
1. Write the Euler-Lagrange equation for $F = y'^2 + y^2$, and find its solutions.
2. Name the shortcut that $F = y\sqrt{1 + y'^2}$ allows, and write the first integral.
3. For the travel time @eq:var-time, find $\partial^2F/\partial y'^2$. Decide whether Legendre's condition holds on every track.
:::
