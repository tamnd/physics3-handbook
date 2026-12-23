---
title: Inside total reflection
---

Chapter 2 found that beyond the critical angle all of the light comes back (@sec:rfr-tir). The Fresnel equations show two things more. The reflected wave comes back with a shift of its phase, which differs for s and p light. And a field reaches a short way past the surface, although it carries no power away. A glass block uses the first to make circular light, and a narrow gap uses the second to let light leak across.

## Beyond the critical angle

Let light in glass meet the surface to air at $\theta_1$ beyond the critical angle, so that $n_1\sin\theta_1 > n_2$. Snell's law asks for $\sin\theta_2 = (n_1/n_2)\sin\theta_1 > 1$, and no real angle has such a sine. But the Fresnel equations need only $\cos\theta_2$, and $\cos^2\theta_2 = 1 - \sin^2\theta_2$ is negative, so $\cos\theta_2$ is imaginary. We take
$$ n_2\cos\theta_2 = -ib , \qquad b = \sqrt{n_1^2\sin^2\theta_1 - n_2^2} , $$ {#eq:frs-tir-cos}
and the next part shows why the sign must be minus.

Write $a = n_1\cos\theta_1$. Then @eq:frs-s gives
$$ r_\mathrm{s} = \frac{a + ib}{a - ib} . $$
The top and the bottom are complex conjugates, so they have the same modulus, and $\lvert r_\mathrm{s} \rvert = 1$. The same holds for $r_\mathrm{p}$, so $R_\mathrm{s} = R_\mathrm{p} = 1$ and all of the power comes back, as Chapter 2 said.

The coefficients are not 1, though, but phase factors $e^{i\delta}$ of modulus 1. The number $a + ib$ has the angle $\delta_\mathrm{s}/2$ with $\tan(\delta_\mathrm{s}/2) = b/a$, and its conjugate has the angle $-\delta_\mathrm{s}/2$, so $r_\mathrm{s} = e^{i\delta_\mathrm{s}}$. The p wave gives $r_\mathrm{p} = -e^{i\delta_\mathrm{p}}$, where the minus sign comes from the reference arrows, as at the critical angle (@sec:frs-coefficients). The two phase shifts are
$$ \tan\frac{\delta_\mathrm{s}}{2} = \frac{\sqrt{n_1^2\sin^2\theta_1 - n_2^2}}{n_1\cos\theta_1} , \qquad \tan\frac{\delta_\mathrm{p}}{2} = \frac{n_1\sqrt{n_1^2\sin^2\theta_1 - n_2^2}}{n_2^2\cos\theta_1} . $$ {#eq:frs-tir-phase}
Both are zero at the critical angle, where $b = 0$, and both grow to $180^\circ$ at grazing incidence. With waves written as $e^{i(\omega t - \mathbf{k}\cdot\mathbf{r})}$, a factor $e^{i\delta}$ makes the reflected wave peak earlier, so it leads the incident wave by $\delta$ at the surface.

The p wave always leads the s wave, because the ratio of the two tangents is $n_1^2/n_2^2 > 1$. The difference $\Delta = \delta_\mathrm{p} - \delta_\mathrm{s}$ follows from the rule for the tangent of a difference. With $n = n_2/n_1$,
$$ \tan\frac{\Delta}{2} = \frac{\cos\theta_1\sqrt{\sin^2\theta_1 - n^2}}{\sin^2\theta_1} . $$ {#eq:frs-tir-delta}
It is zero at the critical angle and at grazing incidence, and largest in between (@fig:frs-tir-phase).

::: figure fig:frs-tir-phase {fig=e3-06-tir-phase width=1}
The phase shifts of total internal reflection for glass with $n = 1.5168$ against air, from the critical angle $41.2^\circ$ to grazing incidence. The curves $\delta_\mathrm{s}$ and $\delta_\mathrm{p}$ rise from 0 to $180^\circ$. Their difference $\Delta$ reaches $46.4^\circ$ at $51.1^\circ$, and it passes $45^\circ$ at $47.9^\circ$ and at $55.2^\circ$. The dots mark the angle of @ex:frs-tir-phase.
:::

::: example ex:frs-tir-phase (The phase shifts of glass at 50 degrees)
Light in glass with $n = 1.5168$ meets the surface to air at $50^\circ$. Find $\delta_\mathrm{s}$, $\delta_\mathrm{p}$ and their difference $\Delta$.

*Estimate.* The critical angle is $41.2^\circ$, and the shifts go from 0 there to $180^\circ$ at $90^\circ$. The angle $50^\circ$ lies a fifth of the way, so expect shifts of some tens of degrees.

*Solution.* $n_1\sin\theta_1 = 1.5168 \times 0.76604 = 1.16194$, so $b = \sqrt{1.16194^2 - 1} = 0.59169$. With $a = 1.5168 \times 0.64279 = 0.97498$, $\tan(\delta_\mathrm{s}/2) = 0.60687$, so $\delta_\mathrm{s}/2 = 31.25^\circ$ and $\delta_\mathrm{s} = 62.5^\circ$. Next, $\tan(\delta_\mathrm{p}/2) = 1.5168 \times 0.59169/0.64279 = 1.39622$, so $\delta_\mathrm{p}/2 = 54.39^\circ$ and $\delta_\mathrm{p} = 108.8^\circ$. The difference is $\Delta = 46.3^\circ$.

*Check.* @eq:frs-tir-delta with $n = 1/1.5168 = 0.65928$ gives $\tan(\Delta/2) = 0.64279 \times \sqrt{0.58682 - 0.43465}/0.58682 = 0.42730$, so $\Delta/2 = 23.14^\circ$ and $\Delta = 46.3^\circ$, the same.
:::

## The Fresnel rhomb

A phase difference of $90^\circ$ between two equal parts turns linear light into circular light (@sec:pol-wave-plates). A wave plate does this with a crystal, but only at one wavelength. Fresnel saw that two total reflections at an angle with $\Delta = 45^\circ$ do the same job. For glass with $n = 1.5168$, $\Delta = 45^\circ$ at $55.2^\circ$, and a glass block with its ends cut at this angle makes the light reflect twice (@fig:frs-rhomb). Linear light with its field at $45^\circ$ to the plane of incidence carries equal s and p parts, and it leaves circular.

::: figure fig:frs-rhomb {fig=e3-06-rhomb width=1}
A Fresnel rhomb of glass with $n = 1.5168$. Light enters an end face along its normal and meets the long faces twice at $55.2^\circ$. Each total reflection makes the p part lead the s part by $45^\circ$. Light polarized at $45^\circ$ to the plane of the page enters linear and leaves circular, parallel to the incoming beam.
:::

The rhomb works for all colours, because $\Delta$ depends only on the index, and the index changes little across the visible range. N-BK7 has $n = 1.52238$ in blue light and 1.51432 in red light [@schott2014nbk7]. At $55.2^\circ$ the two reflections give $90.6^\circ$ in blue and $89.8^\circ$ in red. The delay of a crystal plate goes as $1/\lambda$, so a quarter-wave plate for \qty{550}{nm} gives about 0.31 of a wave at \qty{450}{nm}. The rhomb needs a high enough index, though, because the largest difference, given by $\tan(\Delta_\text{max}/2) = (1 - n^2)/(2n)$, reaches $45^\circ$ only when $n_1/n_2 > 1.497$.

## The evanescent wave

The transmitted wave of @eq:frs-tir-cos does not travel into the air. So what does the field there look like? It has $k_x = n_1 k_0\sin\theta_1$ along the surface, set by the matching of phases, with $k_0 = 2\pi/\lambda_0$. Across the surface it has $k_z = n_2k_0\cos\theta_2 = -ik_0b$, so the factor $e^{-ik_zz}$ becomes $e^{-k_0bz}$, which dies away with the distance $z$ into the air. The other sign of $b$ would give a field that grows without limit far from the surface, which no source can feed.

::: definition def:frs-evanescent-wave (Evanescent wave)
An **evanescent wave** runs along a surface and dies away across it. Beyond the critical angle the transmitted field is
$$ \mathbf{E}_\mathrm{T} = \mathbf{E}_{0}\,e^{-\kappa z}\,e^{i(\omega t - k_x x)} , \qquad \kappa = \frac{2\pi}{\lambda_0}\sqrt{n_1^2\sin^2\theta_1 - n_2^2} , $$ {#eq:frs-evanescent}
where $\lambda_0$ is the wavelength in vacuum. The field falls by the factor $e$ in the decay length $1/\kappa$, and the irradiance falls by $e$ in $1/(2\kappa)$.
:::

The crests of the evanescent wave stand across the surface and move along it with the trace of @sec:frs-boundary. Its speed along the surface is $\omega/k_x = c/(n_1\sin\theta_1)$, which is less than the speed of light in the air. The wave carries power along the surface, but none across it on the average. During one half of each period power flows into the air, and during the other half it flows back. So $R = 1$, and the reflected wave carries all of the power.

::: example ex:frs-decay (How far the field reaches)
Light from a helium-neon laser, $\lambda_0 = \qty{632.8}{nm}$, meets the surface of glass to air at $50^\circ$. The glass has $n = 1.51509$ at this wavelength. Find the decay length of the field and of the irradiance. What fraction of the irradiance at the surface is left \qty{1}{\micro m} out in the air?

*Estimate.* The light needs room to turn around, and the only length in the problem is the wavelength. Expect a decay length of some fraction of $\lambda_0$, a few hundred nanometres.

*Solution.* $n_1\sin\theta_1 = 1.51509 \times 0.76604 = 1.16063$, so the square root of @eq:frs-evanescent is $\sqrt{1.16063^2 - 1} = 0.58911$. Then $\kappa = (2\pi/\qty{632.8}{nm}) \times 0.58911 = \qty{5.849e-3}{nm^{-1}}$. The field falls by $e$ in $1/\kappa = \qty{171.0}{nm}$, and the irradiance in \qty{85.5}{nm}. At \qty{1000}{nm} the irradiance has fallen by $e^{-2\kappa z} = e^{-11.70} = 8.3 \times 10^{-6}$.

*Check.* The units: a number over a length gives $\kappa$ in inverse nanometres. The decay length is $0.27\lambda_0$, a fraction of the wavelength as expected. At grazing incidence it shrinks to \qty{88.5}{nm}, and near the critical angle it grows without limit.
:::

## Frustrated total reflection

Put a second block of glass a short gap behind the surface, inside the reach of the evanescent field. There the field meets glass again, where a wave with this $k_x$ can travel, and part of the light crosses the gap (@fig:frs-ftir). This is **frustrated total internal reflection**, and how much light crosses depends on the width $d$ of the gap. When the gap is several decay lengths wide, the transmittance falls as
$$ T \approx T_0\,e^{-2\kappa d} , $$ {#eq:frs-ftir}
where $T_0$ depends on the angle and the polarization. The boundary conditions at both faces give the full curve, which @fig:frs-ftir draws. Quantum mechanics meets the same curve when an electron tunnels through a thin barrier (Q3).

::: figure fig:frs-ftir {fig=e3-06-ftir width=1 interactive=frs-ftir}
Frustrated total internal reflection between two prisms of glass with $n = 1.51509$, at $45^\circ$ and $\lambda_0 = \qty{632.8}{nm}$. (a) The evanescent field in the gap of width $d$ reaches the second prism, and part of the light crosses. (b) The transmittance $T_\mathrm{s}$ and $T_\mathrm{p}$ against $d$, computed from the boundary conditions at both faces. At \qty{100}{nm} the gap passes 73 percent of the s light, and at \qty{400}{nm} it passes 8 percent. In the moving figure, drag the second prism closer and watch the transmitted beam grow while the reflected beam fades.
:::

The approximation agrees with the full curve. At $45^\circ$, $\kappa = 1/\qty{262}{nm}$ and $T_0 = 1.62$ for s light, so a gap of \qty{400}{nm} gives $1.62\,e^{-3.05} = 0.076$, against 0.078 from the full curve. The light that crosses is not lost from the sum: the reflected beam is weaker by the same amount.

You can see the effect with a glass of water. Look down through the water at the side wall at a steep angle, so that the inside of the wall reflects totally and looks silvery. Press a finger on the outside. Where the ridges of the skin touch the glass, the gap is far smaller than the decay length, and light leaks into the skin. So your fingerprint shows dark on silver, and fingerprint readers work in the same way, with a prism in place of the glass. Some beam splitters hold two prisms at a set gap and use the same leak to divide a beam in a chosen ratio.

::: check chk:frs-tir
1. Find $\delta_\mathrm{s}$ and $\delta_\mathrm{p}$ for glass with $n = 1.5168$ at $60^\circ$.
2. At which two angles does a reflection in this glass give $\Delta = 45^\circ$? Why does a Fresnel rhomb need two reflections?
3. Find the decay length of the field for green light of \qty{532}{nm} in water, $n = 1.3334$, at $60^\circ$ against air.
4. A gap of \qty{400}{nm} passes 8 percent of the light. Estimate what a gap of \qty{800}{nm} passes.
:::
