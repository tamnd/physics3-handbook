---
title: Slow flows
---

Dip one spoon in honey and another in water, and hold both over a plate. The water leaves its spoon in a moment, in drops. The honey hangs in a thread that thins slowly and takes many seconds to let go. Honey is only about forty percent denser than water, so its weight cannot explain the difference. Something inside the honey resists the flow itself. What is it, and why does it rule the life of the smallest swimmers?

## Layers that slide

Picture a liquid as a stack of thin layers, like the pages of a book lying flat. When the liquid flows, the layers slide over one another. Each layer drags on its neighbours, as two sheets of paper drag when you slide one across the other. This drag inside a liquid is its *viscosity*.

The cleanest way to measure it is with two flat plates and a thin layer of liquid between them (@fig:srf-layers). Keep the lower plate still and pull the upper one sideways at the speed $v$. The liquid touching each plate moves with that plate, and in between the speed grows evenly from $0$ to $v$. To keep the upper plate moving you must pull it. The force grows with its area $A$ and its speed, and falls with the gap $d$:
$$ F = \frac{\eta A v}{d} . $$ {#eq:srf-viscosity}
The factor $\eta$ is the viscosity of the liquid, in pascal seconds. A large $\eta$ means a thick, slow liquid.

::: figure fig:srf-layers {fig=b1-08-layers width=0.7}
A liquid between a plate at rest and a plate pulled sideways at the speed $v$ with the force $F$. The arrows show the speed of the liquid at each height. It grows evenly from zero at the lower plate to $v$ at the upper plate, across the gap $d$.
:::

@tbl:srf-viscosity gives some values. The values for water come from the data set `water-properties` [@lemmon2026; @huber2009]. The others are typical: honey and oil change from one jar to the next, and with the temperature.

| Fluid | $\eta$ (Pa s) |
| --- | --- |
| air, 20 °C | 1.81e-5 |
| water, 0 °C | 1.79e-3 |
| water, 20 °C | 1.00e-3 |
| water, 60 °C | 4.66e-4 |
| water, 100 °C | 2.82e-4 |
| olive oil, 20 °C | about 0.08 |
| glycerin, 20 °C | about 1.4 |
| honey, 20 °C | about 10 |

: Viscosities of some fluids. The water rows are read from the extract `water-surface.csv`; the other rows are typical values. {#tbl:srf-viscosity}

Honey is ten thousand times as viscous as water, but only about forty percent heavier. So a jar of honey is thick, not heavy. Water itself thins as it warms: from $\qty{20}{°C}$ to $\qty{60}{°C}$ its viscosity falls by a factor of 2.15. Hot water runs faster through a coffee filter and into the fibres of a dirty cloth.

## When viscosity wins

A swimmer who stops kicking glides on for a body length or more. A bacterium that stops beating its tail stops at once. Both move through the same water. The difference lies in a single number that compares the push of the moving water with the drag of its viscosity.

A body of size $L$ that moves at the speed $v$ through a fluid of density $\rho$ must shove fluid aside. That push grows as $\rho v^2$. The viscous drag on it grows as $\eta v/L$, like the force of @eq:srf-viscosity for each square metre. Their ratio is the *Reynolds number*,
$$ \mathrm{Re} = \frac{\rho v L}{\eta} . $$ {#eq:srf-reynolds}
Reynolds found in 1883 that this ratio decides when the flow in a pipe turns from smooth to churning [@reynolds1883]. When $\mathrm{Re}$ is large, the push of the fluid rules, and a body coasts. When $\mathrm{Re}$ is far below 1, viscosity rules, and a body stops the moment it stops pushing.

::: example ex:srf-reynolds (A swimmer and a bacterium)
Find the Reynolds number of a swimmer $\qty{2.0}{m}$ long who moves at $\qty{1.5}{m/s}$, and of a bacterium $\qty{2.0}{µm}$ long that swims at $\qty{30}{µm/s}$. Take water at $\qty{20}{°C}$, with $\eta = \qty{1.00e-3}{Pa.s}$.

*Estimate.* For water, $\rho/\eta$ is about $10^6$ seconds for each square metre. The swimmer has $vL$ of about $\qty{3}{m^2/s}$, and the bacterium about $\qty{6e-11}{m^2/s}$.

*Solution.* By @eq:srf-reynolds, for the swimmer
$$ \mathrm{Re} = \frac{\qty{998.2}{kg/m^3} \times \qty{1.5}{m/s} \times \qty{2.0}{m}}{\qty{1.00e-3}{Pa.s}} = 3.0 \times 10^{6} , $$
and for the bacterium
$$ \mathrm{Re} = \frac{\qty{998.2}{kg/m^3} \times \qty{3.0e-5}{m/s} \times \qty{2.0e-6}{m}}{\qty{1.00e-3}{Pa.s}} = 6.0 \times 10^{-5} . $$

*Check.* The two numbers differ by a factor of $5 \times 10^{10}$. For the swimmer, viscosity hardly counts. For the bacterium, the push of the water hardly counts.
:::

@fig:srf-reynolds sets these two beside other swimmers and fliers. A small fish $\qty{5}{cm}$ long at $\qty{10}{cm/s}$ has $\mathrm{Re}$ near 5000. A bee $\qty{1}{cm}$ long that flies at $\qty{3}{m/s}$ through air has $\mathrm{Re}$ near 2000. A drop of fog falling through air has $\mathrm{Re}$ near 0.02. Purcell called the world below $\mathrm{Re} = 1$ "life at low Reynolds number" [@purcell1977]. There, a scallop that only opens and closes its shell gets nowhere: each stroke undoes the last.

::: figure fig:srf-reynolds {fig=b1-08-reynolds width=0.85}
The Reynolds numbers of a bacterium, a falling drop of fog, a bee, a small fish and a swimmer. The log axis runs from $10^{-5}$ to $10^{7}$. Below $\mathrm{Re} = 1$ viscosity rules. Above about 1000 the push of the moving fluid rules.
:::

How far does a bacterium coast? Take it as a sphere of radius $\qty{1}{µm}$ at $\qty{30}{µm/s}$. The drag of the next part gives it a stopping time of $2\rho r^2/(9\eta) = \qty{0.22}{µs}$ (@exr:srf-coast). In that time it moves $\qty{6.7e-12}{m}$, less than the size of an atom.

## Stokes's law

Drop a grain of fine sand into a glass of water. It sinks at a steady, slow speed, and so does a drop of fog in air. In both, the weight is balanced by a drag that depends on the viscosity. Stokes worked out this drag in 1851 for a sphere of radius $r$ that moves slowly at the speed $v$ [@stokes1851]:
$$ F = 6\pi\eta r v . $$ {#eq:srf-stokes}
This is Stokes's law. It holds when the Reynolds number, built with the diameter $2r$, is well below 1. Then the drag grows in step with the speed, not with its square as for a ball kicked through the air.

A sphere that falls through a fluid speeds up until the drag and the buoyancy together balance its weight. Let the sphere have the density $\rho_\mathrm{s}$ and the fluid the density $\rho_\mathrm{f}$. The weight less the buoyancy is $\tfrac{4}{3}\pi r^3(\rho_\mathrm{s} - \rho_\mathrm{f})g$. Setting it equal to the drag of @eq:srf-stokes gives the terminal speed
$$ v_\mathrm{t} = \frac{2(\rho_\mathrm{s} - \rho_\mathrm{f})g r^2}{9\eta} . $$ {#eq:srf-terminal}
The speed grows as the square of the radius. A drop ten times wider falls a hundred times faster, as long as the law still holds.

::: example ex:srf-fog-drop (A drop of fog)
A drop of fog has the radius $\qty{10}{µm}$. Find its terminal speed in air at $\qty{20}{°C}$, with $\eta = \qty{1.81e-5}{Pa.s}$ and the density $\qty{1.20}{kg/m^3}$. Check that Stokes's law holds.

*Estimate.* $g r^2/\eta$ is $10 \times 10^{-10}/(2 \times 10^{-5}) = 5 \times 10^{-5}$ in SI units. Times $2\rho/9$, about 200, that gives about a centimetre each second.

*Solution.* By @eq:srf-terminal,
$$ v_\mathrm{t} = \frac{2 \times (\qty{998.2}{kg/m^3} - \qty{1.20}{kg/m^3}) \times \qty{9.81}{m/s^2} \times (\qty{1.0e-5}{m})^2}{9 \times \qty{1.81e-5}{Pa.s}} = \qty{0.0120}{m/s} . $$
The Reynolds number with the diameter is
$$ \mathrm{Re} = \frac{\qty{1.20}{kg/m^3} \times \qty{0.0120}{m/s} \times \qty{2.0e-5}{m}}{\qty{1.81e-5}{Pa.s}} = 0.016 , $$
well below 1, so the law holds.

*Check.* At $\qty{1.20}{cm/s}$ the drop takes 83 seconds to fall a metre. The slightest updraft of air holds it up, and that is why fog hangs in a valley.
:::

@fig:srf-terminal compares @eq:srf-terminal with the speeds that Gunn and Kinzer measured for drops of water in still air [@gunn1949]. The law fits the smallest drops. A raindrop of $\qty{1}{mm}$ radius falls at $\qty{6.49}{m/s}$, where Stokes's law would give $\qty{120}{m/s}$. Its Reynolds number in air is near 860, and the drag there grows nearly as the square of the speed.

::: figure fig:srf-terminal {fig=b1-08-terminal width=0.85}
The terminal speed of drops of water in still air against their radius, on log axes. The dots are the measurements of @gunn1949, and the line is Stokes's law, @eq:srf-terminal. The drop of fog of @ex:srf-fog-drop is marked. Above a radius of about $\qty{0.05}{mm}$ the drops fall slower than the law.
:::

In water the same law sorts grains by size. A grain of silt of radius $\qty{10}{µm}$, of quartz with the density $\qty{2650}{kg/m^3}$, sinks at $\qty{0.36}{mm/s}$. It falls $\qty{10}{cm}$ in about five minutes. A grain of clay of radius $\qty{1}{µm}$ sinks a hundred times slower and takes nearly eight hours. That is why muddy water from a river clears in a glass over a day. The coarse grains settle at the bottom and the fine ones on top.

The same law measures viscosity. A steel ball of radius $\qty{1.0}{mm}$ falls through glycerin at about $\qty{1}{cm/s}$, and the time it takes between two marks gives $\eta$ (@exr:srf-falling-ball). In honey the ball would be about seven times slower. The honey holds it back by its viscosity, not by its weight.

::: check chk:srf-viscosity
1. A plate of $\qty{0.010}{m^2}$ slides at $\qty{2.0}{cm/s}$ on a layer of olive oil $\qty{0.50}{mm}$ thick. With $\eta = \qty{0.08}{Pa.s}$, what force does it need?
2. By @eq:srf-terminal, how much faster does a drop of fog of radius $\qty{20}{µm}$ fall than one of $\qty{10}{µm}$?
3. Does a grain of silt sink faster in water at $\qty{60}{°C}$ or at $\qty{20}{°C}$? By what factor, if the densities stay the same?
:::
