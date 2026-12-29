---
title: Buoyancy
---

Lift a friend in a swimming pool, and they feel much lighter than on land. A stone held under water also seems lighter in your hand. A ball that you push under the surface springs back up when you let go. The water pushes up on every body in it. Where does this push come from?

## The push from below

Hold a block under water, @fig:flu-block. Its top face, of area $A$, is at the depth $h_1$ below the surface. Its bottom face, of the same area, is at the depth $h_2$. The bottom face is deeper, so by @eq:flu-depth the pressure there is larger. The water pushes down on the top with $p_1 A$ and up on the bottom with $p_2 A$. On the sides, the pushes from the left and the right are equal at each depth, so they cancel.

::: figure fig:flu-block {fig=s15-13-block width=0.45}
A block under water, with its top face at the depth $h_1$ and its bottom face at the depth $h_2$. Look at which push is larger, the one on the top or the one on the bottom, and at the side pushes.
:::

The net push of the water is therefore upward, and its size is
$$ F_B = p_2 A - p_1 A = (p_0 + \rho g h_2) A - (p_0 + \rho g h_1) A = \rho g (h_2 - h_1) A . $$
The air pressure $p_0$ adds to both faces, so it drops out. The product $(h_2 - h_1) A$ is the volume $V$ of the block. This net upward push of a fluid on a body in it is the **buoyant force** [@urone2022, Section 11.7]:
$$ F_B = \rho V g . $$ {#eq:flu-buoyancy}
Here $\rho$ is the density of the fluid, not of the body, and $V$ is the volume of the body that is under the surface.

The product $\rho V$ is the mass of the water that the body pushes aside, so $\rho V g$ is the weight of that water. Does this need a block? Picture the body taken out and its place filled with water of the same shape. That water would stay at rest, so the water around it must push it up with a force equal to its weight [@ling2016, Section 14.4]. The water around pushes in the same way on any body that fills the same place. This gives **Archimedes' principle**: the buoyant force on a body equals the weight of the fluid that it pushes aside [@urone2022, Section 11.7]. Archimedes himself wrote that a solid heavier than a fluid is lighter in it by the weight of the fluid displaced [@heath1897, On Floating Bodies I, Proposition 7].

## Floating and sinking

Two forces act on a body in still water when nothing else holds it: its weight $F_g$ down and the buoyant force $F_B$ up. Suppose that the body is fully under the surface. If $F_B$ is less than $F_g$, the body sinks, and if $F_B$ is larger, it rises to the surface. There it floats with part of its volume above the water. It settles where the water that it pushes aside weighs as much as the body itself [@heath1897, On Floating Bodies I, Proposition 5]. A floating body thus pushes aside its own weight of water.

Densities tell the same story. A body of volume $V$ and density $\rho_\text{body}$ has the weight $\rho_\text{body} V g$. When it is fully under the surface, it feels $F_B = \rho V g$. Both forces contain $V g$, so only the two densities decide. A body sinks when its density is larger than that of the fluid, and it floats when its density is smaller [@urone2022, Section 11.7]. That is why a large log floats while a small coin sinks: what counts is the density, not the weight.

How can a ship of steel float? Steel is about eight times as dense as water, so a block of steel sinks, @fig:flu-ship [@urone2022, Section 11.2]. Shape the same steel into a thin hull, and the hull holds a large volume of air. The mean density of the steel and the air inside it is then less than that of water. The hull sinks only until it pushes aside its own weight of water, and there it floats. If water floods the hull, its mean density rises again, and the ship sinks.

::: figure fig:flu-ship {fig=s15-13-ship width=0.8}
(a) A block of steel in water. (b) The same steel shaped as a hull, with air inside. Look at the lengths of the two forces on each.
:::

## Weighing under water

::: example ex:flu-buoyancy (A stone on a spring scale)
A stone of \qty{1.5}{kg} and \qty{0.50}{L} hangs on a string from a spring scale, @fig:flu-scale. Find the reading of the scale in air, and when the stone hangs fully under fresh water.

Inputs: $m = \qty{1.5}{kg}$; $V = \qty{0.50}{L} = \qty{5.0e-4}{m^3}$; $\rho = \qty{1000}{kg/m^3}$, the density of the water; $g = \const{g}$.

Estimate: half a litre of water has a mass of \qty{0.5}{kg}, so $F_B$ is about \qty{5}{N}. The weight is about \qty{15}{N}, so the reading under water is about \qty{10}{N}.

*In air.* The scale holds the whole weight. By @eq:wgt-weight,
$$ F_g = \qty{1.5}{kg} \times \const{g} = \qty{14.715}{N} \approx \qty{14.7}{N} . $$

*The buoyant force.* By @eq:flu-buoyancy,
$$ F_B = \qty{1000}{kg/m^3} \times \qty{5.0e-4}{m^3} \times \const{g} = \qty{4.905}{N} \approx \qty{4.9}{N} . $$

*Under water.* The stone is at rest, so the pull of the string and $F_B$ together balance $F_g$ (@sec:inr-equilibrium). The scale reads
$$ F_g - F_B = \qty{14.7}{N} - \qty{4.9}{N} = \qty{9.8}{N} . $$

Units: $\mathrm{kg/m^3} \times \mathrm{m^3} \times \mathrm{m/s^2} = \mathrm{kg\,m/s^2} = \mathrm{N}$.

Check: a stone with no volume would feel no buoyant force, and the scale would read \qty{14.7}{N} under water too. A body of this volume with the density of water, \qty{0.50}{kg}, would read zero: it would hang in the water with no help.
:::

::: figure fig:flu-scale {fig=s15-13-scale width=0.7 interactive=flu-buoyancy}
The stone of @ex:flu-buoyancy on a spring scale, in air and fully under water. Look at the drop in the reading, and at the buoyant force that makes up the difference.
:::

The two readings also give the density of the stone. In air the scale reads the weight, $F_g = \rho_\text{body} V g$, and the drop in the reading is $F_B = \rho V g$, with the density of the water. Divide one by the other, and $V g$ cancels:
$$ \frac{\rho_\text{body}}{\rho} = \frac{F_g}{F_B} . $$
How dense is the stone, then? Its density is $\qty{1000}{kg/m^3} \times \qty{14.7}{N} / \qty{4.9}{N} = \qty{3000}{kg/m^3}$, three times that of water, as $m/V = \qty{1.5}{kg} / \qty{5.0e-4}{m^3}$ also gives. The method needs no measure of the volume, so it works for a body of any shape [@ling2016, Section 14.4]. The Roman writer Vitruvius, two centuries after Archimedes, tells a story in which Archimedes tested a crown of gold. Heath judged that Archimedes used a weighing in water of this kind [@heath1897, On Floating Bodies I, note after Proposition 7].

::: check chk:flu-buoyancy
1. A closed bottle of \qty{2.0}{L} is held fully under fresh water. Find the buoyant force on it.
2. A block of wood of density \qty{600}{kg/m^3} floats in fresh water. What part of its volume is under the surface?
3. A piece of metal reads \qty{2.70}{N} on a spring scale in air and \qty{1.70}{N} fully under fresh water. Find the buoyant force on it and its density.
4. A large log floats, but a small coin sinks. A friend says that heavy things sink. Explain what decides instead.
5. A stone hangs fully under water from a spring scale. You lower it deeper, still clear of the bottom. Does the reading change? Give your reason.
:::
