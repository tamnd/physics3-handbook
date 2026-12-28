---
title: Light takes the quickest path
---

A lamp hangs \qty{1.20}{m} above a garden pond, and a pebble lies \qty{0.80}{m} deep and \qty{1.50}{m} farther along. You see the pebble because light from the lamp reaches it. Light runs straight in the air and straight in the water, but it bends where it crosses the surface. Why does it cross at one place and not at another? The answer is the oldest functional in physics: the time that light takes along a path.

## The time of a ray

In a medium of index $n$ light moves at the speed $c/n$. A piece $\mathrm{d}s$ of a path takes the time $n\,\mathrm{d}s/c$, so a whole path takes
$$ T = \frac{1}{c}\int n\,\mathrm{d}s . $$ {#eq:var-light-time}
This is a functional, like the time of the bead in @eq:var-time. There the speed grew with the depth as $\sqrt{2gy}$; here it is $c/n$, and $n$ may change from place to place.

Fermat stated in 1662 that light goes from one point to another along the path of least time [@fermat1891]. The modern form says stationary, not least. The rule that the path of a ray makes @eq:var-light-time stationary among the paths with the same ends is **Fermat's principle**. In one medium the time is the length divided by $c/n$, and the stationary path is the straight line of @sec:var-euler-lagrange. In two media the path is two straight pieces, joined at the surface.

The principle does not say that light tries the paths and picks one. The light obeys the rules of waves at each point, and a path that obeys them makes the time stationary. In the same way the pendulum of @sec:var-action obeys Newton's law at each instant and makes its action stationary. E3, Chapter 2, tells how the waves do it.

## Snell's law from one number

When the ray is two straight pieces, the whole path is fixed by one number: the point $x$ where it meets the surface (@fig:var-snell). Put the lamp at the height $a$ above the surface and the pebble at the depth $b$ below it, a distance $D$ farther along. The time is
$$ T(x) = \frac{n_1\sqrt{a^2 + x^2} + n_2\sqrt{b^2 + (D - x)^2}}{c} , $$
and the functional has become a function of one variable. Its derivative is zero where
$$ \frac{n_1x}{\sqrt{a^2 + x^2}} = \frac{n_2(D - x)}{\sqrt{b^2 + (D - x)^2}} , \qquad n_1\sin\theta_1 = n_2\sin\theta_2 , $$ {#eq:var-snell}
with $\theta_1$ and $\theta_2$ the angles of the two pieces from the upright line. This is Snell's law of refraction. A larger index makes the ray steeper, nearer the upright line, so that it spends less of its path in the slow medium.

::: example ex:var-pebble (The ray from the lamp to the pebble)
*Problem.* The lamp is $a = \qty{1.20}{m}$ above the pond, and the pebble $b = \qty{0.80}{m}$ deep and $D = \qty{1.50}{m}$ along. Water has $n_2 = 1.333$ and air $n_1 = 1.000$. Find where the ray enters the water, its two angles, and how much faster it is than the straight line.

*Estimate.* The straight line from the lamp to the pebble meets the surface at $x = Da/(a + b) = \qty{0.90}{m}$. Light is slower in the water, so the ray should enter farther along, to make its path in the water shorter.

*Solution.* Halving the interval from $x = 0$ to $x = D$ on the sign of $\mathrm{d}T/\mathrm{d}x$ gives $x = \qty{1.047}{m}$. The piece in the air is \qty{1.592}{m} long and makes $\theta_1 = 41.1^\circ$ with the upright line. The piece in the water is \qty{0.920}{m} long and makes $\theta_2 = 29.5^\circ$. The time is
$$ T = \frac{1.592\ \unit{m} + 1.333\times 0.920\ \unit{m}}{\qty{2.998e8}{m/s}} = \qty{9.400}{ns} . $$
The straight line takes \qty{9.450}{ns}, \qty{50}{ps} longer.

*Check.* $n_1\sin\theta_1 = 0.657$ and $n_2\sin\theta_2 = 1.333\times 0.493 = 0.657$, so Snell's law holds. The ray enters \qty{15}{cm} beyond the straight line, as the estimate said. Moving the entry point by \qty{5}{cm} from the best place changes the time by only \qty{6}{ps}. A change of the first order in the path gives a change of the second order in the time.
:::

::: figure fig:var-snell {fig=f4-13-snell width=1}
The ray from a lamp to a pebble in a pond. (a) The lamp \qty{1.20}{m} above the water and the pebble \qty{0.80}{m} deep and \qty{1.50}{m} along. The ray (accent) enters at \qty{1.047}{m}, at $41.1^\circ$ from the upright line in the air and $29.5^\circ$ in the water. The straight line (dashed) enters at \qty{0.90}{m}. (b) The time $T$ against the entry point $x$, from \qty{9.40}{ns} at the best point. The curve is flat there; the straight line, \qty{50}{ps} slower, is marked.
:::

## Light in layers

Air over a road, or water with salt dissolved in it, has an index that changes with the height $y$. Then the ray bends all the time. Describe the ray by its height $y(x)$, so that $\mathrm{d}s = \sqrt{1 + y'^2}\,\mathrm{d}x$ and
$$ T[y] = \frac{1}{c}\int n(y)\sqrt{1 + y'^2}\,\mathrm{d}x . $$
The integrand holds no $x$, so the first integral @eq:var-first-integral-x applies. With $F = n\sqrt{1 + y'^2}$ it gives $F - y'\,\partial F/\partial y' = n/\sqrt{1 + y'^2} = C$. Write $\alpha$ for the angle of the ray above or below the level, so that $\cos\alpha = 1/\sqrt{1 + y'^2}$:
$$ n(y)\cos\alpha = C . $$ {#eq:var-ray-layers}
Along the whole ray the index times the cosine of its slope stays the same. At a sharp step from $n_1$ to $n_2$ the angle from the upright line is $90^\circ - \alpha$, and @eq:var-ray-layers is Snell's law again. Where $n$ grows, $\cos\alpha$ must shrink, so the ray turns away from the level and toward the higher index.

The bead of the brachistochrone is such a ray. Its time @eq:var-time is @eq:var-light-time with $n$ in proportion to $1/\sqrt{y}$, a medium that gets faster with depth. Then @eq:var-ray-layers says that $\cos\alpha$ grows as $\sqrt{y}$. On the cycloid $\cos^2\alpha = 1/(1 + y'^2) = y/2R$ by @eq:var-brach-first, and $\cos\alpha/\sqrt{y} = 1/\sqrt{2R}$ is the same at every point. Johann Bernoulli solved his own problem this way in 1697 [@bernoulli1697]. He cut the fall into thin layers and let the bead bend from layer to layer by Snell's law (@fig:var-layers).

::: figure fig:var-layers {fig=f4-13-layers width=0.8}
Johann Bernoulli's way to the brachistochrone. The fall is cut into eight layers, each with the speed $\sqrt{2gy}$ at its middle, faster with depth. A ray that obeys Snell's law at each boundary (ink) bends toward the level as it goes down, and it lies close to the cycloid through the same ends (accent). The angle $\theta$ from the upright line grows layer by layer, with $\sin\theta/\sqrt{y}$ the same in every layer.
:::

## A mirage over a hot road

On a sunny day the road ahead looks wet, and the wet patch moves away as you drive. The air right above the asphalt is hot, so its density and its index are lower than in the air above. Take the air touching the road at \qty{45}{°C} and the air above a layer \qty{20}{cm} thick at \qty{25}{°C}. The index of air is $1 + 2.93\times 10^{-4}$ at \qty{0}{°C}, and $n - 1$ goes as the density, as $1/T$ at a fixed pressure. That gives $n - 1 = 2.684\times 10^{-4}$ above the layer and $2.516\times 10^{-4}$ at the road, a difference of only $\Delta n = 1.69\times 10^{-5}$.

Let $n^2$ grow in proportion to the height across the layer, from $n_\text{road}^2$ at the road to $n_\text{top}^2$ at its top. Square @eq:var-ray-layers as $n^2 = C^2(1 + y'^2)$ and take $\mathrm{d}/\mathrm{d}x$ of both sides:
$$ \frac{\mathrm{d}(n^2)}{\mathrm{d}y}\,y' = 2C^2y'y'' , \qquad y'' = \frac{n_\text{top}^2 - n_\text{road}^2}{2hC^2} \approx \frac{\Delta n}{h} . $$ {#eq:var-mirage-parabola}
The bend is the same everywhere in the layer, so every ray in it is a parabola, like the path of a ball thrown in the air. For the road $y'' = \qty{8.4e-5}{m^{-1}}$, a curve of radius \qty{11.9}{km}.

A ray that grazes the road and turns back up there meets the top of the layer \qty{68.9}{m} from its lowest point, at the slope $\sqrt{2\Delta n} = \qty{5.81e-3}{rad}$, or $0.333^\circ$. Any ray that comes down more gently turns above the road and goes back up to the sky. From an eye \qty{1.5}{m} up, a ray at $0.333^\circ$ below the level reaches the layer after \qty{224}{m}, so the wet patch begins about \qty{290}{m} ahead (@fig:var-mirage). What looks like water is the sky, seen along rays that turned in the layer. E3, Chapter 2, meets the same mirage by cutting the air into thin flat layers.

::: figure fig:var-mirage {fig=f4-13-mirage width=1}
A mirage over a road at \qty{45}{°C}, under air at \qty{25}{°C}. (a) The index $n - 1$ against the height: smaller in the hot layer, \qty{20}{cm} thick (shaded), than above it. (b) Rays from an eye \qty{1.5}{m} up, at $0.20^\circ$, $0.25^\circ$, $0.30^\circ$ and $0.40^\circ$ below the level. In the layer each is a parabola. The first three turn at heights of \qty{13}{cm}, \qty{9}{cm} and \qty{4}{cm} and go back up; the last reaches the road. The heights are stretched about 100 times against the lengths.
:::

::: check chk:var-fermat
1. A ray in water meets the surface at $40^\circ$ from the upright line. Find the angle at which it leaves into the air.
2. Use @eq:var-ray-layers to show that a ray in water cannot leave into the air if it meets the surface at more than $48.6^\circ$ from the upright line.
3. In @ex:var-pebble the time changes by \qty{6}{ps} for \qty{5}{cm}. Estimate the change for \qty{10}{cm} without a program.
:::
