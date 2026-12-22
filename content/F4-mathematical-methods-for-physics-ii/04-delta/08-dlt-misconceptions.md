---
title: Misconceptions
---

Why do the delta and the kick mislead so often? The delta looks like a function, and a kick looks like any other push. Six common wrong ideas grow from this, and each one below comes with the section or the lab that answers it.

::: misconception mis:dlt-infinite-function (The delta is a function that is infinite at $0$ and zero elsewhere)
A function that is zero away from one point has the integral $0$, whatever value it takes at that point, so it cannot sift (@sec:dlt-distributions). The delta is the limit of narrow pulses of the area $1$, and only their integrals against smooth functions have a limit (@sec:dlt-impulse). As a distribution it is the rule $\langle\delta, \varphi\rangle = \varphi(0)$, with no values at points at all.
:::

::: misconception mis:dlt-scale-free (Since $\delta$ is zero away from $0$, $\delta(2x) = \delta(x)$)
The pulse $\delta_\varepsilon(2x)$ has the same height as $\delta_\varepsilon(x)$ and half its width, so its area is $1/2$. By @eq:dlt-scale of @sec:dlt-rules, $\delta(2x) = \tfrac{1}{2}\delta(x)$. The factor carries the units too: a kick written with the time in milliseconds needs $\delta(t) = \delta(\tau)/\qty{1}{ms}$.
:::

::: misconception mis:dlt-point-no-density (A point charge has no density, so the equations for densities do not apply to it)
A point charge $q$ at $\mathbf{r}_0$ has the density $q\,\delta^3(\mathbf{r} - \mathbf{r}_0)$, the limit of small balls of the charge $q$ (@sec:dlt-point-sources). With it Poisson's equation and the integral for the potential hold for points, wires, sheets and clouds alike. The ring of @ex:dlt-ring gives \qty{179.75}{V} at its centre from that integral.
:::

::: misconception mis:dlt-kick-shape (The ring after a kick depends on the shape of the kick)
A push much shorter than the period changes only the velocity, by $J/m$ (@eq:dlt-jump), and the ring after it is $J\,h(t)$ (@sec:dlt-response). At \qty{880}{Hz}, half-sine taps of \qty{0.10}{ms} and \qty{0.30}{ms} give $0.993$ and $0.936$ of the ring of a kick with the same impulse. The shape begins to matter only when the push lasts a good part of a period (@exr:dlt-half-sine-ring).
:::

::: misconception mis:dlt-tap-equal-weights (A tap gives every frequency the same weight, so the ring holds every frequency equally)
A tap has a flat spectrum only up to frequencies near the inverse of its length (@sec:dlt-fourier). The glass then answers with the product $\tilde{h}\tilde{F}$ of @eq:dlt-transfer, which has peaks only at its modes. A rubber tap of \qty{1}{ms} gives the mode at \qty{2311}{Hz} only $0.0275$ of the impulse. The lab of @sec:dlt-tap-lab finds that mode nearly silent after it.
:::

::: misconception mis:dlt-step-no-derivative (The step has no derivative, so equations with jumps cannot be differentiated)
The step has no slope at its jump in the ordinary sense, but as a distribution $\Theta' = \delta$ holds exactly (@sec:dlt-distributions). A velocity that jumps by $J/m$ has the acceleration $(J/m)\,\delta(t)$, and Newton's law holds through the kick (@sec:dlt-rules). Every distribution has derivatives of every order, and the derivative of the delta is the density of a dipole.
:::
