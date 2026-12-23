---
title: Fields at a boundary
---

Light that meets a sheet of glass splits into a reflected wave and a transmitted wave. What decides how the light divides? The wave carries an electric and a magnetic field, and at the surface these fields must obey a few rules that come from Maxwell's equations. This section finds the rules, and then draws a first result from them: the two laws of Chapter 2.

## Two polarizations

Put the boundary in the plane $z = 0$, with the index $n_1$ on the side $z < 0$ and $n_2$ on the side $z > 0$. A plane wave comes from the first side with its wave vector at the angle $\theta_1$ to the normal. The wave vector and the normal lie in one plane, the plane of incidence, and we make it the $xz$ plane. Chapter 2 showed that the reflected and the refracted rays lie in this plane too (@sec:rfr-snell).

The field $\mathbf{E}$ of the wave is at a right angle to the wave vector, but it can point in any direction across the ray. Split it into two parts. Light with $\mathbf{E}$ at a right angle to the plane of incidence, along $y$, has **s-polarization**, from the German *senkrecht*, perpendicular. Light with $\mathbf{E}$ in the plane of incidence has **p-polarization**, for parallel. Any other state of polarization is a sum of an s part and a p part, as in @sec:pol-states. Unpolarized light carries equal powers in the two parts.

A mirror in the plane of incidence leaves the whole problem unchanged. It turns the s field round and leaves the p field as it is. So an s wave makes only s waves and a p wave only p waves, and we can treat the two cases one at a time. For each wave we fix a reference direction of $\mathbf{E}$ (@fig:frs-sp). A positive amplitude means that $\mathbf{E}$ points along the arrow of the figure at the instant when the phase of the wave is zero. A negative amplitude means that it points the other way.

::: figure fig:frs-sp {fig=e3-06-sp width=1}
The incident wave I, the reflected wave R and the transmitted wave T at a boundary, with the plane of incidence in the page. (a) s-polarization: $\mathbf{E}$ of each wave points out of the page, along $y$, and $\mathbf{H}$ lies in the page. (b) p-polarization: $\mathbf{E}$ of each wave lies in the page, along the arrows. $\mathbf{H}$ points out of the page for I and T, and into the page for R. At normal incidence the three arrows of $\mathbf{E}$ in (b) all point the same way along the surface.
:::

## The boundary conditions

Think of a thin rectangular loop that crosses the surface (@fig:frs-loop). Its long sides, of length $\ell$, run along the surface, one in each material, and its short sides, of length $h$, cross it. Faraday's law, @eq:mxw-int-faraday, says that the line integral of $\mathbf{E}$ round the loop equals $-\mathrm{d}\Phi_B/\mathrm{d}t$. Now shrink $h$ toward zero while $\ell$ stays fixed. The area of the loop goes to zero, and so does the magnetic flux through it, because $\mathbf{B}$ stays finite. The short sides add nothing either. So $E_{\parallel 1}\,\ell - E_{\parallel 2}\,\ell = 0$, where $E_\parallel$ is the part of $\mathbf{E}$ along the long sides.

::: figure fig:frs-loop {fig=e3-06-loop width=0.7}
A thin loop across the boundary between the materials 1 and 2. Its long sides, of length $\ell$, lie along the surface, one on each side. Its short sides, of height $h$, cross the surface. As $h$ goes to zero, the flux through the loop goes to zero, and the line integral reduces to the two long sides.
:::

The same loop works for the magnetic field. In matter the Ampère-Maxwell law reads $\oint \mathbf{H}\cdot\mathrm{d}\boldsymbol{\ell} = I_\text{f,enc} + \mathrm{d}\Phi_D/\mathrm{d}t$ (@sec:mxw-matter). Glass and water carry no free current in a sheet on their surface. So as $h$ goes to zero, the free current through the loop and the flux of $\mathbf{D}$ both go to zero. So the part of $\mathbf{H}$ along the surface is the same on the two sides. A loop turned in the surface gives the same result for every direction along it.

::: definition def:frs-boundary-conditions (Boundary conditions for light)
The **boundary conditions for light** hold at a surface between two materials without free charge or free current. The parts of $\mathbf{E}$ and of $\mathbf{H}$ along the surface are the same on the two sides,
$$ \mathbf{E}_{\parallel 1} = \mathbf{E}_{\parallel 2} , \qquad \mathbf{H}_{\parallel 1} = \mathbf{H}_{\parallel 2} . $$ {#eq:frs-boundary}
On the first side the field is the sum of the incident and the reflected fields. On the second side it is the transmitted field.
:::

Small boxes across the surface, with Gauss's law, give two more rules for the parts of $\mathbf{D}$ and $\mathbf{B}$ along the normal. For plane waves they follow from the two rules above, so we do not need them. Glass and water are not magnetic, so $\mathbf{H} = \mathbf{B}/\mu_0$ in them.

To use @eq:frs-boundary we need $\mathbf{H}$ of a plane wave in a material. A wave moves at $v = c/n$, and E1 found $E = vB$ for a wave (@eq:emw-step-faraday). So $B_0 = nE_0/c$, and
$$ H_0 = \frac{n E_0}{\mu_0 c} = n\,\varepsilon_0 c\,E_0 , \qquad \mu_0 c = \qty{376.73}{\ohm} . $$ {#eq:frs-h}
The field $\mathbf{H}$ is at a right angle to $\mathbf{E}$ and to the wave vector, along $\hat{\mathbf{k}}\times\mathbf{E}$. Sunlight in air, with $E_0 = \qty{1.01}{kV/m}$, has $H_0 = \qty{2.68}{A/m}$. In glass with $n = 1.5$ the same $E_0$ comes with a magnetic field 1.5 times stronger.

## The phase must match

The conditions must hold at every point of the surface and at every instant. Each wave varies as $e^{i(\omega t - \mathbf{k}\cdot\mathbf{r})}$, so on the surface $z = 0$ its phase is $\omega t - k_x x$. On the first side two waves add, and the sum must equal the transmitted wave for all $x$ and all $t$. This works only if all three waves have the same $\omega$ and the same $k_x$. Otherwise their phases drift apart along the surface or in time, and the fields could match at one point but not at the next.

The same $\omega$ means that the colour does not change on reflection or refraction. The same $k_x$, with $k = n\omega/c$, means
$$ n_1\sin\theta_1 = n_1\sin\theta_\mathrm{r} = n_2\sin\theta_2 . $$
The first equality is the law of reflection, @eq:rfr-reflection, and the second is Snell's law, @eq:rfr-snell. Both laws follow from the matching of phases, without the details of the fields. Any wave obeys them at a flat boundary, whether it is light, sound or a wave on water.

In a picture, the crests of the three waves meet the surface with one spacing, the trace $\Lambda$ of @fig:frs-phase-match. The incident wave gives $\Lambda = \lambda_1/\sin\theta_1$, and the transmitted wave gives $\Lambda = \lambda_2/\sin\theta_2$, where $\lambda_1$ and $\lambda_2$ are the wavelengths in the two materials. The shorter waves in glass must lie more steeply to keep in step with the crests on the surface.

::: figure fig:frs-phase-match {fig=e3-06-phase-match width=0.85}
The crests of the incident, the reflected and the transmitted waves meet the boundary at the same points. The spacing of these points along the surface is the trace $\Lambda$. The waves in glass are shorter, so they lie at a smaller angle to the normal.
:::

::: example ex:frs-trace (The trace of a laser beam on glass)
Red light of \qty{633}{nm} in air meets glass with $n = 1.51509$ at $60^\circ$. Find the trace $\Lambda$, the angle $\theta_2$ and the wavelength in the glass, and check that the transmitted crests keep in step on the surface.

*Estimate.* $\sin 60^\circ$ is a little less than 0.9, so $\Lambda$ is about $633/0.87 \approx \qty{730}{nm}$, a little longer than the wavelength.

*Solution.* $\Lambda = 633/\sin 60^\circ = \qty{730.93}{nm}$. Snell's law gives $\sin\theta_2 = 0.86603/1.51509 = 0.57160$, so $\theta_2 = 34.862^\circ$. The wavelength in the glass is $\lambda_2 = 633/1.51509 = \qty{417.80}{nm}$.

*Check.* $\lambda_2/\sin\theta_2 = 417.80/0.57160 = \qty{730.93}{nm}$, the same trace as in air.
:::

::: check chk:frs-boundary
1. A beam moves in a horizontal plane and meets a vertical window. Its field $\mathbf{E}$ is vertical. Is the light s or p polarized?
2. Which parts of $\mathbf{E}$ and $\mathbf{H}$ are the same on the two sides of a boundary between glass and air?
3. A wave in water, $n = 1.333$, has $E_0 = \qty{50}{V/m}$. Find $H_0$.
4. Why must the reflected and the transmitted waves have the frequency of the incident wave?
:::
