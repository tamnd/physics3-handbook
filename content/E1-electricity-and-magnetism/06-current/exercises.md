---
title: Problems
---

Take the constants of the back of the book, and for copper take $n = \qty{8.47e28}{m^-3}$ free electrons and $\rho = \qty{1.68e-8}{Ω m}$ at $\qty{20}{°C}$. Give each answer with the number of significant figures of the data.

## Current and current density

::: exercise exr:cur-charger {level=1 kind=computation}
A phone charger gives a current of $\qty{2.0}{A}$ for $\qty{1.5}{h}$. (a) How much charge goes through the cable? (b) How many electrons is that?
:::

::: exercise exr:cur-beam {level=1 kind=computation}
A beam of electrons in a vacuum tube carries $\qty{1.0}{mA}$. The electrons move at $\qty{3.0e7}{m/s}$. (a) How many electrons hit the end of the tube each second? (b) How many electrons are there in each metre of the beam?
:::

::: exercise exr:cur-step {level=1 kind=computation}
A copper wire of diameter $\qty{2.0}{mm}$ is joined to a copper wire of diameter $\qty{1.0}{mm}$, and a steady current of $\qty{5.0}{A}$ flows through both. For each wire, find (a) the current density, (b) the drift speed, (c) the electric field in the metal. (d) Why must the current be the same in the two wires?
:::

::: exercise exr:cur-aluminium-drift {level=2 kind=computation}
Each atom of aluminium gives three free electrons to the metal. Aluminium has the density $\qty{2.70e3}{kg/m^3}$ and the molar mass $\qty{26.98}{g/mol}$. (a) Find the number density $n$ of the free electrons. (b) An aluminium wire of diameter $\qty{2.0}{mm}$ carries $\qty{10}{A}$. Find the drift speed. (c) Is it more or less than in a copper wire of the same size with the same current, and why?
:::

::: exercise exr:cur-leaky-sphere {level=3 kind=derivation}
A charged metal sphere sits in air, which conducts a little: near the ground, fair-weather air has a conductivity of about $\sigma = \qty{1e-14}{S/m}$. Its permittivity is that of the vacuum. (a) The sphere has the charge $Q$. Use Gauss's law (Chapter 3) and $\mathbf{J} = \sigma\mathbf{E}$ to find the current that leaves the sphere through a sphere of any radius around it. (b) Use @eq:cur-continuity to show that $\mathrm{d}Q/\mathrm{d}t = -Q/\tau$, with $\tau = \epsilon_0/\sigma$. (c) Solve this equation, and find $\tau$ for air. (d) Why does a charged electroscope of Chapter 1 lose its charge in a few minutes on a damp day?
:::

## Resistance and resistivity

::: exercise exr:cur-pt100 {level=1 kind=context}
A platinum resistance thermometer has the resistance $\qty{100.0}{Ω}$ at $\qty{0}{°C}$, and platinum has $\alpha = \qty{3.85e-3}{1/K}$ for the change from $\qty{0}{°C}$. (a) What temperature does a resistance of $\qty{138.5}{Ω}$ give? (b) What temperature does $\qty{109.6}{Ω}$ give? (c) A cheap meter adds $\qty{0.4}{Ω}$ of wire to the reading. What error does this give in the temperature?
:::

::: exercise exr:cur-filament {level=2 kind=data}
Use the result of @lab:cur-resistivity-data: tungsten at $\qty{2600}{K}$ has 15 times the resistivity that it has at $\qty{293}{K}$. A lamp takes $\qty{60}{W}$ at $\qty{230}{V}$ when its filament is at $\qty{2600}{K}$. (a) Find the resistance of the hot filament. (b) Find the resistance of the cold filament, and the current and the power at the instant you switch it on. Neglect the change of the size of the filament with the temperature. (c) The filament has the diameter $\qty{30}{\mu m}$. Use the table of @sec:cur-ohm to find its length. Why is it wound into a coil?
:::

::: exercise exr:cur-drude-aluminium {level=2 kind=computation}
Use the number density of @exr:cur-aluminium-drift and $\rho = \qty{2.65e-8}{Ω m}$ for aluminium. (a) Find the mean time $\tau$ between collisions in the Drude model. (b) The electrons at the Fermi energy of aluminium move at about $\qty{2.0e6}{m/s}$. Find the mean free path with this speed, and compare it with the distance $n_\mathrm{a}^{-1/3}$ between the atoms, where $n_\mathrm{a}$ is the number density of the atoms.
:::

::: exercise exr:cur-tapered {level=3 kind=derivation}
A rod of resistivity $\rho$ has the length $L$. Its cross section is a circle whose radius grows evenly from $a$ at one end to $b$ at the other, as @fig:cur-exr-tapered shows. (a) Cut the rod into thin slices of thickness $\mathrm{d}x$. Each slice is a short wire of @eq:cur-wire-resistance, and the slices are in a row, so their resistances add. Show that $R = \rho L/(\pi a b)$. (b) Check the result for $b = a$. (c) Find $R$ for a copper rod of length $\qty{10}{cm}$ with $a = \qty{0.50}{mm}$ and $b = \qty{1.0}{mm}$. (d) The method assumes that the current density is uniform over each slice. Is this exact? When is it a good approximation?
:::

::: figure fig:cur-exr-tapered {fig=e1-06-exr-tapered width=0.6}
A rod whose radius grows from $a$ to $b$ along its length $L$, and one thin slice of it at the distance $x$ from the narrow end (@exr:cur-tapered).
:::

## Emf and power

::: exercise exr:cur-extension-cord {level=1 kind=context}
An extension cord is $\qty{20}{m}$ long. It has two copper conductors, each of cross section $\qty{1.5}{mm^2}$, and the current goes out along one and back along the other. A heater takes $\qty{10}{A}$ through it. Find (a) the resistance of the cord, (b) the voltage that the cord takes from the heater, (c) the power that heats the cord. (d) Why must you unroll a cord from its drum before you use it for a large current?
:::

::: exercise exr:cur-ohm-formula {level=2 kind=derivation}
Ohm found that the reading $X$ of his needle fitted $X = a/(b + x)$ for a test wire of length $x$ (@xp:cur-ohm). Model his thermocouple as an emf $\mathcal{E}$ with an internal resistance $r$, take the test wire of cross section $A$ and resistivity $\rho$, and say that $X = kI$ with a constant $k$. (a) Show that the model gives Ohm's formula, and find $a$ and $b$. (b) Explain why $a$ changed when Ohm changed the temperatures of the joints, but $b$ did not.
:::

::: exercise exr:cur-cell-record {level=2 kind=data}
Use the sample record of @lab:cur-cell-resistance, with $\mathcal{E} = \qty{1.582}{V}$ and $r = \qty{0.161}{Ω}$. (a) Find the current of a short circuit and the largest power that the cell can give to a load. (b) A torch lamp of $\qty{3.0}{Ω}$ is joined to the cell. Find its current, its power and the efficiency. (c) An old cell has $\mathcal{E} = \qty{1.48}{V}$ and $r = \qty{0.9}{Ω}$. What power does it give to the same lamp?
:::

::: exercise exr:cur-two-loads {level=3 kind=derivation}
A source has the emf $\mathcal{E}$ and the internal resistance $r$. (a) Show that two different loads $R_1$ and $R_2$ take the same power from it if and only if $R_1R_2 = r^2$. (b) A source with $r = \qty{2.0}{Ω}$ gives $\qty{8.0}{W}$ to a load of $\qty{1.0}{Ω}$. Which other load takes the same power? (c) Find $\mathcal{E}$, and the efficiency for each of the two loads.
:::

## Circuits

::: exercise exr:cur-network {level=1 kind=computation}
A resistor $R_1 = \qty{6.0}{Ω}$ is in series with a pair of resistors in parallel, $R_2 = \qty{12}{Ω}$ and $R_3 = \qty{4.0}{Ω}$. The network is joined to an ideal source of $\qty{12}{V}$. Find (a) the equivalent resistance, (b) the current from the source, (c) the current and the power of each resistor.
:::

::: exercise exr:cur-meter-design {level=2 kind=context}
The moving coil of an old meter gives full scale for $\qty{1.0}{mA}$, and its resistance is $\qty{50}{Ω}$. (a) Which resistor, joined in parallel with the coil, makes it an ammeter with full scale at $\qty{1.0}{A}$? (b) Which resistor, joined in series with the coil, makes it a voltmeter with full scale at $\qty{10}{V}$? (c) Find the resistance of each of the two meters, and say why each value is good for its use.
:::

::: exercise exr:cur-bridge {level=2 kind=derivation}
In a Wheatstone bridge, $R_1$ and $R_2$ are in series across a source, and $R_3$ and $R_4$ are in series across the same source. A sensitive meter joins the point between $R_1$ and $R_2$ to the point between $R_3$ and $R_4$. (a) Show that no current flows in the meter if and only if $R_1/R_2 = R_3/R_4$. (b) With $R_1 = \qty{100}{Ω}$, $R_2 = \qty{150}{Ω}$ and $R_3 = \qty{220}{Ω}$, which $R_4$ balances the bridge? (c) Why does the balance not depend on the emf of the source, or on the resistance of the meter?
:::

::: exercise exr:cur-mixed-cells {level=3 kind=computation}
A new cell with $\mathcal{E}_1 = \qty{1.60}{V}$ and $r_1 = \qty{0.20}{Ω}$ and an old cell with $\mathcal{E}_2 = \qty{1.45}{V}$ and $r_2 = \qty{0.80}{Ω}$ are joined in parallel, positive to positive, and feed a lamp of $\qty{2.0}{Ω}$. (a) Use the rules of Kirchhoff to find the current in each cell and in the lamp. (b) Now take the lamp away. What current flows round the two cells, and what power does it waste? (c) Why must you not mix old and new cells in a torch?
:::

## The RC circuit

::: exercise exr:cur-wiper {level=1 kind=context}
The delay of a car wiper is set by a capacitor of $\qty{47}{\mu F}$ that charges through a resistor of $\qty{100}{kΩ}$. The wiper moves when the capacitor reaches half the emf. (a) Find the time constant. (b) Find the delay. (c) Which resistor gives a delay of $\qty{10}{s}$?
:::

::: exercise exr:cur-rc-record {level=2 kind=data}
Use the sample record of @lab:cur-rc-discharge, with $C = \qty{107}{\mu F}$. (a) Find $RC$ from the two readings at $t = 0$ and $t = \qty{2.0}{s}$ only. Why is the fit of the lab a better method? (b) Find the time in which the voltage halves, and check it with the table. (c) Find the energy in the capacitor at $t = 0$ and at $t = \qty{1.0}{s}$. Where did the difference go?
:::

::: exercise exr:cur-rc-steps {level=3 kind=derivation}
(a) A capacitor $C$ has the voltage $V_a$. At $t = 0$ it is joined through a resistor $R$ to a source of emf $V_b$. Show that the heat in the resistor, until the capacitor reaches $V_b$, is $\frac12 C(V_b - V_a)^2$. (b) A capacitor is charged from zero to $\mathcal{E}$ in two steps: first with a source of $\mathcal{E}/2$, then with a source of $\mathcal{E}$. Find the total heat, and compare it with @eq:cur-rc-heat. (c) Show that with $N$ equal steps the heat is $\frac12 C\mathcal{E}^2/N$. What does this say about a way to charge a capacitor with little loss?
:::

::: exercise exr:cur-pwm {level=2 kind=computation}
A pin of a microcontroller switches between $\qty{0}{V}$ and $\qty{5.0}{V}$ at $\qty{490}{Hz}$, with equal times on and off. It feeds a capacitor of $\qty{10}{\mu F}$ through a resistor of $\qty{10}{kΩ}$, as a low-pass filter. (a) Find the time constant and the period $T_\mathrm{p}$. (b) Use @eq:cur-rc-square to find the highest and the lowest voltage of the capacitor in the steady state. (c) Compare the change in each period with the approximation $V_0T_\mathrm{p}/(4RC)$ of @sec:cur-rc.
:::
