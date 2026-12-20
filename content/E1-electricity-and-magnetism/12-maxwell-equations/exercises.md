---
title: Problems
---

Take $\varepsilon_0 = \const[3]{epsilon_0}$ and $\mu_0 = \const[3]{mu_0}$. Give each answer with the number of significant figures of the data.

## The displacement current

::: exercise exr:mxw-mains-capacitor {level=1 kind=computation}
A capacitor of \qty{2.2}{\mu F} in a motor is connected to the mains, \qty{230}{V} rms at \qty{50}{Hz}, so the voltage across it is $V = V_0\sin\omega t$ with $V_0 = \sqrt2 \times \qty{230}{V}$. (a) Find the largest displacement current between its plates. (b) Find the rms value of the displacement current. (c) What current flows in the wires that join the capacitor to the mains?
:::

::: exercise exr:mxw-profile {level=1 kind=computation}
A current of \qty{1.2}{A} charges a capacitor with round plates of radius \qty{4.0}{cm} and a small gap. (a) Find the magnetic field in the middle plane at \qty{1.0}{cm}, \qty{4.0}{cm} and \qty{6.0}{cm} from the axis. (b) Sketch $B$ against $r$ from 0 to \qty{8}{cm}, and mark the three points.
:::

::: exercise exr:mxw-closed-plate {level=2 kind=derivation}
A closed surface $S$ holds one plate of a capacitor while a current $I$ charges it (@fig:mxw-exr-closed-plate). The wire enters $S$ and the surface passes through the gap. (a) Find the current of charges out of $S$. (b) Use Gauss's law to find the rate of change of the electric flux out of $S$, and the displacement current out of $S$. (c) Show that the total current out of $S$, current of charges plus displacement current, is zero. (d) Explain why the result holds for every closed surface, not only this one.
:::

::: figure fig:mxw-exr-closed-plate {fig=e1-12-exr-closed-plate width=0.6}
A closed surface round one plate of a charging capacitor (@exr:mxw-closed-plate). The wire carries the current $I$ in, and the field $\mathbf{E}$ in the gap crosses the surface.
:::

::: exercise exr:mxw-crossover {level=2 kind=estimation}
In a material of conductivity $\sigma$ and dielectric constant $\kappa$, the current of charges and the displacement current have equal amplitudes at the frequency $f = \sigma/(2\pi\kappa\varepsilon_0)$ (@sec:mxw-displacement). (a) Find this frequency for copper, $\sigma = \qty{5.95e7}{S/m}$ and $\kappa = 1$. Is the model of a constant $\sigma$ likely to hold there? (b) Find it for damp soil, $\sigma = \qty{0.01}{S/m}$ and $\kappa = 15$. (c) A radio station sends waves at \qty{1}{MHz} over damp ground. Which current dominates in the ground, and which dominates at \qty{100}{MHz}?
:::

## The equations at a point

::: exercise exr:mxw-fields {level=1 kind=computation}
@fig:mxw-exr-fields shows three fields in the $xy$ plane: $\mathbf{F}_1 = (x, -y, 0)$, $\mathbf{F}_2 = (-y, x, 0)$ and $\mathbf{F}_3 = (x, y, 0)$, each in units of $\qty{1}{V/m^2}$ for an electric field or $\qty{1}{T/m}$ for a magnetic field. (a) Compute the divergence and the curl of each. (b) Which of them can be an electrostatic field in a region with no charge? (c) Which can be a steady magnetic field? For each of these, find the current density that it needs.
:::

::: figure fig:mxw-exr-fields {fig=e1-12-exr-fields width=1}
Three fields in the $xy$ plane (@exr:mxw-fields). (a) $(x, -y)$. (b) $(-y, x)$. (c) $(x, y)$.
:::

::: exercise exr:mxw-growing-b {level=2 kind=derivation}
In a long solenoid the magnetic field is uniform and grows: $\mathbf{B} = \beta t\,\hat{\mathbf{z}}$, with $\beta = \qty{0.40}{T/s}$. (a) Show that $\mathbf{E} = \tfrac12\beta\,(y, -x, 0)$ satisfies all four equations of Maxwell in the empty space inside the solenoid. (b) Show that $\mathbf{E}$ circles the $z$ axis with the size $\beta r/2$ at the distance $r$ from the axis. Does it go clockwise or anticlockwise, seen from a point high on the $+z$ axis? (c) Find $E$ and the emf round a circle of radius \qty{5.0}{cm} about the axis, and check the emf with Faraday's law in integral form.
:::

::: exercise exr:mxw-continuity-wire {level=1 kind=computation}
In a thin wire of cross-section \qty{1.0}{mm^2}, the current is \qty{2.0}{A} at one end of a piece \qty{1.0}{cm} long and \qty{2.1}{A} at the other end, both in the same direction. (a) At what rate does the charge in the piece change? (b) If the current density changes evenly along the piece, find $\nabla\cdot\mathbf{J}$ and $\partial\rho/\partial t$ there. (c) Can this last long in a real wire? What happens to the charge?
:::

::: exercise exr:mxw-history {level=1 kind=context}
Before 1860 Ampère's law agreed with every experiment on currents. Use @est:mxw-copper and @eq:mxw-b-outside to explain why no experiment of that time could show the displacement term, and name the kind of experiment that first showed its effects.
:::

::: exercise exr:mxw-wire-end {level=3 kind=derivation}
A long straight wire lies along the negative $z$ axis and ends at the origin on a small metal ball. The current $I$ flows in the wire toward the ball, so the charge $Q$ of the ball grows at the rate $\mathrm{d}Q/\mathrm{d}t = I$ (@fig:mxw-exr-wire-end). (a) Show that at the point with the distance $s$ from the axis and the height $z$, the magnetic field circles the axis with the size
$$ B = \frac{\mu_0 I}{4\pi s}\left(1 - \frac{z}{\sqrt{z^2 + s^2}}\right) . $$
(b) Check the limits $z \to -\infty$ and $z \to +\infty$. (c) Find $B$ for $I = \qty{2.0}{A}$ and $s = \qty{5.0}{cm}$ at $z = \qty{-5.0}{cm}$, $0$ and $\qty{5.0}{cm}$.
:::

::: figure fig:mxw-exr-wire-end {fig=e1-12-exr-wire-end width=0.6}
A wire that ends on a small ball, which it charges (@exr:mxw-wire-end). A circle of radius $s$ at the height $z$ goes round the axis, and the flat disc inside it is the surface.
:::
