---
title: The Reynolds number
---

Chapter 5 found the group $\rho v D/\eta$ for a sphere. The same group applies to every body in a fluid, with any length of the body in place of $D$. For a body of length $L$ that moves at the speed $v$ through a fluid of density $\rho$ and viscosity $\eta$, the **Reynolds number** is
$$ \mathrm{Re} = \frac{\rho v L}{\eta} = \frac{v L}{\nu} , \qquad \nu = \frac{\eta}{\rho} . $$ {#eq:smy-re}
The ratio $\nu$ is the kinematic viscosity, with the dimension $\mathsf{L}^{2}\mathsf{T}^{-1}$. It is $\qty{1.503e-5}{m^2/s}$ for air at \qty{20}{°C}, $\qty{1.004e-6}{m^2/s}$ for fresh water at \qty{20}{°C} and about $\qty{1.19e-6}{m^2/s}$ for sea water at \qty{15}{°C}. Air has the larger $\nu$, so at one speed and one length its $\mathrm{Re}$ is 15 times smaller than in water.

## What the number compares

The fluid next to a body changes its speed by about $v$ over a length of about $L$. To speed up a unit volume of fluid, a force of order $\rho v^{2}/L$ on each unit volume is necessary. The viscous force on a unit volume is of order $\eta v/L^{2}$. The ratio of the two is
$$ \frac{\rho v^{2}/L}{\eta v/L^{2}} = \frac{\rho v L}{\eta} = \mathrm{Re} . $$
So $\mathrm{Re}$ is the order of the ratio of the force of inertia to the viscous force. The ratio is an order of magnitude only. It holds when the velocity changes over the length $L$ of the body. Close to the surface, in a thin layer, the velocity changes over a much shorter length, and there the viscous force is large at every $\mathrm{Re}$.

With this meaning, the two limits of @sec:bpi-drag become two rules. When $\mathrm{Re} \ll 1$, viscosity wins, and the density drops out of the list. When $\mathrm{Re} \gg 1$, inertia wins in the main flow, and the viscosity drops out of the drag in ranges where $C_\mathrm{D}$ is flat. Neither rule says where the flat ranges begin and end. Experiments give that.

## The pattern of the flow

The Reynolds number fixes the pattern of the flow, as the law of similarity says. @fig:smy-wakes shows the flow past a long cylinder at four values of $\mathrm{Re}$. Photographs of these flows are in the album of Van Dyke [@vandyke1982].

::: figure fig:smy-wakes {fig=f1-06-wakes width=1 interactive=smy-reynolds}
The flow past a long cylinder, seen along its axis, at four values of the Reynolds number. Sketches of the patterns that photographs show, not computed flows.
:::

- At small $\mathrm{Re}$ the streamlines close behind the cylinder, and the pattern is nearly the same in front and behind.
- At larger $\mathrm{Re}$ two eddies form behind the cylinder and stay there. The wake is steady below $\mathrm{Re} = 49$ [@williamson1996].
- From 49 to about 190, the eddies break away from the two sides in turn. They form two rows of vortices that move downstream, a vortex street [@williamson1996].
- Above about 190 the vortices become three-dimensional, but the shedding in turn goes on. From about $10^{3}$ to $2 \times 10^{5}$ the layers that leave the sides of the cylinder become turbulent close to the body, and the wake behind them is turbulent [@williamson1996].

The numbers 49 and 190 hold for every long smooth cylinder in every fluid. A wire in the wind and a post in a river with one value of $\mathrm{Re}$ shed vortices in the same pattern.

## From bacteria to ships

@fig:smy-re-ladder puts eight moving bodies on one axis of $\mathrm{Re}$. Each value comes from @eq:smy-re with a length, a speed and the $\nu$ of the fluid. The values span 14 powers of 10.

::: figure fig:smy-re-ladder {fig=f1-06-re-ladder width=1}
The Reynolds numbers of eight moving bodies, from the length of each body, a usual speed and the kinematic viscosity of its fluid. The shaded part is $\mathrm{Re} < 1$.
:::

Purcell called the left end of the axis "life at low Reynolds number" [@purcell1977]. His rough values are $10^{-4}$ to $10^{-5}$ for a swimming microorganism and about $10^{4}$ for a person who swims. With the length of the whole body and the speed of a race, the person is near $10^{6}$. Either way, the two live in different physics, although they swim in the same water.

::: example ex:smy-bacterium (A bacterium stops swimming)
A bacterium, a sphere of diameter $D = \qty{2.0}{µm}$ with the density of water, swims at $v = \qty{30}{µm/s}$ in water at \qty{20}{°C}. It stops its motor. How far does it coast?

*Reynolds number.* $\mathrm{Re} = vD/\nu = 3.0 \times 10^{-5} \times 2.0 \times 10^{-6}/(1.004 \times 10^{-6}) = 6.0 \times 10^{-5}$. Viscosity wins, so the drag is the law of Stokes, @eq:bpi-stokes.

*Time.* The drag $3\pi\eta D v$ slows the mass $m = \rho\pi D^{3}/6$. The speed falls as $e^{-t/\tau}$ with $\tau = m/(3\pi\eta D) = \rho D^{2}/(18\eta)$. So $\tau = 998 \times (2.0 \times 10^{-6})^{2}/(18 \times 1.002 \times 10^{-3}) = \qty{2.2e-7}{s}$.

*Distance.* The distance to stop is $v\tau = 3.0 \times 10^{-5} \times 2.2 \times 10^{-7} = \qty{6.6e-12}{m}$. An atom is about $10^{-10}$ m across, 15 times more.

*Condition.* The law of Stokes holds for a steady flow. Here the speed changes in $\tau$, while the flow changes over the time $D^{2}/\nu = \qty{4.0e-6}{s}$. The steady law is therefore only an estimate, but no correction can make the distance as large as an atom.

*Meaning.* For the bacterium there is no coasting. Its motion stops when its motor stops, and only a force that acts now moves it.
:::

::: example ex:smy-same-air (A model of an aircraft in the same air)
A light aircraft flies at $v = \qty{50}{m/s}$. A model with $\lambda = 5$ is tested in a wind tunnel with air at the same pressure and temperature. (a) Find the speed of the model for the same $\mathrm{Re}$. (b) Compare the force on the model with the force on the aircraft. (c) Find the Mach number of the model, its speed over the speed of sound, $\qty{343.2}{m/s}$.

*Speed.* The same $\nu$ and the same $vL$ give $v_\text{m} = \lambda v = \qty{250}{m/s}$.

*Force.* By @eq:smy-force-ratio with $\rho = \rho_\text{m}$, $F/F_\text{m} = (v/v_\text{m})^{2}\lambda^{2} = (1/5)^{2} \times 25 = 1$. The small model feels the full force of the aircraft, and its supports must carry it.

*Mach number.* $\mathrm{Ma} = 250/343.2 = 0.73$. The aircraft flies at $\mathrm{Ma} = 0.15$. At $\mathrm{Ma} = 0.73$ the density of the air changes along the model, and the flow is not similar.

*Meaning.* Equal $\mathrm{Re}$ in the same air needs a speed $\lambda$ times larger, and that brings in a new group. Tunnels for aircraft therefore use air at a higher pressure, which raises $\rho$, or cold gas, which lowers $\eta$. Both raise $\mathrm{Re}$ at a lower speed.
:::

::: check chk:smy-reynolds
1. A spoon 2 cm wide moves at 5 cm/s through honey with $\nu = \qty{7e-3}{m^2/s}$. Find $\mathrm{Re}$. Which force wins?
2. A wire of diameter 0.30 mm is in a wind of 5.0 m/s. Find $\mathrm{Re}$. Does the wire shed a vortex street?
3. Why is the ratio of the forces in $\mathrm{Re}$ only an order of magnitude?
:::
