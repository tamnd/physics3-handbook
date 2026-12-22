---
title: Drag and terminal speed
---

A stone dropped from a bridge falls faster and faster, but a raindrop, a coffee filter or a skydiver soon falls at a steady speed. The air pushes back on a moving body, and the push grows with the speed until it matches the weight. How soon does that happen, and how far has the body fallen by then? Newton's second law answers with a first-order equation for the speed. The equation is linear or not, depending on how the drag grows.

## Two laws of drag

A body of mass $m$ falls at the speed $v$ through still air. It feels its weight $mg$ down and the drag $F(v)$ up (@fig:fod-filter), so $m\,\mathrm{d}v/\mathrm{d}t = mg - F(v)$. Two forms of $F$ cover most cases. A small body that moves slowly through a sticky fluid, such as a droplet of fog, feels a drag in proportion to the speed, $F = bv$. For a sphere of radius $r$ in a fluid of viscosity $\eta$, Stokes' law gives $b = 6\pi\eta r$. A larger or faster body must push the air aside, and its drag grows as the square of the speed:
$$ F = cv^2 , \qquad c = \tfrac12 C_\mathrm{d}\,\rho_\mathrm{air}A , $$
with the area $A$ that the body shows to the flow, the density of the air $\rho_\mathrm{air}$, and a drag coefficient $C_\mathrm{d}$ near 1 for a blunt body. The Reynolds number $\rho_\mathrm{air}vd/\eta$ of a body of size $d$ decides between the two. The linear law holds when it is well below 1, and the square law for values from about $10^3$ to $10^5$. A coffee filter of \qty{0.10}{m} at \qty{1.2}{m/s} in air with $\eta = \qty{1.8e-5}{Pa.s}$ has about 8000.

With linear drag the equation $\mathrm{d}v/\mathrm{d}t = g - (b/m)v$ is the RC equation @eq:fod-rc in other letters. From rest,
$$ v = v_\mathrm{t}\left(1 - e^{-t/\tau}\right) , \qquad v_\mathrm{t} = \frac{mg}{b} , \quad \tau = \frac{m}{b} = \frac{v_\mathrm{t}}{g} . $$ {#eq:fod-linear-drag}
The *terminal speed* $v_\mathrm{t}$ is the speed at which the drag equals the weight. The time constant $v_\mathrm{t}/g$ is the time that free fall would take to reach it.

## Quadratic drag

With $F = cv^2$ the speed obeys
$$ \frac{\mathrm{d}v}{\mathrm{d}t} = g\left(1 - \frac{v^2}{v_\mathrm{t}^2}\right) , \qquad v_\mathrm{t} = \sqrt{\frac{mg}{c}} . $$ {#eq:fod-quadratic-drag}
The square makes the equation nonlinear, but it is separable. The constant $v = v_\mathrm{t}$ is a solution, and no other solution can cross it. So a body dropped from rest always stays below $v_\mathrm{t}$. With $w = v/v_\mathrm{t}$, @eq:fod-separation gives
$$ \int_0^{w} \frac{\mathrm{d}w'}{1 - w'^2} = \frac{gt}{v_\mathrm{t}} . $$
Partial fractions split the integrand into $\tfrac12\bigl(1/(1 - w') + 1/(1 + w')\bigr)$. The integral is then $\tfrac12\ln\bigl((1 + w)/(1 - w)\bigr)$, which is $\operatorname{artanh} w$, the inverse of the hyperbolic tangent. So
$$ v(t) = v_\mathrm{t}\tanh\frac{gt}{v_\mathrm{t}} . $$ {#eq:fod-tanh}
At first $\tanh x \approx x$ and $v \approx gt$: the drag is still small, and the body falls almost freely. Much later $\tanh x \to 1$, and the speed is $v_\mathrm{t}$. The speed reaches the fraction $w$ of $v_\mathrm{t}$ at the time $(v_\mathrm{t}/g)\operatorname{artanh} w$. For $w = 0.95$ that is $1.832\,v_\mathrm{t}/g$. Linear drag with the same terminal speed needs longer, $(v_\mathrm{t}/g)\ln 20 = 2.996\,v_\mathrm{t}/g$. The square law is weak at low speed, so the body falls almost freely for longer and then levels off sooner (@fig:fod-drag a).

The distance fallen is the integral of the speed. The integral of $\tanh x$ is $\ln\cosh x$, so
$$ z(t) = \frac{v_\mathrm{t}^2}{g}\,\ln\cosh\frac{gt}{v_\mathrm{t}} . $$ {#eq:fod-drag-distance}
After a long time $\cosh x \approx e^x/2$, and $z \approx v_\mathrm{t}t - (v_\mathrm{t}^2/g)\ln 2$. The body then moves as if it had had the terminal speed from the start, but it is $(v_\mathrm{t}^2/g)\ln 2$ behind (@fig:fod-drag b).

::: figure fig:fod-drag {fig=f3-12-drag width=1 interactive=terminal-speed}
The fall of the coffee filter of @ex:fod-filter from rest, with $v_\mathrm{t} = \qty{1.20}{m/s}$. (a) The speed: free fall (dashed), linear drag @eq:fod-linear-drag, and quadratic drag @eq:fod-tanh (accent), both with the same terminal speed (dashed level). The dots mark 95 percent of $v_\mathrm{t}$, at \qty{0.224}{s} with quadratic and \qty{0.366}{s} with linear drag. (b) The distance fallen with quadratic drag, @eq:fod-drag-distance, its straight line at long times (dashed) and the line $v_\mathrm{t}t$ (dotted), \qty{0.102}{m} ahead.
:::

::: figure fig:fod-filter {fig=f3-12-filter width=0.5}
The weight $mg$ and the drag $cv^2$ on a falling coffee filter at three moments: at release the drag is zero; at $0.7\,v_\mathrm{t}$ it is $0.49\,mg$; at $v_\mathrm{t}$ it equals the weight, and the filter falls at a steady speed.
:::

::: example ex:fod-filter (A falling coffee filter)
A paper coffee filter of mass \qty{0.90}{g} is dropped from rest, bottom first (@fig:fod-filter). It passes a mark \qty{0.30}{m} below the point of release, and a second mark \qty{1.20}{m} lower \qty{1.00}{s} later. Find its terminal speed and the drag constant $c$. How long does it take to reach 95 percent of the terminal speed, and how far has it fallen by then?

*Estimate.* If the filter falls at a steady speed between the marks, $v_\mathrm{t} = \qty{1.20}{m/s}$. Free fall would reach it in $v_\mathrm{t}/g = \qty{0.12}{s}$. With drag it takes longer, a few tenths of a second.

*Terminal speed.* $v_\mathrm{t} = \qty{1.20}{m}/\qty{1.00}{s} = \qty{1.20}{m/s}$. The check below shows that the filter is close to it at the first mark.

*Drag constant.* With $g = \const{g}$, $c = mg/v_\mathrm{t}^2 = (\qty{9.0e-4}{kg})(\const{g})/(\qty{1.20}{m/s})^2 = \qty{6.131e-3}{kg/m}$.

*Time.* With $v_\mathrm{t}/g = \qty{0.12232}{s}$ and $\operatorname{artanh} 0.95 = 1.83178$, the time is $t_{95} = \qty{0.2241}{s}$.

*Distance.* By @eq:fod-drag-distance, $z = (v_\mathrm{t}^2/g)\ln\cosh 1.83178 = \qty{0.14679}{m} \times 1.16395 = \qty{0.1709}{m}$.

*Check.* At the first mark, $\ln\cosh(gt/v_\mathrm{t}) = \qty{0.30}{m}/\qty{0.14679}{m} = 2.0437$, so $\cosh = 7.720$ and $\tanh = 0.9916$: the filter is within 1 percent of $v_\mathrm{t}$ there, and the timing between the marks measures $v_\mathrm{t}$. Linear drag with the same terminal speed would need \qty{0.3665}{s} to reach 95 percent. The units of $c$ are those of a force per square of a speed, $\unit{N}/(\unit{m/s})^2 = \unit{kg/m}$.
:::

A heavier body of the same shape has a higher terminal speed, in proportion to $\sqrt{m}$. Two filters nested together reach $\sqrt2 \times \qty{1.20}{m/s} = \qty{1.70}{m/s}$. A stone has a terminal speed of tens of metres per second, and over the height of a bridge it hardly feels the drag. That is why a stone and a sheet of paper fall alike only where there is no air.

::: check chk:fod-drag
1. What are the units of $b$ in $F = bv$ and of $c$ in $F = cv^2$?
2. A ball has the terminal speed \qty{30}{m/s}. How long would free fall take to reach that speed?
3. By what factor does the terminal speed change if the mass is four times as large and the shape the same, with quadratic drag? With linear drag?
4. Why does the curve of linear drag in @fig:fod-drag a lie below that of quadratic drag at all times, although both have the same terminal speed?
:::
