---
title: "Lab: the speed of light from the desk"
---

Weber and Kohlrausch found $1/\sqrt{\mu_0\varepsilon_0}$ from one charge measured in two ways. If you did two labs of this volume, you have measured it too, perhaps without noticing. The foil capacitor of Chapter 5 gave $\varepsilon_0$ from a capacitance, and the coils of Chapter 8 gave $\mu_0$ from a magnetic field or a force. Neither lab used light, and neither measured a speed. Put the two results together, and a speed comes out.

::: lab lab:mxw-speed-of-light (The speed of light from two desk labs) {kind=home kit=maker}
*Kit.* Your result for $\varepsilon_0$ from the foil capacitor (@lab:cap-epsilon0) and your result for $\mu_0$ from the field of a coil (@lab:bsv-coil-field) or from the coil balance (@lab:bsv-coil-balance), each with its uncertainty. A calculator. @fig:mxw-lab-setup recalls the two set-ups.

*Steps.*

1. Write down $\varepsilon_0$ and its relative uncertainty $u_\varepsilon = \delta\varepsilon_0/\varepsilon_0$.
2. Write down $\mu_0$ and its relative uncertainty $u_\mu = \delta\mu_0/\mu_0$.
3. Compute $c_\text{lab} = 1/\sqrt{\mu_0\varepsilon_0}$.
4. Compute the relative uncertainty of $c_\text{lab}$ with @eq:mxw-c-uncertainty below, and then $\delta c_\text{lab}$.
5. Compare $c_\text{lab}$ with the exact value $\const[full]{c}$: how many uncertainties apart are they?

::: safety
This lab uses no apparatus of its own. If you repeat the two measurements, follow the safety notes of the labs of Chapters 5 and 8.
:::
:::

::: figure fig:mxw-lab-setup {fig=e1-12-lab-setup width=1}
The two desk labs, drawn as diagrams and not to scale. (a) The foil capacitor of Chapter 5: spacers of $N$ sheets set the gap $d = Nt$, and a meter reads $C$; the slope of the fit gives $\varepsilon_0$. (b) The coil of Chapter 8: a phone on the axis reads the field at the distance $z$, and an ammeter reads the current; the fit gives $\mu_0$.
:::

## The propagation of the uncertainty

How well do you know this speed? It depends on the two inputs through powers, $c_\text{lab} = \varepsilon_0^{-1/2}\mu_0^{-1/2}$. For a product of powers, the relative uncertainty of the result is found from the relative uncertainties of the inputs, by the [delta method]{.idx} of statistics (math3:P2, Chapter 2).

::: derivation der:mxw-c-uncertainty (The uncertainty of the speed)
Take the logarithm: $\ln c_\text{lab} = -\tfrac12\ln\varepsilon_0 - \tfrac12\ln\mu_0$. A small change $\delta\varepsilon_0$ changes $\ln\varepsilon_0$ by $\delta\varepsilon_0/\varepsilon_0$, so it changes $\ln c_\text{lab}$, which is the relative change of $c_\text{lab}$, by $-\tfrac12 u_\varepsilon$. In the same way $\delta\mu_0$ changes it by $-\tfrac12 u_\mu$. The two labs are separate, so their errors are independent, and independent errors add in squares:
$$ \frac{\delta c_\text{lab}}{c_\text{lab}} = \frac12\sqrt{u_\varepsilon^2 + u_\mu^2} . $$ {#eq:mxw-c-uncertainty}
The square root halves each relative uncertainty. So the speed is known better than its inputs: two inputs that are each known to 4 percent give it to 2.8 percent.
:::

::: lean der:mxw-c-uncertainty
Lean checks this derivation for $\varepsilon_0 > 0$ and $\mu_0 > 0$, with $c_\text{lab} = 1/\sqrt{\varepsilon_0\mu_0}$. It shows the logarithm of the first step, and it computes the derivatives of $c_\text{lab}$ in $\varepsilon_0$ and in $\mu_0$. From them it shows that a relative change of each input gives $-\tfrac12$ times that change in $c_\text{lab}$. It also shows that $\sqrt{(\tfrac12u_\varepsilon)^2 + (\tfrac12u_\mu)^2} = \tfrac12\sqrt{u_\varepsilon^2 + u_\mu^2}$. The rule that independent errors add in squares is an assumption in Lean.
:::

@fig:mxw-squares draws the rule as a right triangle. The legs are the two halves, and the hypotenuse is the result, so the larger input sets most of it.

::: figure fig:mxw-squares {fig=e1-12-squares width=1}
@eq:mxw-c-uncertainty as a right triangle, in percent and to one scale. (a) Two equal inputs: each leg counts the same. (b) The foil and the coil of @ex:mxw-c-lab: the short leg adds little, so the hypotenuse is close to the long leg.
:::

## The analysis

If you did the labs, use your own results. The values below are the simulated results of the two chapters. The foil capacitor gave the slope $\varepsilon_0 = \qty{8.88e-12}{F/m}$, and with the errors of the ream and the foil its uncertainty is 4.0 percent; Chapter 5 rounds the result to $\qty{8.9(4)e-12}{F/m}$. The field of the coil gave $\mu_0 = \qty{1.253e-6}{T m/A}$ with 1.6 percent, and the coil balance gave $\mu_0 = \qty{1.262e-6}{T m/A}$ with 4.0 percent.

::: example ex:mxw-c-lab (c from the foil and the coil)
Use $\varepsilon_0 = \qty{8.88e-12}{F/m}$ with $u_\varepsilon = 0.040$ and $\mu_0 = \qty{1.253e-6}{T m/A}$ with $u_\mu = 0.016$.

*The speed.* $\mu_0\varepsilon_0 = \qty{1.253e-6}{T m/A} \times \qty{8.88e-12}{F/m} = \qty{1.1127e-17}{s^2/m^2}$, so
<!-- phb:allow U008 c_lab is the result of the simulated lab, not the value of c -->
$$ c_\text{lab} = \frac{1}{\sqrt{\qty{1.1127e-17}{s^2/m^2}}} = \qty{2.998e8}{m/s} . $$
*Check of the units.* $\mathrm{T\,m/A} \times \mathrm{F/m} = (\mathrm{N/(A\,m)})(\mathrm{m/A})(\mathrm{C/V})/\mathrm{m} = \mathrm{N\,C/(A^2\,V\,m)}$. With $\mathrm{V} = \mathrm{N\,m/C}$ and $\mathrm{A} = \mathrm{C/s}$ this is $\mathrm{s^2/m^2}$.

*The uncertainty.* By @eq:mxw-c-uncertainty, $\delta c/c = \tfrac12\sqrt{0.040^2 + 0.016^2} = 0.0215$, so $\delta c = \qty{0.065e8}{m/s}$ and
$$ c_\text{lab} = \qty{3.00(6)e8}{m/s} . $$
*Comparison.* The exact value lies well inside one uncertainty. The close agreement of the simulated value, a few parts in a million, is luck: the honest statement is "within 2 percent". With the coil balance instead, $c_\text{lab} = \qty{2.99(8)e8}{m/s}$, which also agrees.
:::

@fig:mxw-lab-budget shows that the foil capacitor sets the uncertainty: its share is larger than that of either coil lab. To do better, improve $\varepsilon_0$ first. In the lab of Chapter 5 the gap is the weak point, so a thicker spacer with a known thickness, such as a sheet of glass, helps most.

::: figure fig:mxw-lab-budget {fig=e1-12-lab-budget width=1}
(a) Where the uncertainty of $c_\text{lab}$ comes from: the share of each input, half its relative uncertainty, and the total for each pair of labs. (b) The two lab results for $c$ and the result of Weber and Kohlrausch, with their uncertainties, against the exact value.
:::

You found a speed from a capacitance and a magnetic field or force, much as Weber and Kohlrausch found it from a charge. But the meaning of such a lab has changed. Since 1983 the metre is defined so that $c$ is exact, and since 2019 the elementary charge is exact too (@sec:bsv-parallel-wires). So $\mu_0$ is now measured, and $\varepsilon_0 = 1/(\mu_0 c^2)$ follows from it. Your lab is now a test of the equations of Maxwell, which tie the speed of light to the two constants of the forces, and not a measurement of $c$.

::: check chk:mxw-c-lab
1. Your $\varepsilon_0$ has an uncertainty of 6 percent and your $\mu_0$ one of 2 percent. What is the uncertainty of $c_\text{lab}$?
2. A friend finds $\varepsilon_0$ 10 percent too large and $\mu_0$ correct. By what percent is her $c_\text{lab}$ off, and in which direction?
3. Why do the errors of $\varepsilon_0$ and $\mu_0$ add in squares and not as plain numbers?
:::
