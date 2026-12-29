---
title: Dispersion and absorption near a resonance
---

Far from its resonance an electron on a spring keeps step with the field, and the material is clear. Near the resonance the swing grows and lags, and the electron takes energy from the wave. What happens then to the index, and to the light? This section keeps the damping, finds that the index becomes a complex number, and reads both of its parts.

## The two parts of the susceptibility

Near the resonance the term $\mathrm{i}\gamma\omega$ in @eq:lim-chi matters, and $\chi$ is complex. Multiply its top and bottom by $\omega_0^2 - \omega^2 - \mathrm{i}\gamma\omega$, the complex conjugate of the bottom. The bottom becomes the real number
$$ D = \left(\omega_0^2 - \omega^2\right)^2 + \gamma^2\omega^2 , $$
the same $D$ as in M2 (@eq:rsn-amplitude). Write $\chi = \chi' - \mathrm{i}\chi''$, with $\chi'$ and $\chi''$ real. Then
$$ \chi' = \frac{\omega_\mathrm{p}^2\left(\omega_0^2 - \omega^2\right)}{D} , \qquad \chi'' = \frac{\omega_\mathrm{p}^2\,\gamma\omega}{D} . $$ {#eq:lim-chi-parts}
The real part $\chi'$ is the share of the polarization that keeps step with the field, or swings against it. It changes sign at the resonance. The imaginary part $\chi''$ is the share that lags the field by a quarter period. It is positive at every frequency, and it is large only near $\omega_0$.

## The complex index

With $\chi$ complex, $\sqrt{1 + \chi}$ is complex too. Write it as the **complex refractive index**
$$ \tilde{n} = \sqrt{1 + \chi} = n - \mathrm{i}\kappa , $$ {#eq:lim-complex-index}
where $n$ and $\kappa$ are real. The real part $n$ is the index of the earlier chapters. The imaginary part $\kappa$ is the extinction index. In Chapter 1 the letter $\kappa$ named the dielectric constant. From here on it names the extinction index, as in E4 and F4 (@eq:ctr-index).

::: derivation der:lim-n-kappa (The two parts of the index)
Square @eq:lim-complex-index: $(n - \mathrm{i}\kappa)^2 = n^2 - \kappa^2 - 2\mathrm{i}n\kappa$. This equals $1 + \chi' - \mathrm{i}\chi''$. Two complex numbers are equal when their real parts and their imaginary parts are equal:
$$ n^2 - \kappa^2 = 1 + \chi' , \qquad 2n\kappa = \chi'' . $$ {#eq:lim-n-kappa}
:::

What does $\kappa$ do to a wave? A wave travelling along $z$ in a material of index $n$ is $\tilde{E}_0\,\mathrm{e}^{\mathrm{i}(\omega t - nk_0z)}$, where $k_0 = \omega/c = 2\pi/\lambda$ is the wave number in vacuum. Replace $n$ by $\tilde{n}$. The exponent becomes $\mathrm{i}\omega t - \mathrm{i}nk_0z - \kappa k_0z$, so
$$ E = \tilde{E}_0\,\mathrm{e}^{-\kappa k_0z}\,\mathrm{e}^{\mathrm{i}(\omega t - nk_0z)} . $$ {#eq:lim-damped-wave}
The second factor is the wave of the earlier chapters, with its speed $c/n$. The first factor makes its amplitude fall with depth (@fig:lim-decay). The amplitude falls by the factor $\mathrm{e}$ over the depth $1/(\kappa k_0) = \lambda/(2\pi\kappa)$.

The irradiance goes as the square of the amplitude, so it falls as $\mathrm{e}^{-2\kappa k_0z}$. Write this as $\mathrm{e}^{-\alpha_\mathrm{a}z}$, with the absorption coefficient
$$ \alpha_\mathrm{a} = 2\kappa k_0 = \frac{4\pi\kappa}{\lambda} . $$ {#eq:lim-alpha}
The irradiance falls by the factor $\mathrm{e}$ over the depth $1/\alpha_\mathrm{a}$. In both formulas $\lambda$ is the wavelength in vacuum.

::: figure fig:lim-decay {fig=e3-13-decay width=1}
A wave in an absorbing material with $n = 1.5$ and $\kappa = 0.05$, from @eq:lim-damped-wave. The field at one moment is drawn against the depth, in units of the vacuum wavelength $\lambda$. Its envelope (dashed) falls by the factor $\mathrm{e}$ over $\lambda/(2\pi\kappa) = 3.2\lambda$. The crests are $\lambda/n$ apart, as in a clear material.
:::

Books that write waves as $\mathrm{e}^{-\mathrm{i}\omega t}$, as Jackson does [@jackson1999], write $\tilde{n} = n + \mathrm{i}\kappa$. The physics is the same, and $\kappa$ is positive in an absorbing material either way.

## A dilute gas near its line

In a gas $|\chi|$ is small, even at the line. Then $\sqrt{1 + \chi} \approx 1 + \chi/2$, and @eq:lim-complex-index gives
$$ n - 1 = \frac{\chi'}{2} , \qquad \kappa = \frac{\chi''}{2} . $$ {#eq:lim-dilute}
The first is @eq:lim-dilute-index of the sheet. Now look close to the line, where $\omega$ differs from $\omega_0$ by a small fraction. Call the difference $\Delta = \omega_0 - \omega$, positive on the red side of the line.

::: derivation der:lim-line (The index near a line)
Factor $\omega_0^2 - \omega^2 = (\omega_0 - \omega)(\omega_0 + \omega)$. Close to the line $\omega_0 + \omega \approx 2\omega_0$, so $\omega_0^2 - \omega^2 \approx 2\omega_0\Delta$. In the damping term $\gamma\omega \approx \gamma\omega_0$. So
$$ D \approx 4\omega_0^2\Delta^2 + \gamma^2\omega_0^2 = \omega_0^2\left(4\Delta^2 + \gamma^2\right) . $$
Put these into @eq:lim-chi-parts, and halve the results, as @eq:lim-dilute says:
$$ \kappa = \frac{\omega_\mathrm{p}^2}{2\omega_0}\,\frac{\gamma}{4\Delta^2 + \gamma^2} , \qquad n - 1 = \frac{\omega_\mathrm{p}^2}{\omega_0}\,\frac{\Delta}{4\Delta^2 + \gamma^2} . $$
At the line, $\Delta = 0$, the extinction index has its largest value, $\kappa_\mathrm{max} = \omega_\mathrm{p}^2/(2\omega_0\gamma)$. In terms of it,
$$ \kappa = \kappa_\mathrm{max}\,\frac{\gamma^2}{4\Delta^2 + \gamma^2} , \qquad n - 1 = \kappa_\mathrm{max}\,\frac{2\gamma\Delta}{4\Delta^2 + \gamma^2} . $$ {#eq:lim-line}
:::

@fig:lim-line draws both. The extinction index is a Lorentzian, the shape of the power curve of M2 (@eq:rsn-lorentzian). It falls to half its top at $\Delta = \pm\gamma/2$, so its full width at half the top is $\gamma$, as in @eq:rsn-width.

The index has a different shape. The derivative of $\Delta/(4\Delta^2 + \gamma^2)$ with respect to $\Delta$ is $(\gamma^2 - 4\Delta^2)/(4\Delta^2 + \gamma^2)^2$. It is zero at $\Delta = \pm\gamma/2$, so the extremes lie there. There @eq:lim-line gives $n - 1 = \pm\kappa_\mathrm{max}/2$. On the red side of the line the index is raised, and on the blue side it is lowered.

::: figure fig:lim-line {fig=e3-13-line width=1}
The index and the extinction index near a line of a dilute gas, from @eq:lim-line. The horizontal axis is $(\omega - \omega_0)/\gamma$, so the red side of the line is on the left. Both are in units of $\kappa_\mathrm{max}$. The extinction index (dashed) is a Lorentzian of full width $\gamma$. The index minus 1 (solid) has its extremes $\pm\kappa_\mathrm{max}/2$ at the half-height points of the absorption. Between them (shaded) $n$ falls as $\omega$ rises.
:::

Away from the line, $n$ rises with the frequency. This is **normal dispersion**, the case of glass in the visible and of @der:lim-index-grows. Between $\Delta = \gamma/2$ and $\Delta = -\gamma/2$ the index falls as the frequency rises. This is **anomalous dispersion**. Its band is exactly the band in which $\kappa$ is more than half its top. So anomalous dispersion happens only where the material absorbs strongly, and that is why it is rare to see.

Now answer the question of @fig:lim-predict. Light a little to the red side of the line meets an index above that of the gas far from the line. It is bent more than the rest of the spectrum. Light a little to the blue side meets an index below 1, and so it is bent the other way, towards the apex of the prism. On a screen, the colours on the two sides of the line are pushed apart in opposite directions. The light at the line itself is absorbed in the gas.

::: example ex:lim-gas-line (A model gas with a yellow line)
A model gas has $N_\mathrm{e} = \qty{1.0e20}{m^{-3}}$ electrons that take part in one line at $\lambda_0 = \qty{589.0}{nm}$, with the damping rate $\gamma = \qty{1.0e10}{s^{-1}}$. Find $\kappa_\mathrm{max}$, the depth over which the irradiance falls by $\mathrm{e}$ at the line, and the largest value of $n - 1$. Then find $n - 1$ and $\kappa$ for light \qty{1}{nm} to the red side of the line.

*Solution.* The constants of the gas are
$$ \omega_\mathrm{p}^2 = \frac{N_\mathrm{e}e^2}{\varepsilon_0m_\mathrm{e}} = \qty{3.18e23}{s^{-2}} , \qquad \omega_0 = \frac{2\pi c}{\lambda_0} = \qty{3.198e15}{s^{-1}} . $$
At the line
$$ \kappa_\mathrm{max} = \frac{\omega_\mathrm{p}^2}{2\omega_0\gamma} = 4.98 \times 10^{-3} . $$
By @eq:lim-alpha, the irradiance falls by $\mathrm{e}$ over $1/\alpha_\mathrm{a} = \lambda_0/(4\pi\kappa_\mathrm{max}) = \qty{9.4}{\mu m}$. The largest value of $n - 1$ is $\kappa_\mathrm{max}/2 = 2.49 \times 10^{-3}$.

The full width $\gamma$ of the line is, in wavelength, $\lambda_0^2\gamma/(2\pi c) = \qty{0.0018}{nm}$. Light at $\lambda = \qty{590.0}{nm}$ has $\Delta = \omega_0 - 2\pi c/\lambda = \qty{5.42e12}{s^{-1}}$, more than five hundred times $\gamma$. Then $4\Delta^2$ is much larger than $\gamma^2$, and @eq:lim-line gives
$$ n - 1 \approx \frac{\omega_\mathrm{p}^2}{4\omega_0\Delta} = 4.6 \times 10^{-6} , \qquad \kappa \approx \kappa_\mathrm{max}\,\frac{\gamma^2}{4\Delta^2} = 4.2 \times 10^{-9} . $$
For this light the irradiance falls by $\mathrm{e}$ only over $\lambda/(4\pi\kappa) = \qty{11}{m}$.

*Check.* Away from the line $n - 1$ falls as $1/\Delta$, but $\kappa$ falls as $1/\Delta^2$. So \qty{1}{nm} from the line the gas is clear over metres, and its value of $n - 1$ is still about two thousandths of that at the line.
:::

The example shows why a clear material can still bend light. Away from a resonance the absorption dies out much faster than the change of the index. Glass in the visible lies far from all its resonances, so it is clear, yet $n - 1 \approx 0.5$.

## A dense material {#sec:lim-dense}

In a solid or a liquid $\chi$ is not small, and @eq:lim-dilute no longer holds. Then solve @eq:lim-n-kappa exactly. Square both equations and add them. The left side gives $(n^2 - \kappa^2)^2 + 4n^2\kappa^2 = (n^2 + \kappa^2)^2$, so
$$ n^2 + \kappa^2 = \sqrt{\left(1 + \chi'\right)^2 + \chi''^2} . $$
Add $n^2 - \kappa^2 = 1 + \chi'$ to this, and subtract it, and halve:
$$ n^2 = \frac{\sqrt{\left(1 + \chi'\right)^2 + \chi''^2} + 1 + \chi'}{2} , \qquad \kappa^2 = \frac{\sqrt{\left(1 + \chi'\right)^2 + \chi''^2} - 1 - \chi'}{2} . $$ {#eq:lim-dense}

@fig:lim-complex-index draws $n$ and $\kappa$ for a strong, broad resonance. The shape is that of the dilute line, made lopsided. The index climbs well above 1 below the resonance and dips well below 1 above it. The extinction index peaks a little above $\omega_0$. Above the resonance there is a band where $1 + \chi' < 0$. There $n$ is small and $\kappa$ is large, so the material reflects much of the light, as @eq:frs-normal-rt does for a real index. For a complex index the reflectance at normal incidence from air becomes $R = |(\tilde{n} - 1)/(\tilde{n} + 1)|^2$.

::: figure fig:lim-complex-index {fig=e3-13-complex-index width=1 interactive=lim-oscillator}
A dense material with one resonance, $\omega_\mathrm{p} = 0.6\,\omega_0$ and $\gamma = 0.1\,\omega_0$, from @eq:lim-dense. (a) The index $n$ (solid) and the extinction index $\kappa$ (dashed). Far below the resonance $n = \sqrt{1.36} = 1.17$. The index rises to 1.80 at $0.96\,\omega_0$ and falls to 0.42 at $1.14\,\omega_0$, while $\kappa$ peaks at 1.28 near $1.02\,\omega_0$. (b) The reflectance at normal incidence from air. It rises from 0.01 to 0.32 in the band above the resonance. In the moving figure, change $\omega_\mathrm{p}$ and $\gamma$ and watch the band of reflection grow and the peaks sharpen.
:::

As $\gamma$ goes to zero, the band runs from $\omega_0$ to $\sqrt{\omega_0^2 + \omega_\mathrm{p}^2}$, the grey band of @fig:lim-n-squared. There $\tilde{n}$ is purely imaginary, and an exercise shows that all the light is reflected. With damping the band reflects only part of the light, and the rest is absorbed near the surface.

## Absorption and dispersion go together

The electron takes energy from the wave only through the part of its swing that lags the field by a quarter period. M2 found the mean power that a driven oscillator takes from its driver (@eq:rsn-power). With the force amplitude $eE_0$ and $N_\mathrm{e}$ electrons per unit volume, the mean power absorbed per unit volume is
$$ p = N_\mathrm{e}\,\frac{e^2E_0^2}{2m_\mathrm{e}}\,\frac{\gamma\omega^2}{D} = \frac{1}{2}\varepsilon_0\omega E_0^2\,\frac{\omega_\mathrm{p}^2\gamma\omega}{D} = \frac{1}{2}\varepsilon_0\omega\chi''E_0^2 . $$ {#eq:lim-absorbed}
The second step uses $N_\mathrm{e}e^2/m_\mathrm{e} = \varepsilon_0\omega_\mathrm{p}^2$ from @eq:lim-chi, and the third uses @eq:lim-chi-parts. So $\chi''$ measures the absorption, as $\chi'$ measures the bending.

Both parts come from the one function $\chi(\omega)$, so they are tied together. F4 shows that this tie holds for every material, not only for electrons on springs. The relations of Kramers and Kronig give $\chi'$ at each frequency from $\chi''$ at all frequencies (@sec:ctr-kramers-kronig). A material that bends light at some frequency must absorb at some other frequency. Glass is clear in the visible, but its index is 1.5 there because it absorbs in the ultraviolet and the infrared.

::: figure fig:lim-window {fig=e3-13-window width=1}
Glass between its resonances. The index of N-BK7 (solid) and its extinction index (dashed) against the wavelength on a logarithmic axis, from the three terms of the SCHOTT formula. Damping is added to each term to draw the resonances, at \qty{77}{nm}, \qty{141}{nm} and \qty{10.2}{\mu m}; its size is chosen for the drawing, and near the resonances the curves are a model. Between the resonances, in the range where SCHOTT measured (marked), the index follows the measured fit to within 0.003. The visible band (shaded) lies in a wide window of normal dispersion.
:::

@fig:lim-window puts the pieces together for a real glass. In the window between the ultraviolet and the infrared resonances, the index falls slowly with the wavelength. That is normal dispersion, and it gives the colours of a prism. At each edge of the window lies a band of absorption, with anomalous dispersion inside it. The edge on the ultraviolet side is why window glass stops most of the ultraviolet light that burns the skin. Later sections measure the window with a prism and with the law of Beer and Lambert.

::: check chk:lim-resonance
1. A material has $\kappa = 1.0 \times 10^{-3}$ at \qty{500}{nm}. Over what depth does the irradiance fall by the factor $\mathrm{e}$?
2. A gas line has the full width $\gamma$. Over what band of frequencies is the dispersion anomalous?
3. Glass absorbs almost no visible light. Why is its index in the visible not close to 1?
4. In @ex:lim-gas-line, by what factors do $n - 1$ and $\kappa$ change when the light moves from \qty{1}{nm} to \qty{2}{nm} from the line?
:::
