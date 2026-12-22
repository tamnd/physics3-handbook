---
title: Misconceptions
---

Five [wrong ideas about the equations of Maxwell]{.idx key="misconceptions!about Maxwell's equations"} are common, also among students who can solve the problems of this chapter. Each one below comes with the evidence against it.

::: misconception mis:mxw-displacement-charges (The displacement current is a flow of charges)
In vacuum the displacement current is a changing electric field and nothing else. Between the plates of a capacitor in air no charge crosses the gap, yet $\varepsilon_0\,\mathrm{d}\Phi_E/\mathrm{d}t$ makes a magnetic field as a current does (@def:mxw-displacement, @sec:mxw-displacement). In a dielectric part of $\partial\mathbf{D}/\partial t$ is the polarization current of bound charges, but the part $\varepsilon_0\,\partial\mathbf{E}/\partial t$ is still a field (@ex:mxw-dielectric-gap). The name comes from the model of Maxwell, in which the vacuum was a medium whose parts shifted. @fig:mxw-mis-charges compares three places.
:::

::: figure fig:mxw-mis-charges {fig=e1-12-mis-charges width=0.8}
What the total current is made of. In a copper wire the moving charges carry all of it; at \qty{50}{Hz} the changing field adds about 5 parts in $10^{17}$. In the gap of a capacitor in air the changing field carries all of it. In a gap filled with paper the bound charges carry 63 percent and the changing field 37 percent.
:::

::: misconception mis:mxw-only-capacitors (The displacement current exists only between the plates of a capacitor)
It exists wherever the electric field changes: round a ball that leaks charge (@ex:mxw-leaking-sphere), in the ground under a radio mast, and in every electromagnetic wave, where it is the only current there is. In a metal at low frequency it is tiny compared with the current of charges (@sec:mxw-displacement), which is why the capacitor is the place where it is easiest to see. @fig:mxw-mis-everywhere shows two places with no plates at all.
:::

::: figure fig:mxw-mis-everywhere {fig=e1-12-mis-everywhere width=1}
The displacement current is wherever $\mathbf{E}$ changes. (a) Round a radio mast the field in the air between the mast and the ground grows and falls with the signal, and a displacement current crosses the air. (b) In a wave in empty space, $\varepsilon_0\,\partial\mathbf{E}/\partial t$ runs a quarter wavelength ahead of $\mathbf{E}$, and it is the only current there is.
:::

::: misconception mis:mxw-vacuum-only (The equations of Maxwell hold only in vacuum)
The four equations hold in matter too, if $\rho$ and $\mathbf{J}$ count all the charges, bound ones included. The form with $\mathbf{D}$ and $\mathbf{H}$ is the same set of equations with the bound charges and currents hidden in the two new fields (@sec:mxw-matter). Only one thing depends on the material, the tie between $\mathbf{D}$ and $\mathbf{E}$ and between $\mathbf{H}$ and $\mathbf{B}$. That tie is a model, not a law. @fig:mxw-mis-matter separates the two.
:::

::: figure fig:mxw-mis-matter {fig=e1-12-mis-matter width=1}
In matter the laws are the same four equations, written with $\mathbf{D}$ and $\mathbf{H}$. The material enters through the ties between the fields, a model for one material. The laws and the model together give $\mathbf{E}$ and $\mathbf{B}$.
:::

::: misconception mis:mxw-independent (The four equations are four independent laws)
The two divergence equations follow from the two curl equations, once they hold at one time and charge is conserved (@sec:mxw-conservation). The curl equations carry the fields forward, and the divergence equations are conditions on the start. Charge conservation is not a fifth law either: it follows from the Ampère-Maxwell law and Gauss's law together (@eq:mxw-continuity). @fig:mxw-mis-independent shows what follows from what.
:::

::: figure fig:mxw-mis-independent {fig=e1-12-mis-independent width=1}
What follows from what. The divergence of Faraday's law keeps $\nabla\cdot\mathbf{B} = 0$ true. The divergence of the Ampère-Maxwell law, with Gauss's law, gives the conservation of charge.
:::

::: misconception mis:mxw-c-defined (The speed of light is defined by the two constants of the forces)
The equations predict that waves move at $1/\sqrt{\mu_0\varepsilon_0}$, and in 1856 this speed was measured with forces only (@xp:mxw-weber-kohlrausch). Since 1983, though, $c$ is an exact number that defines the metre, and since 2019 $\mu_0$ is measured and $\varepsilon_0 = 1/(\mu_0 c^2)$ follows from it (@sec:mxw-c-lab). So today the speed defines the units, and the two constants are measured. @fig:mxw-mis-c-defined compares the two.
:::

::: figure fig:mxw-mis-c-defined {fig=e1-12-mis-c-defined width=1}
What is measured and what follows. (a) In 1856 the forces gave $\varepsilon_0$ and $\mu_0$, and the speed followed. (b) Since 2019 $c$ is exact and defines the metre, $\mu_0$ is measured, and $\varepsilon_0$ follows.
:::
