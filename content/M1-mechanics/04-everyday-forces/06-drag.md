---
title: Drag
---

Drop a stone and a paper coffee filter, and the stone is on the floor while the filter still drifts down. The difference is the air. A body that moves through air or water pushes the fluid out of its way, and the fluid pushes back. This force is drag. It points against the velocity of the body relative to the fluid, and it grows with the speed. Drag sets the top speed of a falling raindrop, of a skydiver and of the coffee filters of the Predict question.

## Two laws of drag

The **drag force** $\mathbf{F}_D$ on a body points against its velocity relative to the fluid. Its size depends on the speed $v$, on the size and the shape of the body, and on the fluid. No single formula covers all cases, but two simple laws cover the two ends of the range.

::: model mod:drag (Linear and quadratic drag) {lean="none: two empirical models; the evidence is the raindrop data of Gunn and Kinzer and the filter lab"}
For a small body that moves slowly, the drag is linear in the speed:
$$ F_D = bv. $$ {#eq:drag-linear}
For a sphere of diameter $d$ in a fluid of [viscosity]{.idx} $\eta$, [Stokes]{.idx key="Stokes' law"} found $b = 3\pi\eta d$. For a large body that moves fast, the drag is quadratic in the speed:
$$ F_D = \tfrac12 C_\mathrm{D}\rho A v^2. $$ {#eq:drag-quadratic}
Here $\rho$ is the density of the fluid, $A$ is the area of the body seen from the front, and the [drag coefficient]{.idx} $C_\mathrm{D}$ is a number that depends on the shape. For a sphere $C_\mathrm{D} \approx 0.47$, and for a falling person $C_\mathrm{D}$ is about 0.6 to 1. The models assume a body in a fluid at rest far from it, with a steady flow around it.
:::

The two laws come from two different processes. [Linear drag]{.idx} comes from the viscosity of the fluid: the layers of fluid near the body slide past each other, and they resist the sliding, as honey does. [Quadratic drag]{.idx} comes from the inertia of the fluid: each second the body pushes a fluid mass $\rho A v$ to a speed of the order $v$, and this takes a force of the order $\rho A v^2$. @fig:stokes-vs-quadratic compares the two laws for a ball of 1 cm in air.

::: figure fig:stokes-vs-quadratic {fig=m1-04-stokes-vs-quadratic width=0.85}
The drag on a ball of diameter 1 cm in air, against the speed, on logarithmic axes. Linear (Stokes) drag $3\pi\eta d v$ has the slope 1, and quadratic drag $\tfrac12 C_\mathrm{D}\rho A v^2$ with $C_\mathrm{D} = 0.47$ has the slope 2. The two are equal at 7.7 cm/s. Above this speed quadratic drag is the larger of the two. It is the correct law only above about 1.5 m/s, where $\mathrm{Re}$ is more than $10^3$.
:::

Which law applies? The ratio of quadratic to linear drag for a sphere is
$$ \frac{\tfrac12 C_\mathrm{D}\rho\,(\pi d^2/4)\,v^2}{3\pi\eta d v} = \frac{C_\mathrm{D}}{24}\,\frac{\rho v d}{\eta}. $$
The number $\mathrm{Re} = \rho v d/\eta$ is the [Reynolds number]{.idx}. It has no unit, and it compares the inertia of the fluid with its viscosity. For $\mathrm{Re}$ much less than 1 the drag is linear. For $\mathrm{Re}$ from about $10^3$ to $10^5$ the drag is quadratic with a steady $C_\mathrm{D}$. In between, neither law is exact. @fig:reynolds-scale places some moving bodies on this scale. A bacterium lives at $\mathrm{Re} \approx 3 \times 10^{-5}$, where inertia does not count and it stops at once when it stops swimming. A cyclist, a ball and a car live at $\mathrm{Re}$ of $10^5$ to $10^6$, where drag is quadratic. Volume M5, on fluids, is the home of the Reynolds number and of the flow around bodies.

::: figure fig:reynolds-scale {fig=m1-04-reynolds-scale width=1.0}
Moving bodies on a logarithmic scale of the Reynolds number $\mathrm{Re} = \rho v d/\eta$. From left to right: a swimming bacterium ($3 \times 10^{-5}$), a drop of fog ($0.016$), a raindrop of 0.1 mm (1.8), a raindrop of 2 mm (860). Then a tennis ball at 30 m/s ($1.3 \times 10^5$), a cyclist ($3 \times 10^5$) and a plane in flight ($7 \times 10^7$). Linear drag holds at the left, quadratic drag in the middle and at the right.
:::

## Terminal speed

Drop a body from rest. At first it is slow, so the drag is small, and it falls with the acceleration $g$. As it gains speed the drag grows, and the net force gets smaller. The body approaches the speed at which the drag equals the weight. The net force is then zero, and the body falls at a constant speed. This speed is the **terminal speed** $v_t$.

For quadratic drag, $mg = \tfrac12 C_\mathrm{D}\rho A v_t^2$ gives
$$ v_t = \sqrt{\frac{2mg}{C_\mathrm{D}\rho A}}. $$ {#eq:terminal-speed}
A heavy body with a small area falls fast. For linear drag, $mg = bv_t$ gives $v_t = mg/b$.

This answers the Predict question. A stack of four coffee filters has four times the weight of one filter, and the same shape and area. With quadratic drag its terminal speed is $\sqrt{4} = 2$ times as large. The filters reach their terminal speed early in the fall, so the stack falls from 2 m in a little more than half the time: the model gives 1.07 s against 1.90 s. @lab:coffee-filters tests this with 1 to 5 filters.

## The fall with quadratic drag

Take the axis $y$ down, so that $v > 0$ is the speed of the fall. Write the drag as $F_D = Bv^2$ with $B = \tfrac12 C_\mathrm{D}\rho A$, so that $v_t = \sqrt{mg/B}$. Newton's second law gives
$$ m\dot{v} = mg - Bv^2, \qquad \dot{v} = g\left(1 - \frac{v^2}{v_t^2}\right). $$ {#eq:fall-drag}

::: derivation der:fall-quadratic-drag (The fall from rest with quadratic drag)
<!-- phb:allow U003, U004 u = v/v_t is a pure number, not a speed -->
Separate the variables in @eq:fall-drag: $\mathrm{d}v/(1 - v^2/v_t^2) = g\,\mathrm{d}t$. With $u = v/v_t$ the left side is $v_t\,\mathrm{d}u/(1 - u^2)$, and $\int_0^u \mathrm{d}u'/(1 - u'^2) = \operatorname{artanh} u$ for $0 \le u < 1$. With $v = 0$ at $t = 0$, this gives $v_t \operatorname{artanh}(v/v_t) = gt$, so
$$ v(t) = v_t \tanh\frac{gt}{v_t}. $$ {#eq:fall-tanh}
<!-- phb:allow U003, U004 z = gt/v_t is a pure number, not a length -->
The argument $gt/v_t$ has no unit, because $v_t/g$ is a time. For small $t$, $\tanh z \approx z$ and $v \approx gt$, the free fall. For large $t$, $\tanh z \to 1$ and $v \to v_t$.
:::

The time $v_t/g$ sets the scale of the fall. After $2v_t/g$ the speed is $\tanh 2 = 96$ percent of $v_t$, and after $3v_t/g$ it is 99.5 percent. Integrate once more and the distance fallen is $y = (v_t^2/g)\ln\cosh(gt/v_t)$. @fig:fall-with-drag shows the speed for three stacks of coffee filters.

::: figure fig:fall-with-drag {fig=m1-04-fall-with-drag width=0.85 interactive=fall-with-drag}
The speed against time for a fall from rest with quadratic drag, @eq:fall-tanh, for stacks of 1, 2 and 4 coffee filters with $C_\mathrm{D}A = \qty{0.0135}{m^2}$ and 1.0 g for each filter. The terminal speeds are 1.10, 1.55 and 2.20 m/s. The dashed line is free fall, $v = gt$. In the moving figure you set the mass and the area, and the curve and its terminal speed follow.
:::

::: simulation sim:drag-fall (The coffee filters, step by step) {sim=trajectory}
The program `sims/M1/trajectory` of Chapter 2 also drops the coffee filters. With $C_\mathrm{D}A = \qty{0.0135}{m^2}$, \qty{1.0}{g} for each filter and air of \qty{1.204}{kg/m^3}, it gives the terminal speeds 1.10, 1.55, 1.90, 2.20 and 2.46 m/s for 1 to 5 filters. A fall from \qty{2}{m} takes \qty{1.90}{s} for one filter and \qty{1.07}{s} for four, and five filters move at 98 percent of $v_t$ after \qty{1}{m}. The speeds of the steps agree with @eq:fall-tanh to about $10^{-10}$ m/s. Change the mass with the flag `-filter-mass`, the area with `-cda` and the height with `-height`.
:::

For linear drag, the same equation with $bv$ in place of $Bv^2$ gives $v = v_t\,(1 - e^{-t/\tau})$ with $\tau = m/b$ and $v_t = g\tau$. Chapter 3 solved this equation for a constant force with linear drag.

::: example ex:skydiver (A skydiver and a raindrop)
Find the terminal speed of a [skydiver]{.idx} of 80 kg, with her gear, who falls flat with $C_\mathrm{D} = 0.60$ and $A = \qty{0.70}{m^2}$, in air of density $\qty{1.20}{kg/m^3}$. Then find the terminal speed of a raindrop of diameter $d = \qty{2.0}{mm}$, with the drag coefficient 0.50. Take $g = \const{g}$.

@fig:ex-skydiver-fbd shows the two forces at the terminal speed: the weight down and the drag up, equal in size. For the skydiver, $C_\mathrm{D}A = 0.60 \times \qty{0.70}{m^2} = \qty{0.42}{m^2}$, and @eq:terminal-speed gives
$$ v_t = \sqrt{\frac{2 \times \qty{80}{kg} \times \const{g}}{0.60 \times \qty{1.20}{kg/m^3} \times \qty{0.70}{m^2}}} = \qty{56}{m/s}, $$
about 200 km/h. The time scale is $v_t/g = \qty{5.7}{s}$, so she reaches 96 percent of $v_t$ after 11 s, and by then she has fallen about 420 m.

The raindrop has the mass $m = \rho_\text{water}\pi d^3/6 = \qty{998}{kg/m^3} \times \pi \times (\qty{2.0e-3}{m})^3/6 = \qty{4.18e-6}{kg}$ and the area $A = \pi d^2/4 = \qty{3.14e-6}{m^2}$. Then
$$ v_t = \sqrt{\frac{2 \times \qty{4.18e-6}{kg} \times \const{g}}{0.50 \times \qty{1.20}{kg/m^3} \times \qty{3.14e-6}{m^2}}} = \qty{6.6}{m/s}. $$
Measured drops of this size fall at 6.5 m/s. The time scale is $v_t/g = \qty{0.67}{s}$, so a raindrop from a cloud at $h = \qty{1}{km}$ falls almost all the way at its terminal speed. Without drag it would hit the ground at $\sqrt{2gh} = \qty{140}{m/s}$.
:::

::: figure fig:ex-skydiver-fbd {fig=m1-04-ex-skydiver-fbd width=0.7}
@ex:skydiver. The free-body diagrams at the terminal speed, not to the same scale. (a) The skydiver, flat, with her weight of 785 N and an equal drag up. (b) The raindrop of 2 mm, with its weight of $\qty{4.1e-5}{N}$ and an equal drag up.
:::

## Raindrops

In 1949 [Ross Gunn and Gilbert Kinzer]{.idx key="Gunn and Kinzer"} measured the terminal speed of water drops in still air, for diameters from 0.1 mm to 5.8 mm [@gunn1949]. They charged each drop and timed it as it fell through two rings that sensed the charge, after a fall long enough to reach the terminal speed. Their table is still the standard data. @fig:raindrop-vt compares it with the two laws of drag.

::: figure fig:raindrop-vt {fig=m1-04-raindrop-vt width=0.9}
The terminal speed of water drops in still air at 20 °C and $\const[4]{atm}$ against their diameter: the 34 values of Gunn and Kinzer [@gunn1949]. The error bars of 0.7 percent show the accuracy that the paper gives, and most are smaller than the dots. The models: linear (Stokes) drag, which fits only below 0.1 mm and rises off the graph, and quadratic drag with $C_\mathrm{D} = 0.5$, which fits within 2 percent from about 2 mm to 3 mm. Larger drops flatten as they fall, so their drag grows faster and the speed levels off at 9.2 m/s.
:::

The data show the two laws and their limits. The smallest drops, at $\mathrm{Re} \approx 2$, fall a little slower than the Stokes law says, because inertia starts to add to the drag. A drop of 1 mm already falls at 4.0 m/s, while the Stokes law gives 30 m/s. From about 2 mm to 3 mm the quadratic law with $C_\mathrm{D} = 0.5$ fits within 2 percent, and $v_t$ grows as $\sqrt{d}$, as @eq:terminal-speed says for a sphere. Smaller drops have a smaller Reynolds number and a larger drag coefficient. At 1 mm, $C_\mathrm{D}$ is about 0.67 (@exr:raindrops), and the model with $C_\mathrm{D} = 0.5$ gives a speed that is 16 percent too high. Above 3 mm the drops flatten into the shape of a bun, their area grows, and the speed levels off near 9 m/s. Drops much larger than 6 mm are rare, because they break up as they fall. Many drawings show raindrops in the shape of a tear, and they are wrong.

::: check chk:drag
1. A ball falls at its terminal speed. What is the net force on it? Does it still accelerate?
2. With quadratic drag, by what factor does the terminal speed change when the mass of a body is four times as large and its shape and size stay the same?
3. A ball of 1 cm moves through air at 10 m/s. Which law of drag applies, and why?
4. A skydiver changes from flat to head down and halves her area. By what factor does her terminal speed change, if $C_\mathrm{D}$ stays the same?
:::
