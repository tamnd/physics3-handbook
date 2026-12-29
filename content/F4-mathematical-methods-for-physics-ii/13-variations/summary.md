---
title: Summary
---

- A marble rolls from a shelf to a box \qty{1.0}{m} lower and \qty{2.0}{m} along. On the straight ramp of \qty{2.24}{m} it takes \qty{1.19}{s}; on a curve of \qty{2.45}{m} that starts steep and dips \qty{3.4}{cm} below the end it takes \qty{0.95}{s}. The curve wins because it gives the marble its speed early.
- A functional gives one number for each path: a length $L[y] = \int\sqrt{1 + y'^2}\,\mathrm{d}x$, the travel time $T[y] = \int\sqrt{(1 + y'^2)/(2gy)}\,\mathrm{d}x$ of a bead from rest, the energy of a chain. A bead on the straight ramp takes \qty{1.01}{s}; the parabolas $x/2 + ax(2 - x)$ do best at $a = 0.52$, with \qty{0.830}{s}.
- A path is a stationary path of $J$ when $\mathrm{d}J[y + \varepsilon\eta]/\mathrm{d}\varepsilon = 0$ at $\varepsilon = 0$ for every change $\eta$ that is zero at the ends.
- The first variation is $\int(\partial F/\partial y - \mathrm{d}/\mathrm{d}x\,\partial F/\partial y')\,\eta\,\mathrm{d}x$, found by parts. A bump of $\eta$ at any place shows that a stationary path obeys the Euler-Lagrange equation $\partial F/\partial y - \mathrm{d}/\mathrm{d}x\,\partial F/\partial y' = 0$, a differential equation of the second order.
- When $F$ holds no $y$, $\partial F/\partial y' = C$; when it holds no $x$, $F - y'\,\partial F/\partial y' = C$. These first integrals save one integration. For the length both give a straight line.
- The Euler-Lagrange equation finds stationary paths, not only minima. The second variation decides. A minimum needs $\partial^2F/\partial y'^2 \geq 0$ all along the path, Legendre's condition, but that is not enough for a long path. Bending the ramp by $\varepsilon\sin(\pi x/2)$ lengthens it by $0.883\,\varepsilon^2$, \qty{8.83}{mm} for $\varepsilon = \qty{0.10}{m}$, with no term in $\varepsilon$.
- The time functional holds no $x$, and its first integral is $y(1 + y'^2) = 2R$. Its solution is the cycloid $x = R(\phi - \sin\phi)$, $y = R(1 - \cos\phi)$, the track of a point on a wheel rolling under the level line, the brachistochrone. The track starts straight down.
- On the cycloid the time is $t = \phi\sqrt{R/g}$. Through the end \qty{2.0}{m} along and \qty{1.0}{m} down, $\phi = 3.508$ and $R = \qty{0.517}{m}$. The bead takes \qty{0.806}{s}, against \qty{0.830}{s} on a circle and \qty{0.903}{s} on a drop with a level run. The cycloid is not the steepest track: it shares the drop best over the whole way.
- From any start on a cycloid the bead reaches the bottom in $\pi\sqrt{R/g}$, \qty{0.721}{s} for $R = \qty{0.517}{m}$: the cycloid is also the tautochrone. Huygens built a clock on it.
- To make $f$ stationary on the curve $g = c$, set $\nabla f = \lambda\nabla g$. The best can of \qty{330}{cm^3} is as tall as it is wide, $r = \qty{3.74}{cm}$, $h = \qty{7.49}{cm}$, \qty{264}{cm^2} of metal. The multiplier is the rate at which the best value changes with $c$, \qty{0.53}{cm^2} for each millilitre.
- To make $J$ stationary with $K[y] = K_0$, make $J - \lambda K$ stationary, with one number $\lambda$ for the whole path.
- A hanging chain makes its energy stationary at a fixed length. It hangs as the catenary $a\cosh(x/a)$. A chain of \qty{2.0}{m} between nails \qty{1.5}{m} apart has $a = \qty{0.555}{m}$ from $\sinh u = \tfrac43u$, a sag of \qty{0.589}{m} and $61.0^\circ$ at the nails. A parabola of the same length sags \qty{0.600}{m} and leaves at $58.0^\circ$.
- A curve of fixed length that encloses the most area bends by $1/\lambda$ everywhere, so it is a circle of radius $\lambda$. A loop of thread of \qty{20}{cm} on a soap film springs into a circle of \qty{31.8}{cm^2}, and its tension is $2\gamma\lambda = \qty{1.6}{mN}$.
- Light takes the path of stationary time $T = (1/c)\int n\,\mathrm{d}s$, Fermat's principle. Across a flat surface it gives Snell's law $n_1\sin\theta_1 = n_2\sin\theta_2$. From a lamp \qty{1.20}{m} above a pond to a pebble \qty{0.80}{m} deep and \qty{1.50}{m} along, light enters \qty{1.047}{m} along and takes \qty{9.400}{ns}, \qty{50}{ps} less than on the straight line.
- Where the index changes with the height, the first integral gives $n(y)\cos\alpha = C$ along the ray. With $n$ in proportion to $1/\sqrt{y}$ the ray is the cycloid, as Johann Bernoulli found in 1697.
- Over a road at \qty{45}{°C} under air at \qty{25}{°C} the index differs by $\Delta n = 1.69\times 10^{-5}$ across a layer \qty{20}{cm} thick. Rays in the layer are parabolas. Rays that come down at less than $\sqrt{2\Delta n} = 0.333^\circ$ turn back up above the road, so from an eye \qty{1.5}{m} up the wet patch begins about \qty{290}{m} ahead.
- A pendulum of \qty{0.200}{kg} and \qty{1.00}{m} that turns from $0$ to $0.50$ in \qty{0.40}{s} has the action $S = \int(T - V)\,\mathrm{d}t = \qty{26.35}{mJ.s}$. Turning at a steady rate gives \qty{30.21}{mJ.s}. The Euler-Lagrange equation of $S$ is Newton's law, and its first integral is the energy.
- On two cardboard tracks to an end \qty{0.40}{m} lower and \qty{0.80}{m} along, a rolling marble takes \qty{0.603}{s} on the cycloid and \qty{0.756}{s} on the straight ramp. The ratio, $1.253$, depends neither on $g$ nor on the rolling. Simulated readings timed with a phone give $1.259$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $y(x)$ | the path, as the depth of a track below the start | @sec:var-functionals |
| $J[y]$ | the functional, one number for each whole path | @sec:var-functionals |
| $F(x, y, y')$ | the integrand of the functional $J[y]$ | @sec:var-functionals |
| $y'$ | the slope of the path | @sec:var-functionals |
| $L[y]$ | the length of a curve | @sec:var-functionals |
| $z(x)$ | the height of a hanging chain | @sec:var-functionals |
| $\mu$ | the mass per unit length of a chain | @sec:var-functionals |
| $U[z]$ | the potential energy of a hanging chain | @sec:var-functionals |
| $T[y]$ | the travel time along a path, of a bead or of light | @sec:var-functionals |
| $a$ | the sag of a trial track, or the catenary constant | @sec:var-functionals |
| $\eta(x)$ | the change of the path, zero at both ends | @sec:var-functionals |
| $\varepsilon$ | the size of the change $\varepsilon\eta$ | @sec:var-functionals |
| $\delta J$ | the first variation of $J$ | @sec:var-euler-lagrange |
| $C$ | the constant of a first integral | @sec:var-euler-lagrange |
| $R$ | the radius of the wheel that rolls out the cycloid | @sec:var-brachistochrone |
| $\phi$ | the angle through which the wheel has turned | @sec:var-brachistochrone |
| $\lambda$ | the Lagrange multiplier | @sec:var-constraints |
| $K[y]$ | the constraint functional, held at a fixed value $K_0$ | @sec:var-constraints |
| $G(x, y, y')$ | the integrand of the constraint functional $K[y]$ | @sec:var-constraints |
| $Z$ | the height of a chain above a shifted level, $z - \lambda/(\mu g)$ | @sec:var-constraints |
| $\ell$ | the length of a chain, a loop or a pendulum | @sec:var-constraints |
| $\gamma$ | the surface tension of a soap film | @sec:var-constraints |
| $n$ | the refractive index | @sec:var-fermat |
| $\theta_1$ | the angle of a ray from the normal in the first medium | @sec:var-fermat |
| $\theta_2$ | the angle of a ray from the normal in the second medium | @sec:var-fermat |
| $\alpha$ | the angle of a ray above or below the horizontal | @sec:var-fermat |
| $S[\theta]$ | the action $\int (T - V)\,\mathrm{d}t$ of a motion | @sec:var-action |
| $L$ | the Lagrangian $T - V$ | @sec:var-action |
| $\theta$ | the angle of the pendulum from the vertical | @sec:var-action |
