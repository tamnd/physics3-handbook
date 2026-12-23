---
title: The coefficients
---

The matching of phases fixes the directions of the reflected and the transmitted waves, but not their sizes. Two amplitudes remain unknown for each polarization, and the two boundary conditions give two equations for them. The answers are the Fresnel equations, which give the share of the field that each wave takes.

## The s wave

Call the amplitudes of the incident, the reflected and the transmitted fields $E_\mathrm{I}$, $E_\mathrm{R}$ and $E_\mathrm{T}$. The reflection coefficient $r = E_\mathrm{R}/E_\mathrm{I}$ and the transmission coefficient $t = E_\mathrm{T}/E_\mathrm{I}$ compare them, at the surface, with the reference directions of @fig:frs-sp. A negative coefficient means that the field of that wave points against its arrow when the incident field points along its own arrow.

::: derivation der:frs-s (The coefficients for s-polarization)
All three fields point along $y$, which lies in the surface. So the first condition of @eq:frs-boundary gives
$$ E_\mathrm{I} + E_\mathrm{R} = E_\mathrm{T} . $$
Each $\mathbf{H}$ lies along $\hat{\mathbf{k}}\times\mathbf{E}$, with the size of @eq:frs-h. The incident wave has $\hat{\mathbf{k}} = (\sin\theta_1,\ 0,\ \cos\theta_1)$, so its $\mathbf{H}$ has the part $-n_1E_\mathrm{I}\cos\theta_1/(\mu_0c)$ along $x$. The reflected wave has $\hat{\mathbf{k}} = (\sin\theta_1,\ 0,\ -\cos\theta_1)$ and the part $+n_1E_\mathrm{R}\cos\theta_1/(\mu_0c)$. The transmitted wave has the part $-n_2E_\mathrm{T}\cos\theta_2/(\mu_0c)$. The $x$ part of $\mathbf{H}$ is the same on the two sides, so
$$ n_1\cos\theta_1\,(E_\mathrm{I} - E_\mathrm{R}) = n_2\cos\theta_2\,E_\mathrm{T} . $$
Put $E_\mathrm{T} = E_\mathrm{I} + E_\mathrm{R}$ into the second equation and solve for $E_\mathrm{R}/E_\mathrm{I}$. Then $t_\mathrm{s} = 1 + r_\mathrm{s}$ gives the transmitted wave. The results are @eq:frs-s.
:::

## The p wave

::: derivation der:frs-p (The coefficients for p-polarization)
Now the three fields lie in the plane of incidence, along the arrows of @fig:frs-sp (b). Their parts along the surface are $E\cos\theta$, so the first condition gives
$$ (E_\mathrm{I} + E_\mathrm{R})\cos\theta_1 = E_\mathrm{T}\cos\theta_2 . $$
The fields $\mathbf{H}$ point along $+y$ for the incident and the transmitted wave and along $-y$ for the reflected wave. They lie in the surface, so the second condition with @eq:frs-h gives
$$ n_1(E_\mathrm{I} - E_\mathrm{R}) = n_2E_\mathrm{T} . $$
The second equation gives $E_\mathrm{T} = (n_1/n_2)(E_\mathrm{I} - E_\mathrm{R})$. Put this into the first and multiply by $n_2$:
$$ n_2\cos\theta_1\,(E_\mathrm{I} + E_\mathrm{R}) = n_1\cos\theta_2\,(E_\mathrm{I} - E_\mathrm{R}) . $$
Solve for $E_\mathrm{R}/E_\mathrm{I}$, and then $t_\mathrm{p} = (n_1/n_2)(1 - r_\mathrm{p})$. The results are @eq:frs-p.
:::

The two derivations use the same two laws, but the roles of $\mathbf{E}$ and $\mathbf{H}$ change places. For s light the $\mathbf{E}$ fields lie wholly in the surface. For p light the $\mathbf{H}$ fields do.

::: definition def:frs-fresnel-equations (Fresnel equations)
The **Fresnel equations** give the reflection and transmission coefficients of the field at a boundary between two materials that are not magnetic. For s-polarization,
$$ r_\mathrm{s} = \frac{n_1\cos\theta_1 - n_2\cos\theta_2}{n_1\cos\theta_1 + n_2\cos\theta_2} , \qquad t_\mathrm{s} = \frac{2n_1\cos\theta_1}{n_1\cos\theta_1 + n_2\cos\theta_2} , $$ {#eq:frs-s}
and for p-polarization,
$$ r_\mathrm{p} = \frac{n_1\cos\theta_2 - n_2\cos\theta_1}{n_1\cos\theta_2 + n_2\cos\theta_1} , \qquad t_\mathrm{p} = \frac{2n_1\cos\theta_1}{n_1\cos\theta_2 + n_2\cos\theta_1} . $$ {#eq:frs-p}
The angle $\theta_2$ follows from Snell's law.
:::

Fresnel wrote down these results in 1823, before Maxwell's equations existed, and in a shorter form [@fresnel1832]. To find it, put $n_2 = n_1\sin\theta_1/\sin\theta_2$ into @eq:frs-s and multiply out, and the numerator becomes $\sin\theta_2\cos\theta_1 - \sin\theta_1\cos\theta_2$, a sine of a difference. For p light the same step gives $\sin 2\theta_2 - \sin 2\theta_1$ over $\sin 2\theta_2 + \sin 2\theta_1$, and the sums of sines turn into products. The results are
$$ r_\mathrm{s} = -\frac{\sin(\theta_1 - \theta_2)}{\sin(\theta_1 + \theta_2)} , \qquad r_\mathrm{p} = -\frac{\tan(\theta_1 - \theta_2)}{\tan(\theta_1 + \theta_2)} , $$ {#eq:frs-sine-forms}
Fresnel's sine law and tangent law. The tangent law holds a surprise: when $\theta_1 + \theta_2 = 90^\circ$, the tangent in the denominator grows without limit, and $r_\mathrm{p} = 0$. At this angle a surface reflects no p light at all, and the second half of the chapter takes it up.

## Normal incidence

At normal incidence $\theta_1 = \theta_2 = 0$, the plane of incidence is not defined, and so the s and p cases must agree. They do, because the arrows of @fig:frs-sp (b) all point the same way along the surface. Both pairs of equations give
$$ r = \frac{n_1 - n_2}{n_1 + n_2} , \qquad t = \frac{2n_1}{n_1 + n_2} . $$ {#eq:frs-normal}
For light from air into glass, $n_1 < n_2$ and $r$ is negative. The reflected field points against the incident field at the surface, which is a shift of the phase by $180^\circ$, half a period. For light from glass into air, $r$ is positive and the phase does not change. Chapter 7 needs this difference to explain the colours of thin films.

::: example ex:frs-normal (Glass and water at normal incidence)
Light in air falls along the normal on glass with $n = 1.5168$ and on water with $n = 1.3334$. Find $r$ and $t$ for each. Then find them for light that leaves the glass into air.

*Estimate.* For glass, $r \approx (1 - 1.5)/(1 + 1.5) = -0.2$. So about one fifth of the field comes back, with the opposite sign.

*Solution.* For glass, $r = -0.5168/2.5168 = -0.20534$ and $t = 2/2.5168 = 0.79466$. For water, $r = -0.3334/2.3334 = -0.14288$ and $t = 0.85712$. From glass into air, $n_1 = 1.5168$ and $n_2 = 1$, so $r' = +0.20534$ and $t' = 3.0336/2.5168 = 1.20534$.

*Check.* At normal incidence $t = 1 + r$ in each case, as the first boundary condition demands. The field in the air leaving the glass is larger than the field in the glass, since $t' > 1$. This does not break the conservation of energy, as @sec:frs-energy shows.
:::

## The coefficients against the angle

@fig:frs-coefficients draws the four coefficients against $\theta_1$. From air into glass, $r_\mathrm{s}$ starts at $-0.205$ and falls to $-1$ at grazing incidence. The coefficient $r_\mathrm{p}$ starts at the same value, rises through zero at $56.6^\circ$ and reaches $+1$ at grazing. Both transmission coefficients fall to zero at grazing, and almost all of the light comes back, as from the bright lake at sunset.

From glass into air the light meets the critical angle, $41.2^\circ$ for this glass. As $\theta_1$ comes near it, $\cos\theta_2$ goes to zero, and @eq:frs-s gives $r_\mathrm{s} = 1$. In the same limit $r_\mathrm{p} = -1$, because the reference arrows of the reflected and the incident p waves point in different directions. Either way all of the field comes back, as in total internal reflection. The transmitted field at the critical angle is large, with $t_\mathrm{s} = 2$ and $t_\mathrm{p} = 2n_1/n_2 = 3.03$. It runs along the surface and carries no power across it, as the second half of the chapter shows.

::: figure fig:frs-coefficients {fig=e3-06-coefficients width=1 interactive=frs-fresnel}
The Fresnel coefficients against the angle of incidence $\theta_1$, for glass with $n = 1.5168$. (a) From air into glass: $r_\mathrm{s}$ falls from $-0.205$ to $-1$, and $r_\mathrm{p}$ rises through zero at $56.6^\circ$ to $+1$. Both $t_\mathrm{s}$ and $t_\mathrm{p}$ fall to zero. (b) From glass into air, up to the critical angle $41.2^\circ$: $r_\mathrm{s}$ rises to 1, and $r_\mathrm{p}$ passes zero at $33.4^\circ$ and falls to $-1$. The coefficients $t_\mathrm{s}$ and $t_\mathrm{p}$ grow to 2 and 3.03. In the moving figure, drag the angle and the two indices, and watch the four coefficients and the reflectances $R_\mathrm{s}$ and $R_\mathrm{p}$ follow.
:::

::: check chk:frs-coefficients
1. Find $r$ and $t$ at normal incidence for light in air that meets diamond, $n = 2.417$.
2. At which angle does the field of the reflected s wave vanish for light from air into glass?
3. Use @eq:frs-sine-forms to find $r_\mathrm{s}$ and $r_\mathrm{p}$ for glass at $30^\circ$, where $\theta_2 = 19.247^\circ$.
4. Light goes from glass into air along the normal. Does the reflected field change its sign?
:::
